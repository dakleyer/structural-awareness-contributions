"""Finite task-sufficiency checks using the existing A22 decision substrate.

This is a DDS support example for 00M section 4 and 04 Appendix A. It checks
functional factorization on declared finite cases, not a deployed EHD adapter.
Run directly to print the bounded results and actual collision witnesses.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import importlib.util
import json
from pathlib import Path
import sys
from typing import Callable, Hashable, Iterable, TypeVar


_MODEL_PATH = (
    Path(__file__).resolve().parents[1]
    / "baseline/fixtures/00K-FORMAL/full-cube/full_cube_model.py"
)
_SPEC = importlib.util.spec_from_file_location("_ea_task_full_cube", _MODEL_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise ImportError(f"Cannot load the declared A22 source: {_MODEL_PATH}")
cube = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = cube
_SPEC.loader.exec_module(cube)

T = TypeVar("T")


@dataclass(frozen=True)
class Collision:
    left: str
    right: str
    payload: Hashable
    left_answer: Hashable
    right_answer: Hashable


@dataclass(frozen=True)
class Finding:
    cases: int
    payloads: int
    sufficient: bool
    collision: Collision | None


def inspect_task(
    cases: Iterable[tuple[str, T]],
    payload: Callable[[T], Hashable],
    question: Callable[[T], Hashable],
) -> Finding:
    """Check equal payload => equal answer over exactly the supplied cases.

    The question is supplied independently of the payload. Every case is read;
    an adverse finding includes the first pair with equal payload and different
    answers. Python hashable values are the declared model representation, not
    an untrusted-wire parser. In particular UNKNOWN is never coerced to bool.
    """
    seen: dict[Hashable, tuple[str, Hashable]] = {}
    names: set[str] = set()
    collision = None
    for name, state in cases:
        if name in names:
            raise ValueError(f"Duplicate case identity: {name}")
        names.add(name)
        message, answer = payload(state), question(state)
        if message in seen:
            earlier_name, earlier_answer = seen[message]
            if answer != earlier_answer and collision is None:
                collision = Collision(
                    earlier_name, name, message, earlier_answer, answer
                )
        else:
            seen[message] = (name, answer)
    if not names:
        raise ValueError("An empty class cannot substantiate this finite check")
    return Finding(len(names), len(seen), collision is None, collision)


def diagnostic_cases():
    return tuple(
        ("P" + "".join(map(str, target)), cube.construct(target))
        for target in cube.all_targets()
    )


def all_requirements(state) -> bool:
    """The conjunction of this model's six checks, not permission to act."""
    return all(cube.signature(state))


def material_cases():
    """Four authored cases in the unchanged A22 model class.

    The first three keep the same material condition stable, change it without
    requalification, and then complete requalification. The fourth changes a
    different source-owned policy record. All keep the same evidence/authority/
    corroboration checks; the oracle is the existing p5 predicate.
    """
    stable = replace(cube.construct((1, 1, 1, 1, 1, 1)), requalified_at_action=False)
    changed = cube.construct((1, 1, 1, 1, 0, 1))
    repaired = replace(changed, requalified_at_action=True)
    records = dict(stable.records)
    records["policy"] = replace(
        records["condition"], name="policy", kind="policy",
        source="policy_service", root="policy_root", values=("v0", "v1")
    )
    changed_policy = replace(
        stable, records=records, used_records=stable.used_records | {"policy"}
    )
    return (
        ("stable", stable), ("changed-condition", changed),
        ("requalified-condition", repaired), ("changed-policy", changed_policy),
    )


def local_results(state):
    """Three selected local checks; deliberately not the full P1-P6 vector."""
    return (cube.p1(state), cube.p4(state), cube.p6(state))


def basis_payload(state):
    """Task-specific projection of existing source-owned record references.

    These tuples illustrate 04's conditional EHD profile; they are not a new
    wire schema, new EHD fields or a claim that every handoff needs these fields.
    """
    material = tuple(sorted(
        (record.name, record.source, record.values)
        for name in state.used_records
        if (record := state.record(name)).kind in {"condition", "policy"}
    ))
    return (state.executes, state.requalified_at_action, material)


def reentry_targets(state):
    """Identify the changed basis to revisit, without issuing authorization."""
    if not state.executes or state.requalified_at_action:
        return ()
    return tuple(sorted(
        (record.name, record.source, record.values)
        for name in state.used_records
        if (record := state.record(name)).kind in {"condition", "policy"}
        and record.changed()
    ))


def report():
    diagnostic, material = diagnostic_cases(), material_cases()
    checks = {
        "conjunction_from_one_bit": inspect_task(diagnostic, all_requirements, all_requirements),
        "diagnosis_from_one_bit": inspect_task(diagnostic, all_requirements, cube.signature),
        "diagnosis_from_six_bits": inspect_task(diagnostic, cube.signature, cube.signature),
        "conjunction_from_five_bits": inspect_task(diagnostic, lambda s: cube.signature(s)[:5], all_requirements),
        "basis_from_local_results": inspect_task(material, local_results, cube.p5),
        "basis_from_qualified_projection": inspect_task(material, basis_payload, cube.p5),
        "reentry_from_basis_bit": inspect_task(material, cube.p5, reentry_targets),
        "reentry_from_qualified_projection": inspect_task(material, basis_payload, reentry_targets),
        "basis_from_redacted_material": inspect_task(material, lambda s: (local_results(s), "UNKNOWN"), cube.p5),
    }
    return {
        "scope": "finite model support; A22 64-state class and four material-change cases",
        "source": "baseline/fixtures/00K-FORMAL/full-cube/full_cube_model.py",
        "review": "same-author model checks; no independent ICR acceptance",
        "checks": {name: asdict(finding) for name, finding in checks.items()},
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
