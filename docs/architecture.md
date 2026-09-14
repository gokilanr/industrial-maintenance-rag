# Industrial Maintenance & Safety RAG System — Architecture

## 1. Overview

The Industrial Maintenance & Safety RAG System is a serverless,
document-grounded question-answering application built on AWS.

The system is designed to answer questions related to:

- Industrial maintenance
- CNC troubleshooting
- FANUC alarms and diagnostics
- Machine safeguarding
- Hazardous energy
- Lockout/tagout
- Employee safety
- Maintenance procedures

The application combines Amazon Bedrock Knowledge Bases, Agentic Retrieval,
Amazon Nova Lite, Bedrock Guardrails, Automated Reasoning, AWS Lambda,
Amazon API Gateway, Amazon S3, and Amazon CloudWatch.

A Streamlit application provides the user interface for submitting questions
and displaying grounded answers, source documents, supporting evidence,
performance metrics, and backend diagnostics.

The architecture is intentionally serverless and cost-conscious because this
is a portfolio project rather than a continuously operating production
service.

---

# 2. High-Level Architecture

```text
                                ┌──────────────────────────────┐
                                │            USER              │
                                │                              │
                                │  Maintenance / Safety        │
                                │  Question                    │
                                └───────────────┬──────────────┘
                                                │
                                                │
                                                ▼
                                ┌──────────────────────────────┐
                                │       STREAMLIT FRONTEND     │
                                │                              │
                                │       Local Python App       │
                                │                              │
                                │  • Question input            │
                                │  • Grounded answer           │
                                │  • Source documents          │
                                │  • Supporting evidence       │
                                │  • Response metrics          │
                                │  • Pipeline diagnostics      │
                                └───────────────┬──────────────┘
                                                │
                                                │ HTTPS
                                                │ POST /ask
                                                ▼
                                ┌──────────────────────────────┐
                                │       AMAZON API GATEWAY     │
                                │                              │
                                │          HTTP API            │
                                │                              │
                                │          POST /ask           │
                                └───────────────┬──────────────┘
                                                │
                                                │
                                                ▼
                                ┌──────────────────────────────┐
                                │          AWS LAMBDA          │
                                │                              │
                                │  industrial-maintenance-     │
                                │  rag-api                     │
                                │                              │
                                │  • Request handling           │
                                │  • Agentic Retrieval          │
                                │  • Guardrail integration      │
                                │  • Automated Reasoning        │
                                │  • Citation processing        │
                                │  • Evaluation                 │
                                │  • Error handling              │
                                └───────────────┬──────────────┘
                                                │
                                                │
                         ┌──────────────────────┼──────────────────────┐
                         │                      │                      │
                         ▼                      ▼                      ▼
              ┌────────────────────┐ ┌────────────────────┐ ┌────────────────────┐
              │  BEDROCK AGENTIC   │ │ BEDROCK GUARDRAILS │ │  AUTOMATED         │
              │     RETRIEVAL      │ │                    │ │  REASONING         │
              │                    │ │ • Safety controls  │ │                    │
              │ • Query handling   │ │ • Prompt attacks   │ │ • Policy evaluation│
              │ • KB retrieval     │ │ • Output controls  │ │ • Validation       │
              │ • Retrieval trace  │ │ • AR integration   │ │ • Findings         │
              └─────────┬──────────┘ └────────────────────┘ └────────────────────┘
                        │
                        │
                        ▼
              ┌─────────────────────────────────────────────┐
              │       AMAZON BEDROCK KNOWLEDGE BASE         │
              │                                             │
              │  • Document parsing                         │
              │  • Document chunking                        │
              │  • Embedding generation                     │
              │  • Vector indexing                          │
              │  • Knowledge retrieval                      │
              │  • Source metadata                          │
              │                                             │
              │  Retrieval configuration:                   │
              │  • Hybrid retrieval                         │
              │  • Reranking: NONE in current deployment   │
              └──────────────────────┬──────────────────────┘
                                     │
                                     │
                                     ▼
              ┌─────────────────────────────────────────────┐
              │                  AMAZON S3                   │
              │                                             │
              │              Source Documents                │
              │                                             │
              │  • FANUC / CNC manuals                      │
              │  • OSHA safety documentation                │
              │  • Maintenance procedures                   │
              │  • Technical documentation                  │
              └─────────────────────────────────────────────┘


                         ┌─────────────────────────────────┐
                         │        AMAZON CLOUDWATCH        │
                         │                                 │
                         │  • Lambda logs                  │
                         │  • API Gateway access logs      │
                         │  • Runtime diagnostics          │
                         │  • Request information          │
                         │  • Retrieval observations       │
                         └─────────────────────────────────┘
````

---

# 3. Architecture Components

## 3.1 Streamlit Frontend

The Streamlit application provides the user-facing interface.

The frontend allows users to:

* Enter maintenance questions
* Enter machine-safety questions
* Submit CNC troubleshooting questions
* View generated answers
* View source documents
* View supporting evidence
* View response time
* View backend latency
* View retrieved chunk count
* View document count
* Inspect high-level pipeline diagnostics

The frontend does not directly access AWS Bedrock.

Instead, it communicates with the backend through Amazon API Gateway.

This keeps AWS service access on the backend side of the architecture.

---

# 4. Amazon API Gateway

Amazon API Gateway exposes the Lambda backend through an HTTP API.

The primary application route is:

```text
POST /ask
```

Example request:

```json
{
  "question": "What is lockout tagout?"
}
```

API Gateway forwards the request to the Lambda function.

The API layer provides a clean separation between the frontend and the
AWS backend.

It also provides access logging through Amazon CloudWatch.

---

# 5. AWS Lambda

AWS Lambda acts as the application backend.

The Lambda function is responsible for orchestrating the complete
question-answering workflow.

The main responsibilities include:

1. Receive the user question.
2. Validate the request.
3. Run Bedrock Agentic Retrieval.
4. Retrieve relevant knowledge-base content.
5. Generate a grounded response.
6. Process source citations.
7. Run Automated Reasoning validation.
8. Collect observability information.
9. Return a structured JSON response.

The Lambda function uses environment variables for AWS resource
configuration rather than hard-coding resource identifiers into the
application logic.

---

# 6. Amazon Bedrock Agentic Retrieval

The application uses Amazon Bedrock Agentic Retrieval as the primary
retrieval workflow.

Instead of relying only on a simple similarity search, Agentic Retrieval
allows the retrieval process to determine how the question should be
handled against the knowledge base.

The workflow can:

```text
User Question
      │
      ▼
