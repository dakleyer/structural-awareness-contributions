# Browse the corpus

Use the [programme homepage](../README.md) for a first reading. This index takes you to the maintained entry for each subject and to the files behind it. The folder column includes supporting evidence, code, images, working notes and preserved editions.

## Corpus areas

| Area | Reader entry | Files |
| --- | --- | --- |
| Programme and project files | [Programme overview](../README.md) · [How to contribute](../CONTRIBUTING.md) | [Repository root](../) |
| Architecture | [Ecosystem Positioning in one page](../architectural-contributions/ecosystem-positioning/README.md#one-page-reading-route) | [Architectural contributions](../architectural-contributions/) |
| Ecosystem Awareness | [Architecture and requirements](../research/ecosystem-awareness/README.md) · [UC21, UC20 and DDS](../research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md#cases-method-and-evidence) · [Campaigns in development](../research/ecosystem-awareness/campaigns-in-development/INDEX.md) | [Ecosystem Awareness files](../research/ecosystem-awareness/) |
| Regime Awareness | [Regime Awareness](../research/regime-awareness/README.md) · [Early-warning systems](../research/regime-awareness/minimalistic-early-warning-systems/README.md) | [Regime Awareness files](../research/regime-awareness/) |
| Structural Awareness research | [Mathematical reading route](../research/structural-awareness/README.md) · [Current English articles and supplement](../research/structural-awareness/publications/PUBLICATIONS.md#current-english-editions) | [Mathematical research and publications](../research/structural-awareness/) |
| Minimum Sufficient Control | [Standard and supporting documents](../standards/minimum-sufficient-control/README.md) | [Standards files](../standards/) |
| Applied research | [Cost of Clarity in Riviera Maya mobility](../applied-research/cost-of-clarity-rup/README.md) | [Applied research files](../applied-research/) |
| Submissions and pre-submission work | [Packages and filing status](../submissions/README.md) · [ITU-T FG-TIDA source packages](../submissions/itu-fg-tida/2026-theme-contributions/README.md) | [Submission files](../submissions/) |
| FG-TIDA discussion visuals | [Contribution and discussion history](../research/ecosystem-awareness/fg-tida/provenance/05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.md) | [Discussion attachments by theme](../fg-tida/) |
| Presentations | [Decks and version manifest](../presentations/ecosystem-positioning/PRESENTATION_MANIFEST.md) | [Presentation files](../presentations/) |
| Document governance | [Document control](../DOCUMENT_CONTROL.md) · [Claim and attribution rules](CLAIM_BOUNDARIES.md) · [Current review and incorporation queue](../research/ecosystem-awareness/WORKPLAN.md#current-incorporation-queue) | [Audit, preservation and control files](./) |
| Maintenance scripts | [Document verifier](../scripts/check_document_integrity.py) · [Index verifier](../scripts/check_corpus_index.py) | [Scripts](../scripts/) |
| GitHub workflows | [Documentation integrity workflow](../.github/workflows/document-integrity.yml) | [GitHub configuration](../.github/) |

## Find one file or follow its history

- Browse the folder for its area or search paths in the [complete Git tree](https://api.github.com/repos/dakleyer/structural-awareness-contributions/git/trees/main?recursive=1). The root row covers files sitting directly at the top level.
- For review work, start with the [incorporation queue](../research/ecosystem-awareness/WORKPLAN.md#current-incorporation-queue) or the [DDS review packet register](../research/ecosystem-awareness/review-packets/README.md). Each proposal or packet gives its own status and sources.
- For external records, use the [submission library](../submissions/README.md) for filing status and the [FG-TIDA application package](../research/ecosystem-awareness/fg-tida/README.md) for interface work and [charter preparation](../research/ecosystem-awareness/fg-tida/charter/README.md). Use the file's Git history when citing an exact earlier edition.

## Maintain the index

When adding a file, check that it belongs to one listed area and that the area's reader entry points to any new primary document. Update the table when a new area needs its own route. Run `python scripts/check_corpus_index.py` from the repository after committing the change. To generate a file-level catalogue for that revision, use `python scripts/check_corpus_index.py --inventory corpus-inventory.json` and keep the output as a review artifact. The Documentation integrity workflow runs the same check on pull requests and on demand.
