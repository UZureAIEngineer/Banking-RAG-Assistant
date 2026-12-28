# Functional Requirements Document | Banking RAG Assistant

**Revision:** 0.2 | **Status:** Draft baseline, BA review pending | **Updated:** 2026-12-28

## Functional requirements and acceptance criteria
| ID | Functional requirement | Proposed acceptance criterion | Implementation / test reference | Status |
|---|---|---|---|---|
| FR-001 | Load and validate configuration sections | Missing configuration fails with clear error | `src/validation_utils.py`; `test_config_loads`, `test_missing_config_raises` | Foundation PASS |
| FR-002 | Capture module start/end, duration and outcome | Log records timestamps and PASS/FAIL status | `src/logging_utils.py`, `src/smoke_check.py` | Smoke test PASS |
| FR-003 | Validate file extension and maximum size | Invalid files rejected; size boundaries verified | `validate_document`; initial extension tests | PARTIAL: size boundaries and ingestion integration pending |
| FR-004 | Extract text and source metadata | Supported test documents yield expected text and IDs | Notebook 01 (planned) | PLANNED |
| FR-005 | Chunk text with provenance | Every chunk maps to original document | Notebook 02 (planned) | PLANNED |
| FR-006 | Generate embeddings | Count and dimensionality checked against eligible chunks | Notebook 03 (planned) | PLANNED |
| FR-007 | Retrieve relevant passages | Retrieval quality evaluated against test questions | Notebook 04 (planned) | PLANNED |
| FR-008 | Generate grounded answers with citations | Responses checked against retrieved evidence and refusal cases | Notebooks 05-06 (planned) | PLANNED |

## Non-functional requirements (proposed)
- **NFR-001:** Reproducible execution logs and timing for each module.
- **NFR-002:** No secrets, raw confidential data, model weights or generated indexes in Git.
- **NFR-003:** Traceability from business requirement through test evidence.
- **NFR-004:** Explain limitations and reject unsupported/unanswerable inputs.

## Evidence and limitations
Four automated tests passed locally; Module 01C logging smoke test passed. This is not end-to-end ingestion, retrieval or LLM validation. See `reports/Phase01_Module01C_Execution_Evidence.md`.

## Next acceptance work
Add file-size boundary tests, integration testing for ingestion, and explicit retrieval/grounding evaluation criteria before closing FR-003 through FR-008.