Interpret Question
      │
      ▼
Search Knowledge Base
      │
      ▼
Evaluate Retrieved Information
      │
      ▼
Continue Retrieval When Required
      │
      ▼
Generate Grounded Response
```

The backend also captures high-level retrieval trace information for
observability.

Internal model reasoning is not exposed to the user.

---

# 7. Amazon Bedrock Knowledge Base

The Knowledge Base provides the document retrieval layer.

The current knowledge base contains technical and safety documentation,
including documents such as:

```text
GE Fanuc Automation CNC Maintenance Manual
OSHA Safeguarding Equipment and Protecting
Employees from Amputations
```

The Knowledge Base is responsible for transforming source documents into
searchable knowledge.

The ingestion process includes:

1. Document ingestion
2. Parsing
3. Chunking
4. Embedding generation
5. Vector indexing
6. Retrieval

The application receives retrieved content together with source metadata
that can be used to construct citations.

---

# 8. Retrieval Configuration

The current retrieval configuration is designed to provide useful
technical search results while keeping the portfolio deployment
cost-conscious.

The system uses:

```text
Knowledge Base Retrieval
        │
        ├── Vector-based knowledge retrieval
        │
        ├── Hybrid retrieval
        │
        └── Reranking: NONE
```

The current Lambda configuration intentionally does not use a separate
reranking model.

This reduces additional inference overhead and cost while keeping the
retrieval pipeline simple for the portfolio deployment.

A reranking model can be evaluated later if retrieval quality becomes a
limiting factor.

---

# 9. Generation Model

## Amazon Nova Lite

The current portfolio deployment uses:

```text
Amazon Nova Lite
amazon.nova-lite-v1:0
```

Nova Lite is used for response generation within the Agentic Retrieval
workflow.

The model was selected for the portfolio deployment primarily because it
provides a practical balance between:

* Response quality
* Latency
* AWS integration
* Operational simplicity
* Inference cost

The application was also experimented with using Claude during development
and testing.

Claude performed well for the application workload, particularly for
technical question answering and response generation.

However, model inference cost was an important consideration for a portfolio
project.

Therefore:

```text
Development / Evaluation
        │
        ├── Claude
        │
        └── Other model comparisons
                 │
                 ▼
