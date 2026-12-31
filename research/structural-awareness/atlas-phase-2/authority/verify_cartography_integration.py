"""Read pinned public source in memory and measure the actual bounded extension."""
import copy
import json
from pathlib import Path
import statistics
import time
from urllib.request import urlopen
import kernel
from cartography import discover, fingerprint, merge_overlay, plan_source_reads

ROOT = Path(__file__).resolve().parent
PIN = "9ab9f2cecec55d819864d1c366559f4c4afa588b"
BASE = "https://raw.githubusercontent.com/dakleyer/structural-awareness-contributions/" + PIN + "/research/structural-awareness/atlas-phase-2/authority/"


def read(name):
    with urlopen(BASE + name, timeout=45) as response:
        return response.read().decode("utf-8")


def verify():
    source = json.loads(read("site/atlas.json"))
    original_code = read("kernel.py")
    assert (ROOT / "kernel.py").read_text(encoding="utf-8").startswith(original_code)
    old = {"__name__": "original_pinned_kernel"}
    exec(compile(original_code, "pinned_original_kernel.py", "exec"), old)
    before = fingerprint(source)
    legacy = []
    for domain, walk in source["paths"].items():
        args = (walk["position"], source["edges"], walk["steps"], max(8, len(walk["steps"])))
        assert old["walk"](*args) == kernel.walk(*args)
        legacy.append({"domain": domain, "steps": len(walk["steps"]), "unchanged": True})
    example = json.loads((ROOT / "cartography-example.json").read_text(encoding="utf-8"))
    snippet = source["nodes"]["G09"]["editorial"]["body"][2]
    assert example["items"]["G09"]["text"] == snippet
    assert all(source["edges"][eid] == row for eid, row in example["edges"].items())
    example["edges"] = source["edges"]
    timings = []
    for _ in range(25):
        started = time.perf_counter()
        result = kernel.cartographic_discover(**example)
        timings.append((time.perf_counter() - started) * 1000)
    assert len(result["records"]) == 1 and result["records"][0]["abcd"] == "B"
    assert result["records"][0]["status"] == "proposal"
    original_ids = set(source["nodes"])
    existing_rows = [{"id": "legacy-walk/" + k, "original": copy.deepcopy(v)} for k, v in source["paths"].items()]
    overlaid = merge_overlay(existing_rows, result["records"])
    assert overlaid[:len(existing_rows)] == existing_rows
    assert fingerprint(source) == before
    assert set(source["nodes"]) == original_ids
    queue = plan_source_reads(result, source["nodes"], 12)
    # All nine starts must retain pending status rather than inventing roles when
    # source observations have not been supplied for their distinct questions.
    starts = []
    for domain, path in source["paths"].items():
        r = discover(path["position"], source["edges"], [], {}, max_occurrences=128)
        assert not r["records"] and not any(t["kind"] == "D" for t in r["terminals"])
        starts.append({"domain": domain, "examined": r["metrics"]["examined_occurrences"],
                       "invented_roles": 0, "pending_frontiers": sum(t["kind"] == "REVIEW_PENDING" for t in r["terminals"])})
    report = {"baseline": PIN, "source_nodes": len(source["nodes"]), "source_relations": len(source["edges"]),
              "source_digest_before": before, "source_digest_after": fingerprint(source),
              "all_original_card_content_hooks_descriptions_and_relations_unchanged": True,
              "original_kernel_operations_preserved_verbatim": True,
              "legacy_walks": legacy, "new_editorial_example_proposals": len(result["records"]),
              "actual_source_passage_verified": True, "source_read_queue": len(queue),
              "bounded_case_metrics": result["metrics"], "nine_origin_checks": starts,
              "timing_25_runs_ms": {"median": round(statistics.median(timings), 3), "max": round(max(timings), 3)},
              "independent_semantic_reviews_run": 0, "scope": "Implementation verification and one source-bound editorial proposal, not full-corpus requalification"}
    (ROOT / "cartography-verification.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "cartography-proposals.json").write_text(json.dumps({"records": result["records"], "discovery_notes": result["discovery_notes"]}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("source_nodes", "source_relations", "new_editorial_example_proposals", "timing_25_runs_ms", "actual_source_passage_verified")}, ensure_ascii=False))


if __name__ == "__main__":
    verify()
