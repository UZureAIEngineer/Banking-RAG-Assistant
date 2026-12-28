# Business Requirements Document | Banking RAG Assistant

**Revision:** 0.2 | **Status:** Draft baseline, BA review pending | **Updated:** 2026-12-28

## Business context and problem
Banking knowledge can be dispersed across policy, risk, stress-testing and regulatory documents. Searching and interpreting documents manually can be time-consuming and difficult to trace to the original source. This is a proposed portfolio use case, not a measured claim about a particular client.

## Objective
Demonstrate a synthetic-data, document-grounded assistant that retrieves relevant passages, generates traceable answers and records reproducible validation evidence.

## Proposed scope
**In scope:** synthetic banking documents; ingestion, extraction, chunking, metadata/provenance, embeddings, retrieval, grounded Q&A, evaluation and documentation.

**Out of scope for initial release:** live bank/customer data, production deployment, autonomous credit decisions, regulatory certification and external stakeholder sign-off.

## Business requirements
| ID | Requirement | Acceptance intent | Current status |
|---|---|---|---|
| BR-001 | Find relevant knowledge in the approved synthetic corpus | Retrieved passages are relevant and traceable | Planned |
| BR-002 | Provide grounded responses with source references | Answers can be checked against retrieved passages | Planned |
| BR-003 | Produce reproducible processing and test evidence | Start/end, outcome, duration and validation evidence | Foundation smoke test passed; full pipeline pending |
| BR-004 | Reject unsupported inputs and report errors | Unsupported files rejected with clear feedback | Initial unit tests passed; ingestion integration pending |

## Business controls and constraints
- Synthetic or appropriately licensed content only; document provenance must be preserved.
- Unsupported or unanswerable questions must not receive fabricated authoritative answers.
- Test and review results must be documented before a requirement is marked complete.
- The six-notebook architecture remains a proposed delivery sequence.

## Stakeholders and approval
All stakeholder roles in the portfolio register are proposed/simulated. No external approval or business sign-off is claimed. Portfolio author to review and baseline requirements before Phase 02 ingestion.

## Current evidence
Phase 01 Module 01C: four local automated tests passed, logging smoke test passed. See `reports/Phase01_Module01C_Execution_Evidence.md`. These results validate foundation controls only.