Portfolio Deployment
        │
        ▼
Amazon Nova Lite
```

The final deployment intentionally keeps Nova Lite as the generation model
to maintain a lower-cost architecture while still providing strong results
for the project's document-grounded use cases.

---

# 10. Grounded Answer Generation

The response generation process is based on retrieved knowledge-base
content.

The application is designed to instruct the generation workflow to:

* Answer using retrieved technical context.
* Avoid unsupported technical claims.
* Preserve technical identifiers.
* Distinguish alarms from diagnostic codes.
* Preserve program numbers and parameters.
* Avoid inventing maintenance specifications.
* State when available documentation is insufficient.
* Provide source information where available.

The goal is not simply to generate a plausible answer.

The goal is to generate an answer that can be connected back to the
retrieved technical documentation.

---

# 11. Citation and Source Attribution

The Lambda backend processes citations returned by the Bedrock retrieval
workflow.

The response can include:

```text
Answer
   │
   ├── Source document
   ├── Section
   └── Supporting evidence
```

The Streamlit interface groups source information by document.

This allows users to inspect the supporting material behind the generated
answer.

Example:

```text
Sources
├── OSHA3170.pdf
└── OSHA_Machine_Guarding_Checklist.pdf
```

The application also reports:

* Retrieved chunk count
* Documents used
* Request ID
* Backend latency
* Retrieval trace information

---

# 12. Bedrock Guardrails

Amazon Bedrock Guardrails provide an additional safety and policy-control
layer around the application.

The configured guardrail is associated with the Bedrock retrieval workflow
and is also used for Automated Reasoning validation.

The guardrail configuration includes safety controls such as:

* Content filtering
* Prompt-attack protection
* Grounding-related controls
* Output protection

The guardrail is particularly important because the application deals with
industrial maintenance and machine-safety topics.

The guardrail is not intended to replace the source documentation.

Instead, it provides an additional application-level safety control.

---

# 13. Automated Reasoning

Amazon Bedrock Automated Reasoning is integrated as an additional validation
layer.

The architecture separates answer generation from reasoning validation.

```text
                Retrieved Documents
                       │
                       ▼
                Nova Lite Generation
                       │
                       ▼
                 Generated Answer
                       │
                       ▼
              Automated Reasoning
                       │
                       ▼
                Validation Findings
```

The application sends the relevant question and generated answer through
the configured Guardrail/Automated Reasoning workflow.

Automated Reasoning can return findings such as:

```text
VALID
INVALID
SATISFIABLE
IMPOSSIBLE
TRANSLATION_AMBIGUOUS
NO_TRANSLATIONS
TOO_COMPLEX
```

These findings are treated as validation signals.

The application does not assume that every natural-language question must
produce a `VALID` result.

For example:

```text
VALID
```

can indicate that a claim is supported by the configured policy.

While:

```text
TRANSLATION_AMBIGUOUS
```

can indicate that the natural-language content does not map uniquely to
the policy definitions.

Similarly:

```text
SATISFIABLE
```

indicates logical consistency without necessarily proving the claim.

This distinction is important when using Automated Reasoning with
natural-language industrial safety scenarios.

---

# 14. Automated Reasoning Policy

The Automated Reasoning policy represents safety-related concepts and
relationships in a structured form.

Examples of concepts represented by the policy include:

* Hazardous energy
* Lockout/tagout
* Machine servicing
* Machine safeguarding
* Hazardous motion
* Employee exposure
* Safeguarding effectiveness
* Machine operation
* Safety conditions

The policy is tested independently and through application-level scenarios.

The application records Automated Reasoning information including:

```text
Status
Policy units
Policy assessments
Findings
Confidence information
Latency
Action information
```

This information is available to the backend for evaluation and
observability.

---

# 15. Complete Request Flow

A complete user request follows this path:

```text
┌───────────────────────┐
│        USER           │
│                       │
│  Safety / Maintenance │
│       Question        │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│      STREAMLIT        │
│       FRONTEND        │
└──────────┬────────────┘
           │
           │ HTTPS POST /ask
           ▼
