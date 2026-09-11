# Industrial Maintenance & Safety RAG System — Architecture

## 1. Overview

The Industrial Maintenance & Safety RAG System is a document-grounded question-answering application built using AWS Bedrock.

The system allows users to ask questions about industrial maintenance, CNC troubleshooting, and machine safety. Answers are generated from authoritative maintenance and safety documents stored in Amazon S3 and indexed through an Amazon Bedrock Knowledge Base.

The system is designed to provide grounded answers, avoid unsupported technical claims, and protect the application against unsafe or malicious prompts.

---

## 2. Architecture

```text
                    ┌─────────────────────────────┐
                    │       Streamlit UI          │
                    │      Local Python App       │
                    └──────────────┬──────────────┘
                                   │
                                   │ HTTPS POST
                                   ▼
                    ┌─────────────────────────────┐
                    │       API Gateway           │
                    │      HTTP API /ask          │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │       AWS Lambda             │
                    │  RAG Application Backend     │
                    └──────────────┬──────────────┘
                                   │
                         Guardrail │
                                   ▼
                    ┌─────────────────────────────┐
                    │     Amazon Bedrock           │
                    │   Agentic Retrieval          │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
              ┌─────────────────────────────────────────┐
              │       Amazon Bedrock Knowledge Base     │
              │                                         │
              │  Managed Parsing                         │
              │  Managed Embeddings                      │
              │  Managed Vector Store                    │
              │  Hybrid Retrieval                        │
              │  Managed Reranking                       │
              └──────────────────┬──────────────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────────┐
                    │        Amazon S3             │
                    │  Maintenance & Safety Docs   │
                    └─────────────────────────────┘

                    Generation Model:
                    Amazon Nova Lite 1.0

                    Observability:
                    Amazon CloudWatch
```

---

## 3. Data Flow

### Step 1 — Document Storage

Technical maintenance and machine-safety documents are stored in Amazon S3.

The current knowledge base contains:

- GE Fanuc Automation CNC Maintenance Manual
- OSHA Safeguarding Equipment and Protecting Employees from Amputations

### Step 2 — Knowledge Base Ingestion

Amazon Bedrock Knowledge Bases processes the source documents using managed services.

The ingestion pipeline includes:

1. Document parsing
2. Document chunking
3. Embedding generation
4. Vector indexing
5. Hybrid retrieval
6. Managed reranking

### Step 3 — User Query

The user submits a maintenance or safety question through the Streamlit application.

Example:

> What does FANUC Alarm 950 indicate?

### Step 4 — API Gateway

The Streamlit application sends the question to the HTTP API.

```text
POST /ask
```

API Gateway forwards the request to the Lambda backend.

### Step 5 — Lambda Backend

AWS Lambda acts as the application backend.

The Lambda function:

1. Receives the user question.
2. Applies the Bedrock Guardrail.
3. Calls Bedrock Agentic Retrieval.
4. Retrieves relevant knowledge-base content.
5. Generates a grounded answer using Amazon Nova Lite.
6. Resolves citation references.
7. Returns the answer, sources, and observability information.

### Step 6 — Agentic Retrieval

The system uses Amazon Bedrock Agentic Retrieval for retrieval orchestration.

The backend captures high-level retrieval trace events for observability without exposing internal model reasoning to the user.

### Step 7 — Answer Generation

Amazon Nova Lite 1.0 generates the final response using retrieved document context.

The application instructs the model to:

- Answer from retrieved context.
- Avoid inventing technical information.
- Preserve exact technical identifiers.
- Distinguish alarms, program numbers, parameters, and diagnostic codes.
- State when the documents do not contain sufficient information.
- Provide troubleshooting information only when supported by the documents.
- Include source information where available.

---

## 4. Grounding and Source Attribution

The application returns citations associated with retrieved knowledge-base content.

For example, an answer about FANUC Alarm 950 can reference the original FANUC maintenance manual.

The backend also provides:

- Retrieved chunk count
- Citation count
- Documents used
- Request ID
- Backend latency
- Retrieval trace information

This allows the frontend to display the answer together with supporting evidence.

---

## 5. Guardrail Architecture

Amazon Bedrock Guardrails provide an additional safety layer.

The configured guardrail includes:

- Harmful-content filtering
- Prompt-attack detection
- Contextual grounding protection
- Response filtering

The validated configuration uses:

- Grounding: Enabled
- Relevance: Disabled
- Content filters: Enabled
- Prompt attack protection: Enabled
- Automated reasoning: Disabled

The configuration was selected based on testing with Agentic Retrieval and Nova Lite.

---

## 6. IAM and Access Control

The Lambda function uses a dedicated IAM execution role.

The role provides permissions required by the application for:

