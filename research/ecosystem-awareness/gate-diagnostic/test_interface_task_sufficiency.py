"""Adverse and positive controls for the task-specific interface example."""
from dataclasses import replace
import unittest

import interface_task_sufficiency as example


class TaskSufficiencyTests(unittest.TestCase):
    def setUp(self):
        self.cases = example.diagnostic_cases()
        self.material = example.material_cases()

    def test_existing_constructor_realizes_all_64_signatures(self):
        self.assertEqual(len(self.cases), 64)
        self.assertEqual(len({example.cube.signature(s) for _, s in self.cases}), 64)

    def test_one_bit_preserves_the_conjunction_question(self):
        finding = example.inspect_task(self.cases, example.all_requirements, example.all_requirements)
        self.assertTrue(finding.sufficient)
        self.assertEqual(finding.payloads, 2)

    def test_one_bit_loses_the_full_diagnosis_with_an_actual_witness(self):
        finding = example.inspect_task(self.cases, example.all_requirements, example.cube.signature)
        self.assertFalse(finding.sufficient)
        states = dict(self.cases)
        left, right = states[finding.collision.left], states[finding.collision.right]
        self.assertEqual(example.all_requirements(left), example.all_requirements(right))
        self.assertNotEqual(example.cube.signature(left), example.cube.signature(right))

    def test_six_bits_preserve_the_diagnosis(self):
        finding = example.inspect_task(self.cases, example.cube.signature, example.cube.signature)
        self.assertTrue(finding.sufficient)
        self.assertEqual(finding.payloads, 64)

    def test_omitting_each_coordinate_loses_some_diagnostic_distinction(self):
        for omitted in range(6):
            with self.subTest(omitted=omitted):
                projection = lambda s: tuple(v for i, v in enumerate(example.cube.signature(s)) if i != omitted)
                finding = example.inspect_task(self.cases, projection, example.cube.signature)
                self.assertFalse(finding.sufficient)
                self.assertEqual(finding.payloads, 32)

    def test_five_bits_can_also_lose_the_conjunction(self):
        finding = example.inspect_task(self.cases, lambda s: example.cube.signature(s)[:5], example.all_requirements)
        self.assertFalse(finding.sufficient)

    def test_empty_class_is_rejected(self):
        with self.assertRaises(ValueError):
            example.inspect_task((), str, str)

    def test_duplicate_case_identity_is_rejected(self):
        with self.assertRaises(ValueError):
            example.inspect_task((("same", 0), ("same", 1)), str, str)

    def test_local_passes_are_equal_before_and_after_a_material_change(self):
        states = dict(self.material)
        self.assertEqual(example.local_results(states["stable"]), (True, True, True))
        self.assertEqual(example.local_results(states["changed-condition"]), (True, True, True))
        self.assertTrue(example.cube.p5(states["stable"]))
        self.assertFalse(example.cube.p5(states["changed-condition"]))
        self.assertFalse(example.inspect_task(self.material, example.local_results, example.cube.p5).sufficient)

    def test_completed_requalification_changes_the_basis_answer(self):
        states = dict(self.material)
        before, after = states["changed-condition"], states["requalified-condition"]
        self.assertEqual(before.records, after.records)
        self.assertEqual(example.local_results(before), example.local_results(after))
        self.assertFalse(example.cube.p5(before))
        self.assertTrue(example.cube.p5(after))

    def test_qualified_projection_preserves_the_basis_answer(self):
        self.assertTrue(example.inspect_task(self.material, example.basis_payload, example.cube.p5).sufficient)

    def test_a_basis_answer_does_not_identify_which_source_to_revisit(self):
        states = dict(self.material)
        first, second = states["changed-condition"], states["changed-policy"]
        self.assertFalse(example.cube.p5(first))
        self.assertFalse(example.cube.p5(second))
        self.assertNotEqual(example.reentry_targets(first), example.reentry_targets(second))
        self.assertFalse(example.inspect_task(self.material, example.cube.p5, example.reentry_targets).sufficient)

    def test_qualified_projection_preserves_reentry_targets(self):
        self.assertTrue(example.inspect_task(self.material, example.basis_payload, example.reentry_targets).sufficient)

    def test_redacted_material_does_not_turn_into_a_positive_basis_answer(self):
        finding = example.inspect_task(self.material, lambda s: (example.local_results(s), "UNKNOWN"), example.cube.p5)
        self.assertFalse(finding.sufficient)
        self.assertEqual(finding.collision.payload[-1], "UNKNOWN")

    def test_unknown_answer_is_not_boolean_true(self):
        cases = (("unknown", "UNKNOWN"), ("established", "SATISFIED"))
        self.assertTrue(example.inspect_task(cases, lambda s: s, lambda s: s).sufficient)
        self.assertFalse(example.inspect_task(cases, bool, lambda s: s).sufficient)

    def test_satisfied_basis_does_not_grant_authority(self):
        authorized = example.cube.construct((1, 1, 1, 1, 1, 1))
        unauthorized = example.cube.construct((1, 1, 1, 0, 1, 1))
        self.assertTrue(example.cube.p5(authorized))
        self.assertTrue(example.cube.p5(unauthorized))
        self.assertTrue(example.cube.p4(authorized))
        self.assertFalse(example.cube.p4(unauthorized))

    def test_no_execution_has_no_pending_actuation_reentry(self):
        changed = dict(self.material)["changed-condition"]
        held = replace(changed, executes=False)
        self.assertEqual(example.reentry_targets(held), ())
        self.assertTrue(example.cube.p5(held))

    def test_report_records_both_successes_and_adverse_controls(self):
        checks = example.report()["checks"]
        expected = {
            "conjunction_from_one_bit": True, "diagnosis_from_one_bit": False,
            "diagnosis_from_six_bits": True, "conjunction_from_five_bits": False,
            "basis_from_local_results": False, "basis_from_qualified_projection": True,
            "reentry_from_basis_bit": False, "reentry_from_qualified_projection": True,
            "basis_from_redacted_material": False,
        }
        self.assertEqual({name: row["sufficient"] for name, row in checks.items()}, expected)


if __name__ == "__main__":
    unittest.main()