┌───────────────────────┐
│    API GATEWAY        │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│       LAMBDA          │
│    RAG BACKEND        │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│   BEDROCK GUARDRAIL   │
│   Safety / Controls   │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│  AGENTIC RETRIEVAL    │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│   KNOWLEDGE BASE      │
│                       │
│  Retrieved Chunks     │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│     NOVA LITE         │
│   Answer Generation   │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│ AUTOMATED REASONING   │
│                       │
│ Policy Validation     │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│       LAMBDA          │
│                       │
│ Answer + Citations    │
│ + Observability       │
└──────────┬────────────┘
           │
           ▼
┌───────────────────────┐
│      STREAMLIT        │
│                       │
│ Answer                │
│ Sources               │
│ Metrics               │
│ Diagnostics           │
└───────────────────────┘
```

---

# 16. Data Flow

## Step 1 — Source Documents

Technical maintenance and safety documents are stored in Amazon S3.

Examples include:

```text
GE Fanuc Automation CNC Maintenance Manual
OSHA Safeguarding Equipment and Protecting Employees from Amputations
```

---

## Step 2 — Knowledge Base Ingestion

Amazon Bedrock Knowledge Bases processes the source documents.

The ingestion process creates searchable representations of the documents.

```text
Amazon S3
   │
   ▼
Document Parsing
   │
   ▼
Chunking
   │
   ▼
Embedding Generation
   │
   ▼
Vector Index
   │
   ▼
Knowledge Base
```

---

## Step 3 — User Question

The user enters a question through Streamlit.

Example:

```text
What does FANUC Alarm 950 indicate?
```

---

## Step 4 — API Request

Streamlit sends the question to:

```text
POST /ask
```

through Amazon API Gateway.

---

## Step 5 — Lambda Processing

Lambda receives the request and starts the RAG workflow.

The backend performs the required retrieval and generation operations.

---

## Step 6 — Agentic Retrieval

Agentic Retrieval searches the Bedrock Knowledge Base for relevant
technical information.

The retrieval process can use multiple retrieval steps when required.

---

## Step 7 — Grounded Generation

Amazon Nova Lite generates the answer using retrieved context.

The answer is intended to remain grounded in the available documents.

---

## Step 8 — Automated Reasoning Validation

The generated response is evaluated using the configured Automated
Reasoning policy.

The backend records the resulting findings and validation information.

---

## Step 9 — Citation Processing

Lambda resolves citation references and associates them with the retrieved
source documents.

---

## Step 10 — API Response

Lambda returns a structured response containing information such as:

```json
{
  "question": "...",
  "answer": "...",
  "citations": [],
  "automated_reasoning": {},
  "observability": {}
}
```

---

## Step 11 — Streamlit Presentation

The frontend displays:

```text
Grounded Answer
       │
       ├── Response
       │
       ├── Response Time
       ├── Backend Latency
       ├── Retrieved Chunks
       ├── Documents Used
       │
       ├── Pipeline Diagnostics
       │
       └── Supporting Sources
