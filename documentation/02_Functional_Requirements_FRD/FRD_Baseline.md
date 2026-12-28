# FRD Baseline | Banking RAG Assistant
**Status:** Draft; implementation is not yet complete.

| ID | Functional requirement | Proposed acceptance criterion | Planned module |
|---|---|---|---|
| FR-001 | Read configuration and validate required settings | Missing configuration fails with clear error | Foundation |
| FR-002 | Capture module start, end, duration and outcome | Log records PASS or FAIL with timestamps | Foundation |
| FR-003 | Validate file type and size before ingestion | Invalid files rejected with clear errors | Ingestion |
| FR-004 | Extract text and source metadata | Test corpus yields expected document IDs | Notebook 01 |
| FR-005 | Chunk documents with provenance | Every chunk maps to its source | Notebook 02 |
| FR-006 | Generate embeddings | Embedding count matches eligible chunks | Notebook 03 |
| FR-007 | Retrieve relevant passages | Retrieval evaluation recorded | Notebook 04 |
| FR-008 | Generate grounded answers with citations | Responses checked against retrieved passages | Notebooks 05-06 |
