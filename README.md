# Industrial Maintenance & Safety RAG System

An AWS-based Retrieval-Augmented Generation (RAG) system for answering industrial maintenance, CNC troubleshooting, and machine-safety questions using authoritative technical documentation.

The application uses Amazon Bedrock Knowledge Bases with Agentic Retrieval, Amazon Nova Lite, Bedrock Guardrails, AWS Lambda, API Gateway, and CloudWatch.

---

## Problem Statement

Industrial maintenance engineers often need to search large technical manuals and safety documents to identify alarms, understand diagnostic information, and determine appropriate troubleshooting checks.

Traditional document search can require manually searching through multiple PDFs and interpreting technical terminology.

This project provides a document-grounded question-answering interface that retrieves relevant technical information and generates answers based on the available documentation.

The system is designed to reduce unsupported technical responses by grounding answers in retrieved source content.

---

## Key Features

- Document-grounded industrial maintenance Q&A
- FANUC CNC alarm and diagnostic troubleshooting
- Industrial machine-safety questions
- Amazon Bedrock Knowledge Base
- Agentic Retrieval
- Amazon Nova Lite 1.0 for answer generation
- Managed reranking
- Source citations and supporting evidence
- Bedrock Guardrails
- Prompt-attack protection
- Serverless Lambda backend
- API Gateway HTTP API
- CloudWatch observability
- Cost-conscious AWS architecture

---

## Architecture

```text
┌──────────────────────────────┐
│       Streamlit Frontend     │
│       Local Python App       │
└───────────────┬──────────────┘
                │ HTTPS
                ▼
┌──────────────────────────────┐
│       Amazon API Gateway     │
│          POST /ask           │
└───────────────┬──────────────┘
                │
                ▼
┌──────────────────────────────┐
│         AWS Lambda           │
│      RAG Backend API         │
└───────────────┬──────────────┘
                │
                ▼
┌────────────────────────────────────────┐
│          Amazon Bedrock                │
│                                        │
│  Guardrails                            │
│       │                                │
│       ▼                                │
│  Agentic Retrieval                     │
│       │                                │
│       ▼                                │
│  Knowledge Base                        │
│       │                                │
│       ├─ Managed Parser                 │
│       ├─ Managed Embeddings             │
│       ├─ Hybrid Retrieval               │
│       ├─ Managed Reranking              │
│       └─ Managed Vector Store           │
│                                        │
│  Nova Lite 1.0                         │
└────────────────────┬───────────────────┘
                     │
                     ▼
             ┌───────────────┐
             │   Amazon S3   │
             │ Source PDFs   │
             └───────────────┘

        ┌─────────────────────────┐
        │     Amazon CloudWatch   │
        │ Logs / Metrics /        │
        │ Observability           │
        └─────────────────────────┘

        For detailed explanation: docs/architecture.md