```

---

#
---


# 17. LLMOps and CloudWatch Observability

Observability is implemented at multiple levels of the application.

The architecture uses Amazon CloudWatch for application monitoring and
Amazon Bedrock model-invocation monitoring for model-level visibility.

```text
                         ┌───────────────────────────────┐
                         │       USER REQUEST            │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │        API GATEWAY             │
                         │                               │
                         │   Request / Access Metrics    │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │           LAMBDA               │
                         │                               │
                         │  • Invocations                │
                         │  • Duration                   │
                         │  • Errors                     │
                         │  • Request ID                 │
                         │  • Backend latency             │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │    AGENTIC RETRIEVAL          │
                         │                               │
                         │  • Retrieved chunks            │
                         │  • Retrieval trace             │
                         │  • Retrieval latency           │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │       KNOWLEDGE BASE           │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │        AMAZON NOVA LITE        │
                         │                               │
                         │  Model Invocation Metrics       │
                         │                               │
                         │  • Input tokens                │
                         │  • Output tokens               │
                         │  • Total tokens                │
                         │  • TTFT                        │
                         │  • Invocation latency          │
                         │  • Invocation count            │
                         │  • Errors                       │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │       GUARDRAILS               │
                         │                               │
                         │  Safety / Prompt Protection    │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │    AUTOMATED REASONING         │
                         │                               │
                         │  • Policy status               │
                         │  • Findings                    │
                         │  • Confidence                  │
                         │  • Validation signals          │
                         └───────────────┬───────────────┘
                                         │
                                         ▼
                         ┌───────────────────────────────┐
                         │          STREAMLIT             │
                         │                               │
                         │  • Answer                      │
                         │  • Sources                     │
                         │  • Latency                     │
                         │  • Retrieved chunks             │
                         │  • Diagnostics                  │
                         └───────────────────────────────┘


              ┌──────────────────────────────────────────────┐
              │              AMAZON CLOUDWATCH                │
              │                                              │
              │  Custom RAG Dashboard                        │
              │  • Lambda metrics                            │
              │  • API activity                              │
              │  • Retrieval metrics                         │
              │  • Latency                                   │
              │  • Application diagnostics                   │
              │                                              │
              │  Bedrock Model Monitoring                     │
              │  • Token usage                               │
              │  • TTFT                                     │
              │  • Model invocation latency                   │
              │  • Invocation counts                          │
              │  • Errors                                    │
              └──────────────────────────────────────────────┘

Amazon CloudWatch provides operational visibility into the AWS backend.

## Lambda Observability

The backend records information such as:

* Request ID
* Backend latency
* Retrieved result count
* Citation information
* Trace event count
* Trace warnings
* Trace failures
* Retrieval trace steps
* Automated Reasoning information

---

## API Gateway Observability

API Gateway access logs provide information such as:

* Request ID
* Request time
* HTTP method
* Route
* HTTP status
* Protocol
* Response length
* Source information

Example:

```text
POST /ask
HTTP 200
```

---

## Streamlit Metrics

The frontend displays useful request-level metrics.

Example:

```text
Response time       ~7–9 seconds
Backend latency     ~6–8 seconds
Retrieved chunks    5
Documents used      1–2
```

Actual values vary by request and AWS service execution time.

These metrics are presented for application observability and demonstration
rather than as formal performance benchmarks.

---

# 18. IAM and Access Control

The Lambda function uses a dedicated IAM execution role.

The role provides the permissions required by the application to interact
with:

* Amazon Bedrock Agentic Retrieval
* Bedrock Knowledge Bases
* Retrieved document content
* Foundation model invocation
* Bedrock Guardrails
* Automated Reasoning
* CloudWatch logging

The Knowledge Base uses its own service role for Knowledge Base operations.

The architecture separates service responsibilities rather than using an
administrative AWS role for the application.

---

# 19. Security Design

The application includes several security controls.

## IAM

AWS IAM controls access between application components.

The Lambda backend uses an execution role rather than embedded AWS
credentials.

---

## Guardrails

Bedrock Guardrails provide an application-level safety layer.

---

## Prompt-Attack Protection

Prompt-attack protection is enabled through the configured Guardrail.

This provides protection against common malicious or manipulative prompt
patterns.

It should not be considered a guarantee against every possible
obfuscated or adversarial input.

---

## Secrets

The Streamlit application stores the API endpoint through Streamlit
secrets rather than hard-coding deployment-specific configuration into the
application.

Example:

```toml
API_URL = "https://YOUR_API_GATEWAY_ENDPOINT/ask"
```

