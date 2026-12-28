# Requirements Traceability Matrix | Banking RAG Assistant

**Document:** RTM_Baseline.md
**Project:** Banking-RAG-Assistant
**Phase/Module:** Phase 01 / Module 01C
**Status:** Draft Baseline | Initial Technical Tests Passed | BA Review Pending
**Evidence date:** 2026-12-28 
**Scope:** Configuration, logging and preliminary document validation only. No end-to-end RAG pipeline is implemented or validated.

## Requirements Traceability

| Business ID | Functional ID | Requirement / Scope | Implementation | Test / Verification | Evidence | Status |
|---|---|---|---|---|---|---|
| BR-003 | FR-001 | Load and validate required configuration sections | `src/validation_utils.py`, `config/settings.yaml` | `tests/test_environment.py::test_config_loads`; `test_missing_config_raises` | Local pytest output: 4 tests passed overall | PASS - foundation only |
| BR-003 | FR-002 | Capture module start, end, duration and outcome | `src/logging_utils.py`, `src/smoke_check.py` | `python -m src.smoke_check` | Local `logs/phase01_module01c.log`, status PASS, duration 0.004 seconds | PASS - smoke test |
| BR-004 | FR-003 | Validate document extension and maximum size before ingestion | `src/validation_utils.py` | `test_document_validation`; `test_reject_unsupported_document` | Local pytest output; supported-file and unsupported-extension checks passed | PARTIAL PASS - ingestion integration and size-boundary tests pending |
| BR-001 | FR-004 | Extract document text and source metadata | Planned notebook 01 | To be designed | None | PLANNED |
| BR-001 | FR-005 | Chunk documents with provenance | Planned notebook 02 | To be designed | None | PLANNED |
| BR-001 | FR-006 | Generate embeddings | Planned notebook 03 | To be designed | None | PLANNED |
| BR-001 | FR-007 | Retrieve relevant passages | Planned notebook 04 | To be designed | None | PLANNED |
| BR-002 | FR-008 | Generate grounded answers with citations | Planned notebooks 05-06 | To be designed | None | PLANNED |

## Execution Evidence Summary

- Environment: Python 3.12.10, dedicated F: drive virtual environment.
- Test command: `python -m pytest tests/test_environment.py -v`
- Observed result: 4 passed in 0.18 seconds (from screenshot).
- Smoke command: `python -m src.smoke_check`
- Observed result: PASS; start/end timestamps, configuration sections, output path and duration logged.
- Log location: `logs/phase01_module01c.log` (local only; ignored by Git).
- Verification level: Developer-run technical checks; not SIT, UAT, independent BA sign-off or production acceptance.

## Open Validation Items

1. Add size-limit boundary and missing-file tests for FR-003.
2. Validate FR-003 within the actual document-ingestion notebook.
3. Design individual test cases and acceptance criteria for FR-004 through FR-008.
4. Produce a sanitized execution summary for version-controlled evidence, without publishing raw local logs or sensitive data.
5. Review BRD/FRD mapping and obtain portfolio-author baseline approval; do not imply external stakeholder approval.

## Change Control

- Revision: 0.2 (draft, after Phase 01 Module 01C local verification).
- Existing README and implementation roadmap remain unchanged until the next synchronized documentation update.