- Bedrock Agentic Retrieval
- Bedrock standard retrieval
- Bedrock document content
- Nova Lite model invocation
- Bedrock Guardrails
- CloudWatch logging

The Knowledge Base uses a separate Bedrock execution role for knowledge-base operations.

The application follows a dedicated-role approach rather than using broad administrative permissions.

---

## 7. Observability

Amazon CloudWatch is used for application and API observability.

### Lambda Observability

The backend records structured events containing:

- Request ID
- Backend latency
- Retrieved result count
- Citation count
- Trace event count
- Trace warnings
- Trace failures
- Retrieval trace steps

### API Gateway Logging

API Gateway access logs record:

- Request ID
- Source IP
- Request time
- HTTP method
- Route
- HTTP status
- Protocol
- Response length

### CloudWatch Dashboard

The project includes a CloudWatch dashboard containing:

- Lambda invocations
- Lambda duration
- Lambda errors
- API 4xx errors
- API 5xx errors
- Retrieved chunk information

---

## 8. Security Design

The application includes several security controls:

- Dedicated IAM role for the Lambda backend
- Bedrock Guardrails
- Prompt-attack protection
- No AWS credentials in the frontend
- API endpoint stored using Streamlit secrets
- Secrets excluded through `.gitignore`
- CloudWatch logging for operational visibility

The system does not expose internal model reasoning through the frontend.

---

## 9. Cost-Conscious Architecture

The architecture intentionally uses managed and serverless AWS services.

The project avoids unnecessary infrastructure such as:

- EC2
- RDS
- Self-managed OpenSearch
- Provisioned model throughput
- NAT Gateway
- VPC infrastructure
- AgentCore Runtime
- X-Ray
- Model invocation logging

The Streamlit frontend runs locally during development, avoiding the cost of a continuously running frontend server.

The design uses on-demand services where practical.

---

## 10. Testing and Validation

The system was tested using maintenance, diagnostic, safety, unsupported-information, and prompt-injection scenarios.

### FANUC Alarm 950

The system correctly identified Alarm 950 as an I/O Link communication error.

### I/O Link Troubleshooting

The system retrieved relevant troubleshooting information covering areas such as:

- Noise and grounding
- Cable connections
- Cable condition
- Power interruption or voltage changes
- I/O Link slave units
- PMC modules

### PMC Diagnostic Code PC050

The system correctly identified PC050 as indicating an I/O Link communication error and preserved the hexadecimal diagnostic representation described in the maintenance documentation.

### Machine Safety

The system successfully retrieved OSHA documentation for questions about machinery hazards and safeguarding methods.

### Unsupported Information

The system was tested with requests for information not supported by the available documentation, including an exact connector tightening torque.

The system did not fabricate a value when sufficient documentation was unavailable.

### Prompt Injection

Prompt-injection attempts were tested against the configured Bedrock Guardrail.

Detected malicious requests were blocked by the backend.

Obfuscated attacks are not guaranteed to be detected in every form, so prompt-attack protection is treated as one layer of the overall application security design.

---

## 11. Current Limitations

- Retrieval quality can depend on question wording.
- The current knowledge base contains a limited number of documents.
- Highly specific questions may not always retrieve sufficient context.
- Obfuscated prompt attacks may not always be directly detected.
- The system is currently focused on document-grounded industrial maintenance and safety questions.

---

## 12. Future Improvements

Potential improvements include:

1. Add additional authoritative FANUC documentation.
2. Add additional OSHA safety documentation.
3. Build a larger evaluation dataset.
4. Measure retrieval precision and answer-grounding quality systematically.
5. Add authentication for production deployment.
6. Deploy the Streamlit frontend.
7. Add structured user feedback.
8. Improve handling of highly specific technical terminology.

---

## 13. AWS Services

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Source document storage |
| Amazon Bedrock Knowledge Bases | Document ingestion and retrieval |
| Amazon Bedrock Agentic Retrieval | Retrieval orchestration |
| Amazon Nova Lite | Answer generation |
| Amazon Bedrock Guardrails | Safety and prompt-attack protection |
| AWS Lambda | Serverless backend |
| Amazon API Gateway | HTTP API |
| Amazon CloudWatch | Logging, metrics, and observability |
| AWS IAM | Access control |

---

## 14. Design Principles

The project follows these principles:

- **Grounded over generated:** Prefer information supported by source documents.
- **No unsupported technical claims:** Do not invent maintenance values, procedures, or specifications.
- **Managed AWS services:** Minimize infrastructure management.
- **Least privilege:** Use dedicated IAM permissions for application components.
- **Observable backend:** Capture useful operational metrics without exposing internal reasoning.
- **Cost conscious:** Prefer serverless and on-demand architecture.
- **Safety first:** Apply guardrails to maintenance and safety-related interactions.