Secrets and private configuration should not be committed to source
control.

---

## Internal Reasoning Protection

The frontend displays high-level pipeline diagnostics but does not expose
hidden model reasoning or chain-of-thought.

---

# 20. Cost-Conscious Design

This project is intentionally designed as a cost-conscious portfolio
application.

The architecture uses managed and serverless AWS services wherever
practical.

The design avoids unnecessary continuously running infrastructure.

The project does not require:

```text
EC2
RDS
Self-managed OpenSearch
Provisioned model throughput
NAT Gateway
VPC infrastructure
AgentCore Runtime
X-Ray
Model invocation logging
```

The Streamlit application runs locally during development and demonstration,
which avoids the cost of maintaining a continuously running frontend server.

---

# 21. Model Selection and Cost Trade-Off

Model selection was treated as an engineering trade-off rather than simply
choosing the most capable model.

Claude was used during development and testing and provided strong
performance for the application's technical question-answering workload.

However, the cost of model inference is an important consideration for a
portfolio project that may be run repeatedly during development,
demonstrations, and testing.

The final portfolio architecture therefore uses:

```text
Amazon Nova Lite
```

as the production generation model.

The decision provides a practical balance between:

```text
Quality
   +
Latency
   +
AWS Integration
   +
Cost
```

The architecture remains modular enough to evaluate a different foundation
model later without redesigning the entire RAG system.

---

# 22. Testing and Validation

The system has been tested using multiple categories of questions.

## CNC Troubleshooting

Example:

```text
What does FANUC Alarm 950 indicate?
```

The system retrieves relevant FANUC maintenance documentation and generates
a document-grounded response.

---

## PMC Diagnostics

Example:

```text
What information does PMC diagnostic code PC050 provide?
```

The system retrieves relevant maintenance information and preserves the
technical diagnostic identifier in the generated response.

---

## Machine Safety

Example:

```text
What are the main methods used to safeguard machinery?
```

The system retrieves relevant OSHA safety documentation and provides a
grounded response.

---

## Hazardous Energy

Example:

```text
A machine is stopped, but it is still connected to its energy source.
Can an employee begin maintenance?
```

The system retrieves relevant hazardous-energy and lockout/tagout
documentation and generates a grounded safety response.

---

## Employee Training

Example:

```text
What training should employees receive before operating or maintaining
machinery?
```

The system retrieves relevant safety documentation and presents the
training requirements in a structured response.

---

## Source Attribution

The Streamlit application displays the source documents used to support
the response.

The frontend can show:

```text
Retrieved chunks
Documents used
Source document
Section
Supporting evidence
```

---

## Automated Reasoning

Automated Reasoning was tested against safety scenarios involving concepts
such as:

* Lockout/tagout
* Hazardous energy
* Machine servicing
* Safeguarding
* Machine operation
* Employee exposure

The validation layer can produce findings including:

```text
VALID
INVALID
SATISFIABLE
TRANSLATION_AMBIGUOUS
NO_TRANSLATIONS
```

These outcomes are retained as part of the application's validation and
evaluation workflow.

---

# 23. Current Performance

The current Streamlit deployment demonstrates successful end-to-end
operation of the architecture.

Observed interactive requests generally complete in approximately:

```text
7–9 seconds
```

with backend latency commonly around:

```text
6–8 seconds
```

A typical request can retrieve:

```text
5 chunks
```

from approximately:

```text
1–2 source documents
```

depending on the question.

These values are observational results from the portfolio environment and
should not be interpreted as fixed AWS service performance guarantees.

The primary goal is reliable end-to-end functionality rather than
benchmarking the system for production-scale traffic.

---

# 24. Current Limitations

The system is a portfolio and engineering demonstration rather than a
certified industrial safety system.

Current limitations include:

* Retrieval quality depends on the available knowledge base.
* The knowledge base contains a limited document set.
* Highly specific questions may not always retrieve sufficient context.
* Natural-language safety scenarios can be ambiguous.
* Automated Reasoning depends on the quality of policy definitions.
* Automated Reasoning may report translation ambiguity for complex
  natural-language scenarios.
