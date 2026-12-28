# Requirements Traceability Matrix | Banking RAG Assistant

**Document:** RTM_Baseline.md
**Revision:** 0.3 | **Status:** Draft Baseline, Initial Technical Tests Passed, BA Review Pending
**Phase/Module:** Phase 01 / Module 01C
**Evidence date:** 2026-12-28
**Scope:** Foundation configuration, logging and preliminary document validation only.

## Requirements Traceability

| Business ID | Functional ID | Requirement | Implementation | Test / verification | Evidence | Status |
|---|---|---|---|---|---|---|
| BR-003 | FR-001 | Load and validate configuration | `src/validation_utils.py`; `config/settings.yaml` | `test_config_loads`; `test_missing_config_raises` | Local pytest: 4 passed overall | PASS - foundation |
| BR-003 | FR-002 | Record start/end/duration/outcome | `src/logging_utils.py`; `src/smoke_check.py` | `python -m src.smoke_check` | Local log PASS, duration 0.004 s | PASS - smoke test |
| BR-004 | FR-003 | Validate file extension and size | `src/validation_utils.py` | `test_document_validation`; `test_reject_unsupported_document` | Supported-file and unsupported-extension checks passed | PARTIAL PASS - size-boundary and ingestion tests pending |
| BR-001 | FR-004 | Extract text and source metadata | Planned notebook 01 | To be designed | None | PLANNED |
| BR-001 | FR-005 | Chunk documents with provenance | Planned notebook 02 | To be designed | None | PLANNED |
| BR-001 | FR-006 | Generate embeddings | Planned notebook 03 | To be designed | None | PLANNED |
| BR-001 | FR-007 | Retrieve passages | Planned notebook 04 | To be designed | None | PLANNED |
| BR-002 | FR-008 | Generate grounded answers with citations | Planned notebooks 05-06 | To be designed | None | PLANNED |

## Evidence Summary
- `python -m pytest tests/test_environment.py -v`: 4 passed in 0.18 seconds (user screenshot).
- `python -m src.smoke_check`: PASS; timestamps, duration and output path recorded.
- `python -m pip check`: No broken requirements found.
- Local original log: `logs/phase01_module01c.log` (ignored by Git).
- Published summary: `reports/Phase01_Module01C_Execution_Evidence.md` (after commit).

## Open Items
1. FR-003: size-limit and missing-file boundary tests; integration with actual ingestion.
2. FR-004 to FR-008: implement, test and evaluate against proposed acceptance criteria.
3. BA review and simulated stakeholder review remain pending. No external approval implied.
4. SIT/UAT and full RAG acceptance are not yet completed.

**Change note:** Revision 0.3 synchronizes BRD/FRD wording, separates all functional requirements, and links the Phase 01 evidence summary. No RAG implementation status is upgraded.
