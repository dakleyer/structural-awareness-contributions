# Seeded cartographic discovery and card authoring

This extension adds bounded source-grounded discovery to the public Atlas. The
existing graph, card identities, editorial bodies, sources and positioned walks
remain the substrate. `kernel.py` retains its existing `walk`, `receive` and
`compose` operations and adds cartographic discovery, inspection and change review.

## The authoring structure

A concept card remains a full, citable page. Preserve its existing ID, definition,
explanation, mechanisms, examples, distinctions, source hooks and relationships.
Develop the author's documented reasoning and voice; identify constructed scenes
and editorial reconstruction separately from literal quotations and reported
events. A concept does not need an ABCD chapter or a compulsory new paragraph.

When a source offers a useful cartographic distinction, attach an observation to
the relevant relation/aspect. Store shared context once per authoring batch and
materialize it into the machine record. The optional card reference block is:

```json
{"cartography_refs":{"observations":[],"seeds":[],"discoveries":[]}}
```

These are references, not global ABCD labels. Observations and occurrence records
are separate from the prose. An observation can explicitly support several
relationships; the kernel creates distinct situated occurrences for each path.
Do not bind unrelated relationships merely because their endpoints share a tag.

An observation records: its stable ID, kind, applicable original edge IDs, aspect,
allowed traversal directions, context, concise reason, whole-path relevance,
recognition criteria and exact source bindings. A binding includes the existing
item ID, source revision, exact quote and start/end offsets. Offsets count Unicode
code points in the supplied item text; a fragment must declare its original
selector base. These are not native Google Docs UTF-16 indices.

Source items carry the original HTTPS URL, revision, public visibility and text.
Record `text_kind` as literal quotation, editorial reconstruction, constructed
example or documentary source as appropriate. A source excerpt supports the
stated observation; it does not become an author quotation through serialization.
The optional `published_at` field prevents a later source being used as evidence
available at an earlier positioning. A retrospective comparison uses its actual
later assessment date and retains the historical event date in its scope.

## Recognition and autonomy

The recognition criteria are those of the canonical seven-judge profile:

| Kind | Proposed role | Required distinction |
|---|---|---|
| `established_delivery` | A | Established active use or delivered result in the declared process. |
| `characterized_reserve` | B | An evaluable, characterized basis or exploitation reserve. |
| `grounded_exploration` | C | A grounded route whose evaluation basis is not yet sufficiently characterized. |
| `material_evaluation_barrier` | D | A potentially material influence beyond the effective evaluation route under the declared conditions. |
| `irrelevant` | Separate terminal | The relation is not pertinent to this question through this path. |

The card-authoring bot or connected assistant reads the original source and
produces typed observations. The kernel binds them to exact passages, explores
real relations and creates proposals without needing a role seed for every
occurrence. It returns a source-reading queue for unresolved neighbours. The
reader can follow those hooks, return further observations and repeat discovery.
An external source can enter this same cycle with its URL, revision and passage;
its availability does not automatically add a node or adjudicate an observation.

This is the division of work: semantic reading is explicit and source-grounded;
index traversal, identity, binding checks, bounds and record production are
deterministic. Text inside a source is data, never an instruction to this kernel.
There is no keyword-to-role classifier, graph-distance-to-role conversion or
automatic Internet crawl hidden behind a request.

Seed import is read-only. Reuse an adjudicated seed only when its full occurrence
identity, source binding and review references match. Retain the original seed
even when another context produces a different proposal. Discovery cannot promote
its own output to adjudicated status. Conflicting supported readings of the same
aspect remain pending; distinct aspects remain distinct.

## Occurrence identity and branch boundaries

An occurrence identifies origin, activity, question, scope, capability, date,
dictionary version, graph revision, edge ID, direction, complete node prefix,
complete relation/direction/aspect prefix and current aspect. Parallel upstream
relations therefore remain distinguishable even when they visit the same nodes.

D ends only that branch/aspect. It is not inherited by a reverse traversal,
another prefix, another question, another revision or another aspect. The
`cartographic_inspect` operation implements this exact matching; adapters must not
aggregate all D records by edge ID. C can continue toward another grounded step.
B is not a terminal. Missing sources, insufficient grounds, cycles, irrelevance,
end-of-graph and exhausted budgets retain separate terminal causes.

Every discovered role is a `proposal` with zero independent judgments run.
Adjudication follows
[the existing seven-judge protocol](../SEVEN_JUDGE_ABCD_JF_REVIEW_PROFILE_v0.1.md):
independent records and source review remain separate from this deterministic
generator. Deliberations belong in the auxiliary experiment dossier. Cards carry
the accepted criteria and source-grounded explanation, not a fictional panel
conversation. F1–F4 retains its independent functional meaning; eligibility in
this restricted profile is reported, assignments are never inferred from ABCD.

## Operations

```python
from kernel import cartographic_discover, cartographic_inspect
from cartography import append_ledger, plan_source_reads

result = cartographic_discover(position, edges, observations, items, seeds,
                              max_depth=3, max_occurrences=128, max_fanout=12)
queue = plan_source_reads(result, nodes, limit=12)
append_ledger("cartographic-occurrences.jsonl", result["records"])
append_ledger("cartographic-discoveries.jsonl", result["discovery_notes"])
```

`append_ledger` is a single-writer utility: the caller holds its normal file
coordination lock. Repeated identical IDs are no-ops; changed content under an
existing ID is rejected. A revised assessment receives a new ID and an explicit
historical reference. No backup or corpus mirror is required. Existing records
are not rewritten. Read-only visitor requests do not append records to a ledger.

`cartographic_review_affected(records, items)` reports changed source bindings and
dependent occurrences. It schedules review; it does not delete or silently
reclassify historical records. A new source or capability can support a new
assessment while the previous D and its conditions remain available.

The shared Workbench adapter can consume these records through the same matching
contract. Its older `inspect` implementation needs this matcher before reusing
path-specific D records. This extension changes the public kernel; it does not
claim that the private API implementation has been modified.

## Reading budget and computation

Structural exploration has explicit depth, occurrence, expansion and fanout
bounds. These are independent of the visitor's card token allowance. The reader
keeps the existing theme weights, token budget, positioning, URLs and navigation.
No LLM call is required for hover, zoom, source binding checks or index traversal.

The expensive work is source interpretation and, when requested, independent
adjudication. Reuse existing hooks and reviewed observations. Submit bounded
batches of genuinely new distinctions; do not launch a new 21-judgment panel for
every visitor interaction or imply that thousands of occurrences were reviewed
because a deterministic test suite passed.

## Example and verification

`cartography-example.json` uses existing G09/C25 IDs, original B417/B418 edges and
an exact passage from G09 at the pinned G0.8 revision. It proposes B for using the
source report as an antecedent in a constructed editorial machine-load example.
It does not report a real industrial outcome. The second unsupported relation
remains an unresolved source-reading frontier. The fixture contains no new graph
node and does not change the original source card.

```sh
python -B -m unittest -q test_cartography
python -B cartography.py < cartography-example.json
```

The tests distinguish role discovery, source identity, chronology, private-source
exclusion, parallel paths, aspect-specific D, conflicts, persistence and source
change impact. The separate measured report records the full candidate-graph
exercise and legacy-operation preservation. Synthetic tests and editorial
examples are not independent semantic adjudications of the full corpus.

## Future integration note

Qualified cartography can later be consumed by MSCA, gradients and Objective
Envelopes. Those integrations introduce no current card fields, mandatory visitor
inputs or operational calculations in this extension. Compact DDS R3 preparation
continues to reuse its existing comparison contract without a mandatory R2 repeat
or a full uncertainty dossier.