* Retrieval and model inference introduce latency.
* Prompt-attack protection does not guarantee detection of every possible
  adversarial input.
* The system does not replace site-specific safety procedures.
* The system does not replace qualified safety professionals.
* The system does not replace manufacturer procedures or applicable
  regulations.

---

# 25. Future Improvements

Potential future improvements include:

1. Expand the FANUC and CNC document collection.
2. Add additional authoritative machine-safety documentation.
3. Expand the Automated Reasoning policy.
4. Build a larger automated evaluation dataset.
5. Measure retrieval precision systematically.
6. Measure answer-grounding quality.
7. Add structured user feedback.
8. Add authentication and authorization.
9. Deploy the Streamlit frontend to a managed hosting environment.
10. Add infrastructure-as-code using AWS CDK or Terraform.
11. Add CI/CD for automated deployment.
12. Evaluate reranking if retrieval quality requires it.
13. Evaluate alternative foundation models as cost and quality requirements
    change.

---

# 26. AWS Services

| AWS Service                      | Role                                             |
| -------------------------------- | ------------------------------------------------ |
| Amazon S3                        | Source document storage                          |
| Amazon Bedrock Knowledge Bases   | Document ingestion and knowledge retrieval       |
| Amazon Bedrock Agentic Retrieval | Retrieval orchestration                          |
| Amazon Nova Lite                 | Final portfolio generation model                 |
| Amazon Bedrock Guardrails        | Safety and prompt-attack protection              |
| Automated Reasoning              | Policy-based validation and reasoning assessment |
| AWS Lambda                       | Serverless application backend                   |
| Amazon API Gateway               | HTTP API endpoint                                |
| Amazon CloudWatch                | Logs, metrics, and observability                 |
| AWS IAM                          | Service access control                           |

---

# 27. Architecture Design Principles

The project follows several engineering principles.

## Grounded over Generated

The application prioritizes retrieved technical evidence rather than
unrestricted model generation.

---

## No Unsupported Technical Claims

The system is designed to avoid inventing:

* Alarm meanings
* Diagnostic codes
* Parameters
* Maintenance values
* Troubleshooting procedures
* Safety requirements

when sufficient source evidence is unavailable.

---

## Managed AWS Services

The architecture uses managed AWS services to reduce infrastructure
management overhead.

---

## Serverless

The primary backend uses:

```text
API Gateway
     +
Lambda
     +
Amazon Bedrock
     +
Amazon S3
```

This avoids maintaining traditional application servers.

---

## Cost Consciousness

The project uses Nova Lite for the final portfolio deployment because it
provides a practical balance between quality and inference cost.

More expensive models can be evaluated separately when additional quality
is required.

---

## Observable

The system captures useful operational information without exposing
internal model reasoning.

---

## Safety First

Guardrails and Automated Reasoning provide additional safety and validation
layers around the document-grounded generation workflow.

---

# 28. Portfolio Scope

This project demonstrates an end-to-end AWS Generative AI application
rather than a production industrial control system.

The portfolio implementation demonstrates:

```text
                    ┌────────────────────────┐
                    │   Industrial Problem    │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │      Document RAG       │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │   Agentic Retrieval     │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │      Nova Lite          │
                    │   Grounded Generation   │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │      Guardrails         │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │  Automated Reasoning    │
                    │      Validation         │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │     Source Citations    │
                    └───────────┬────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │      Streamlit UI       │
                    └────────────────────────┘
```

The result is a complete serverless Generative AI application that combines
RAG, agentic retrieval, model generation, safety controls, reasoning
validation, source attribution, and operational observability.

---

# 29. Disclaimer

This application is an AI-assisted technical information retrieval and
question-answering demonstration.

It is not a substitute for:

* Manufacturer documentation
* OSHA or other applicable regulatory requirements
* Site-specific safety procedures
* Employer policies
* Qualified maintenance personnel
* Qualified safety professionals
* Formal engineering assessments

Safety-critical information must always be verified against the applicable
authoritative documentation and site-specific procedures before performing
maintenance or operating machinery.

````

