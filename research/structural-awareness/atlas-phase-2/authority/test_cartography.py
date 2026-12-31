"""Synthetic adversarial checks, kept separate from corpus adjudication."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from cartography import (CRITERIA, KINDS, POSITION_KEYS, append_ledger, discover,
                         fingerprint, inspect_occurrences, merge_overlay, occurrence_key, review_affected,
                         plan_source_reads, contract)


def fixture():
    position = dict(origin="start", activity="receiving", question="Can this method be used here?",
                    scope="test mechanism", capability="compare the declared sources",
                    as_of="2026-12-31", dictionary_version="test/1", graph_revision="test/1")
    edges = {"e1": ["start", "method", "supports"], "e2": ["method", "route", "extends"],
             "e3": ["route", "barrier", "depends_on"], "e4": ["barrier", "beyond", "extends"],
             "e5": ["method", "unread", "related"]}
    text = "The process delivers the tested result. A characterized reserve is available. " \
           "An exploration route needs characterization. A material influence has no effective evaluation route."
    items = {"source": {"revision": "source/1", "url": "https://example.org/source", "visibility": "public", "text": text}}
    phrases = ["The process delivers the tested result.", "A characterized reserve is available.",
               "An exploration route needs characterization.", "A material influence has no effective evaluation route."]
    observations = []
    for eid, kind, phrase in zip(["e1", "e1", "e2", "e3"], KINDS, phrases):
        role = KINDS[kind]
        start = text.index(phrase)
        observations.append({"id": "observation/" + role, "kind": kind, "edge_ids": [eid],
            "aspect": "delivered" if role == "A" else "reserve" if role == "B" else "default",
            "directions": ["forward"], "context": {k: v for k, v in position.items() if k != "origin"},
            "reason": phrase, "relevance_reason": "The declared mechanism addresses the original receiving question.",
            "criteria": copy.deepcopy(CRITERIA[role]),
            "source_bindings": [{"item_id": "source", "revision": "source/1", "start": start,
                                 "end": start + len(phrase), "quote": phrase}]})
    return position, edges, observations, items


class CartographyTests(unittest.TestCase):
    def setUp(self):
        self.p, self.e, self.o, self.i = fixture()

    def run_discovery(self, **kw):
        return discover(self.p, self.e, self.o, self.i, directions=("forward",), **kw)

    def seed(self, role="D", prefix=None, direction="forward", aspect="default", **changes):
        prefix = prefix or ["start", "method"]
        r = {"id": "seed/" + role, "edge_id": "e2", "direction": direction, "prefix": prefix,
             "position": copy.deepcopy(self.p), "aspect": aspect, "abcd": role,
             "status": "adjudicated", "review_refs": ["synthetic-review/1"],
             "reason": "Synthetic reviewed seed", "source_bindings": copy.deepcopy(self.o[2]["source_bindings"])}
        r.update(changes)
        r["occurrence_key"] = occurrence_key(r["position"], r["edge_id"], r["direction"], r["prefix"], r["aspect"])
        return r

    def test_discovers_abcd_without_role_seed_for_each_edge(self):
        result = self.run_discovery(max_depth=6)
        self.assertEqual({r["abcd"] for r in result["records"]}, set("ABCD"))
        self.assertFalse(any(r["edge_id"] == "e4" for r in result["records"]))
        self.assertTrue(any(t["kind"] == "PROPOSED_D" for t in result["terminals"]))

    def test_missing_source_is_pending_not_d(self):
        self.i.clear()
        r = self.run_discovery()
        self.assertFalse(r["records"])
        self.assertTrue(any(t["kind"] == "REVIEW_PENDING" for t in r["terminals"]))
        self.assertFalse(any(t["kind"] == "D" for t in r["terminals"]))

    def test_unread_neighbor_is_a_frontier(self):
        r = self.run_discovery()
        self.assertTrue(any(n.get("edge_id") == "e5" and n["kind"] == "unassessed_frontier" for n in r["discovery_notes"]))

    def test_graph_sources_observations_and_seeds_unchanged(self):
        seeds = [self.seed()]
        before = fingerprint([self.e, self.o, self.i, seeds])
        self.run_discovery(seeds=seeds)
        self.assertEqual(before, fingerprint([self.e, self.o, self.i, seeds]))

    def test_same_edge_has_distinct_aspects(self):
        r = self.run_discovery()
        self.assertEqual({n["abcd"] for n in r["records"] if n["edge_id"] == "e1"}, {"A", "B"})

    def test_same_aspect_conflict_remains_pending(self):
        self.o[1]["aspect"] = "delivered"
        r = self.run_discovery()
        self.assertFalse(r["records"])
        self.assertTrue(any(n["kind"] == "role_conflict" for n in r["discovery_notes"]))

    def test_role_does_not_follow_from_tag_or_distance(self):
        self.o.clear()
        r = self.run_discovery()
        self.assertFalse(r["records"])
        self.assertFalse(any(t["kind"] == "D" for t in r["terminals"]))

    def test_quote_must_match_exact_passage(self):
        self.o[0]["source_bindings"][0]["quote"] += " invented"
        r = self.run_discovery()
        self.assertNotIn("A", {n["abcd"] for n in r["records"]})

    def test_revision_mismatch_does_not_qualify(self):
        self.i["source"]["revision"] = "source/2"
        self.assertFalse(self.run_discovery()["records"])

    def test_private_source_never_enters_public_records(self):
        self.i["source"]["visibility"] = "private"
        self.assertFalse(self.run_discovery()["records"])

    def test_incomplete_criteria_never_force_a_role(self):
        for obs in self.o:
            obs["criteria"] = {}
        self.assertFalse(self.run_discovery()["records"])

    def test_mismatched_position_not_reused(self):
        self.p["activity"] = "another activity"
        self.assertFalse(self.run_discovery()["records"])

    def test_other_question_not_reused(self):
        self.p["question"] = "A different receiving question?"
        self.assertFalse(self.run_discovery()["records"])

    def test_all_position_dimensions_distinguish_occurrences(self):
        a = occurrence_key(self.p, "e2", "forward", ["start", "method"])
        for key in POSITION_KEYS:
            other = dict(self.p)
            other[key] = "2027-01-01" if key == "as_of" else "different"
            self.assertNotEqual(a, occurrence_key(other, "e2", "forward", ["start", "method"]), key)

    def test_direction_and_path_distinguish_d(self):
        s = self.seed()
        a = inspect_occurrences(self.p, "e2", "forward", ["start", "method"], [s])
        self.assertTrue(a["blocked_by_d"])
        for direction, prefix in [("reverse", ["start", "method"]),
                                  ("forward", ["start", "other", "method"])]:
            self.assertFalse(inspect_occurrences(self.p, "e2", direction, prefix, [s])["blocked_by_d"])

    def test_d_is_aspect_specific(self):
        s = self.seed(aspect="one")
        self.assertFalse(inspect_occurrences(self.p, "e2", "forward", ["start", "method"], [s], "two")["blocked_by_d"])

    def test_seed_d_stops_its_branch(self):
        s = self.seed(relation_prefix=[{"edge_id": "e1", "direction": "forward", "aspect": "delivered"}])
        s["occurrence_key"] = occurrence_key(self.p, "e2", "forward", s["prefix"], s["aspect"], s["relation_prefix"])
        r = self.run_discovery(seeds=[s], max_depth=6)
        self.assertFalse(any(x["edge_id"] == "e3" and x["relation_prefix"][0]["aspect"] == "delivered" for x in r["records"]))
        self.assertTrue(any(x["edge_id"] == "e3" and x["relation_prefix"][0]["aspect"] == "reserve" for x in r["records"]))
        self.assertTrue(any(t["kind"] == "D" for t in r["terminals"]))

    def test_proposed_seed_cannot_self_adjudicate(self):
        r = self.run_discovery(seeds=[self.seed(status="proposal")])
        self.assertFalse(r["reused"])

    def test_unverified_seed_source_cannot_be_reused(self):
        s = self.seed(source_bindings=[])
        self.assertFalse(self.run_discovery(seeds=[s])["reused"])

    def test_cycle_is_not_d(self):
        self.e["cycle"] = ["method", "start", "back"]
        r = self.run_discovery()
        self.assertTrue(any(t["kind"] == "CYCLE" for t in r["terminals"]))

    def test_budget_is_not_d(self):
        r = self.run_discovery(max_occurrences=1)
        self.assertLessEqual(r["metrics"]["examined_occurrences"], 1)
        self.assertTrue(any(t["kind"] == "OCCURRENCE_BUDGET" for t in r["terminals"]))

    def test_huge_branching_is_bounded(self):
        for n in range(1000):
            self.e["other/" + str(n)] = ["start", "node/" + str(n), "related"]
        r = self.run_discovery(max_occurrences=12, max_fanout=4)
        self.assertLessEqual(r["metrics"]["examined_occurrences"], 12)
        self.assertTrue(any(t["kind"] == "FANOUT_BUDGET" for t in r["terminals"]))

    def test_stable_record_ids(self):
        a = self.run_discovery()
        b = self.run_discovery()
        self.assertEqual(a["records"], b["records"])
        self.assertEqual(a["discovery_notes"], b["discovery_notes"])

    def test_factors_remain_unassigned(self):
        r = self.run_discovery()
        self.assertTrue(all(x["jf_assignments"] == [] for x in r["records"]))
        self.assertTrue(all(x["jf_eligible"] == [] for x in r["records"] if x["abcd"] in "CD"))

    def test_no_fake_independent_review_or_model_cost(self):
        r = self.run_discovery()
        self.assertEqual(r["metrics"]["independent_judgments_run"], 0)
        self.assertEqual(r["metrics"]["llm_calls"], 0)
        self.assertTrue(all(x["status"] == "proposal" and not x["review_refs"] for x in r["records"]))

    def test_merge_retains_every_original_byte_value(self):
        old = [{"id": "original", "text": "Literal words", "extra": {"hook": "source"}}]
        before = copy.deepcopy(old)
        new = self.run_discovery()["records"]
        merged = merge_overlay(old, new)
        self.assertEqual(old, before)
        self.assertEqual(merged[:len(old)], before)
        self.assertEqual(merge_overlay(merged, new), merged)

    def test_changed_existing_identity_rejected(self):
        with self.assertRaises(ValueError):
            merge_overlay([{"id": "old", "text": "keep"}], [{"id": "old", "text": "change"}])

    def test_append_ledger_is_persistent_and_idempotent(self):
        with tempfile.TemporaryDirectory(prefix="atlas-owned-cartography-") as temp:
            path = Path(temp) / "ledger.jsonl"
            rows = self.run_discovery()["records"]
            self.assertEqual(append_ledger(path, rows)["added"], len(rows))
            original = path.read_bytes()
            self.assertEqual(append_ledger(path, rows)["added"], 0)
            self.assertEqual(path.read_bytes(), original)

    def test_source_promotion_does_not_remove_historical_d(self):
        old = self.seed()
        other = dict(self.p, as_of="2027-01-01")
        seed_view = inspect_occurrences(other, "e2", "forward", ["start", "method"], [old])
        self.assertEqual(seed_view["state"], "UNASSESSED")
        self.assertEqual(old["abcd"], "D")

    def test_invalid_budget_rejected(self):
        for val in [0, -1, True, 900000]:
            with self.assertRaises(ValueError):
                self.run_discovery(max_occurrences=val)

    def test_parallel_upper_relations_remain_distinct(self):
        self.e["e1-parallel"] = ["start", "method", "independently_supports"]
        extra = copy.deepcopy(self.o[1])
        extra.update(id="parallel-observation", edge_ids=["e1-parallel"])
        self.o.append(extra)
        result = self.run_discovery()
        e2 = [r for r in result["records"] if r["edge_id"] == "e2"]
        self.assertEqual(len(e2), 3)
        self.assertEqual(len({r["occurrence_key"] for r in e2}), 3)

    def test_changed_source_returns_only_affected_chain(self):
        rows = self.run_discovery()["records"]
        other = {"id": "unrelated", "source_bindings": copy.deepcopy(self.o[0]["source_bindings"])}
        newitems = copy.deepcopy(self.i)
        self.assertFalse(review_affected(rows, newitems)["all_affected_refs"])
        newitems["source"]["revision"] = "source/2"
        report = review_affected(rows + [other], newitems)
        self.assertEqual(len(report["all_affected_refs"]), len(rows) + 1)

    def test_forged_occurrence_key_does_not_override_identity(self):
        s = self.seed()
        s["prefix"] = ["another-origin"]
        self.assertFalse(inspect_occurrences(self.p, "e2", "forward", ["start", "method"], [s])["blocked_by_d"])

    def test_source_queue_uses_existing_hooks_and_is_bounded(self):
        result = self.run_discovery()
        nodes = {"unread": {"item_refs": [{"item_id": "new-source", "locator": "https://example.org/new"}]}}
        queue = plan_source_reads(result, nodes, limit=1)
        self.assertEqual(len(queue), 1)
        self.assertEqual(queue[0]["item_id"], "new-source")
        self.assertEqual(queue[0]["edge_id"], "e5")

    def test_contract_retains_future_integrations_as_note_only(self):
        spec = contract()
        self.assertNotIn("objective_envelope", spec["observation_fields"])
        self.assertEqual(spec["new_record_status"], "proposal")

    def test_explicit_irrelevance_is_not_d(self):
        o = self.o[0]
        o.update(kind="irrelevant", criteria={"relevant": False})
        self.o = [o]
        result = self.run_discovery()
        self.assertFalse(result["records"])
        self.assertTrue(any(t["kind"] == "CUT_NO_RELEVANCE" for t in result["terminals"]))

    def test_future_source_cannot_establish_past_position(self):
        self.i["source"]["published_at"] = "2027-01-03"
        result = self.run_discovery()
        self.assertFalse(result["records"])
        self.assertTrue(any("SOURCE_POSTDATES_POSITION" in n.get("issues", []) for n in result["discovery_notes"]))

    def test_seed_extra_documentary_metadata_does_not_change_position(self):
        s = self.seed()
        s["position"]["scenario"] = "constructed illustration"
        self.assertTrue(inspect_occurrences(self.p, "e2", "forward", ["start", "method"], [s])["blocked_by_d"])

    def test_pending_record_is_not_returned_as_adjudicated(self):
        a = self.seed("A")
        b = self.seed("D", status="proposal")
        result = inspect_occurrences(self.p, "e2", "forward", ["start", "method"], [a, b])
        self.assertEqual(result["state"], "A")
        self.assertEqual(result["adjudicated_record_refs"], [a["id"]])


if __name__ == "__main__":
    unittest.main()
