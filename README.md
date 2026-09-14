# Industrial Maintenance & Safety RAG System

An AWS-based Retrieval-Augmented Generation (RAG) system for answering
industrial maintenance, CNC troubleshooting, and machine-safety questions
using document-grounded technical information.

The system combines Amazon Bedrock Knowledge Bases, Agentic Retrieval,
Amazon Nova Lite, Bedrock Guardrails, Automated Reasoning, AWS Lambda,
Amazon API Gateway, Amazon S3, and Amazon CloudWatch.

A Streamlit application provides the user-facing interface and displays
grounded answers, retrieved sources, supporting evidence, and backend
observability information.

## Overview

Industrial maintenance engineers and technicians frequently need to
search large technical manuals, troubleshooting documents, and machine
safety standards to diagnose problems and determine appropriate
maintenance procedures.

Traditional document search can require:

- Searching across multiple PDF manuals
- Identifying the correct technical section
- Interpreting alarm and diagnostic terminology
- Comparing information across maintenance and safety documents
- Verifying that an answer is supported by authoritative documentation

This project provides a document-grounded AI assistant that retrieves
relevant technical information and generates an answer using the retrieved
evidence.

The system is designed around a simple principle:

> Retrieve relevant technical evidence first, then generate an answer
> grounded in the available documentation.

---

# Project Goals

The project was built to demonstrate how a production-style RAG system
can be implemented using managed AWS services.

The primary goals are:

1. Build a serverless RAG backend on AWS.
2. Use Amazon Bedrock Knowledge Bases for document retrieval.
3. Use Agentic Retrieval to improve retrieval behavior for complex questions.
4. Generate grounded answers using Amazon Nova Lite.
5. Add Bedrock Guardrails for application protection.
6. Integrate Automated Reasoning as an additional validation layer.
7. Return source citations and supporting evidence.
8. Expose the backend through an HTTP API.
9. Provide a Streamlit interface for interactive testing.
10. Capture operational information for debugging and evaluation.

---

# Key Features

## Document-Grounded Question Answering

The system answers questions using information retrieved from the configured
knowledge base rather than relying exclusively on the model's general
knowledge.

Example questions include:

- What does FANUC Alarm 950 indicate?
- What information does PMC diagnostic code PC050 provide?
- What are the main methods used to safeguard machinery?
- What training should employees receive before operating machinery?
- Can maintenance begin when a machine remains connected to its energy source?

---

## CNC Maintenance & Troubleshooting

The knowledge base can contain CNC and industrial maintenance documentation,
including:

- FANUC manuals
- Alarm information
- Diagnostic information
- Maintenance procedures
- Troubleshooting guidance
- Machine operating information

The assistant retrieves relevant sections and presents the answer together
with the available source information.

---

## Industrial Machine Safety

The system also supports machine-safety questions involving topics such as:

- Machine guarding
- Safeguarding devices
- Hazardous energy
- Lockout/tagout
- Machine hazards
- Employee training
- Safe work practices
- Moving machinery
- Loose clothing and jewelry
- Machine maintenance and servicing

---

## Agentic Retrieval

The backend uses Amazon Bedrock Agentic Retrieval to allow the retrieval
process to determine how to search the knowledge base for a question.

This is useful when a question requires more than a simple keyword lookup.

The retrieval pipeline can:

1. Interpret the user question.
2. Search the knowledge base.
3. Evaluate retrieved information.
4. Continue retrieval when additional information is required.
5. Generate a grounded response.
6. Return citations associated with the retrieved information.

---

## Amazon Nova Lite

Amazon Nova Lite is used as the foundation model for response generation
within the Bedrock retrieval workflow.

The application uses:

```text
Amazon Nova Lite
amazon.nova-lite-v1:0
````

The model is used to generate responses based on the retrieved technical
context.

---

# Safety & Validation Layer

The system contains two complementary Bedrock safety components:

```text
                    User Question
                          │
                          ▼
                 Agentic RAG Pipeline
                          │
                          ▼
                    Generated Answer
                          │
              ┌───────────┴───────────┐
              │                       │
              ▼                       ▼
       Bedrock Guardrails      Automated Reasoning
              │                       │
              └───────────┬───────────┘
                          ▼
                  Application Response
```

---

## Bedrock Guardrails

Amazon Bedrock Guardrails are integrated into the application to provide
an additional safety and policy-control layer.

The guardrail is used with the retrieval/generation workflow and can help
protect the application from inappropriate or unsafe inputs and outputs.

The project also uses guardrail functionality for Automated Reasoning
integration.

---

## Automated Reasoning

Amazon Bedrock Automated Reasoning is used as an additional validation
layer for generated answers.

The application sends the question and generated answer to the configured
guardrail for Automated Reasoning assessment.

The application records information such as:

* Automated Reasoning status
* Policy units used
* Policy assessments
* Findings
* Confidence information
* Latency
* Action information

Automated Reasoning findings can include states such as:

```text
VALID
INVALID
SATISFIABLE
IMPOSSIBLE
TRANSLATION_AMBIGUOUS
NO_TRANSLATIONS
TOO_COMPLEX
```

Automated Reasoning is treated as a validation signal rather than as a
replacement for the underlying technical documentation.

The application does not expose hidden model reasoning or chain-of-thought.

---

# Architecture

## Complete System Architecture

```text
                              ┌─────────────────────────────┐
                              │       USER / ENGINEER       │
                              │                             │
                              │  Maintenance / Safety       │
                              │  Question                   │
                              └──────────────┬──────────────┘
                                             │
                                             │
                                             ▼
                              ┌─────────────────────────────┐
                              │      STREAMLIT FRONTEND     │
                              │                             │
                              │  Python Application         │
                              │                             │
                              │  • Question Input           │
                              │  • Grounded Answer          │
                              │  • Sources                   │
                              │  • Supporting Evidence       │
                              │  • Response Metrics          │
                              │  • Pipeline Diagnostics      │
                              └──────────────┬──────────────┘
                                             │
                                             │ HTTPS
                                             │ POST /ask
                                             ▼
                              ┌─────────────────────────────┐
                              │      AMAZON API GATEWAY     │
                              │                             │
                              │         POST /ask           │
                              │                             │
                              │     HTTP API Endpoint        │
                              └──────────────┬──────────────┘
                                             │
                                             │
                                             ▼
                              ┌─────────────────────────────┐
                              │          AWS LAMBDA         │
                              │                             │
                              │  industrial-maintenance-    │
                              │  rag-api                    │
                              │                             │
                              │  • Request handling          │
                              │  • Agentic Retrieval         │
                              │  • Guardrail integration     │
                              │  • Automated Reasoning       │
                              │  • Citation processing       │
                              │  • Evaluation logic          │
                              │  • Error handling             │
                              └──────────────┬──────────────┘
                                             │
                                             │
                         ┌───────────────────┴───────────────────┐
                         │                                       │
                         ▼                                       ▼
              ┌───────────────────────┐             ┌───────────────────────┐
              │   AMAZON BEDROCK      │             │   AMAZON BEDROCK      │
              │                       │             │                       │
              │   AGENTIC RETRIEVAL   │             │      GUARDRAILS       │
              │                       │             │                       │
              │  • Query reasoning    │             │  • Input protection  │
              │  • Retrieval          │             │  • Output protection │
              │  • Iterative search    │             │  • Policy controls   │
              │  • Grounded generation │             │  • AR integration    │
              └───────────┬───────────┘             └───────────┬───────────┘
                          │                                     │
                          │                                     │
                          ▼                                     ▼
              ┌───────────────────────┐             ┌───────────────────────┐
              │   BEDROCK KNOWLEDGE   │             │     AUTOMATED         │
              │        BASE           │             │      REASONING        │
              │                       │             │                       │
              │  Industrial Safety &  │             │  Policy-based         │
              │  Maintenance Content  │             │  validation            │
              │                       │             │                       │
              │  • Retrieval          │             │  • VALID              │
              │  • INVALID            │             │  • INVALID             │
              │  • Ambiguity          │             │  • SATISFIABLE         │
              │  • Translation checks │             │  • Translation issues  │
              └───────────┬───────────┘             └───────────────────────┘
                          │
                          │
                          ▼
              ┌───────────────────────────────┐
              │       KNOWLEDGE BASE          │
              │                               │
              │  Retrieval Components          │
              │                               │
              │  • Document parsing             │
              │  • Embeddings                   │
              │  • Vector retrieval             │
              │  • Hybrid retrieval             │
              │  • Retrieved chunks             │
              │  • Source metadata              │
              └───────────────┬───────────────┘
                              │
                              │
                              ▼
              ┌───────────────────────────────┐
              │          AMAZON S3             │
              │                               │
              │       Source Documents         │
              │                               │
              │  • FANUC / CNC Manuals         │
              │  • OSHA Safety Documents       │
              │  • Maintenance Procedures      │
              │  • Technical Documentation     │
              └───────────────────────────────┘


                              ┌─────────────────────────────┐
                              │       AMAZON CLOUDWATCH     │
                              │                             │
                              │  • Lambda Logs              │
                              │  • API Activity              │
                              │  • Runtime Diagnostics       │
                              │  • Trace Information         │
                              │  • Error Monitoring          │
                              └─────────────────────────────┘
```

Detailed architecture documentation:

```text
docs/architecture.md
```

---

# Request Flow

A typical request follows this flow:

```text
1. User enters question
          │
          ▼
2. Streamlit sends POST /ask
          │
          ▼
3. API Gateway receives request
          │
          ▼
4. Lambda processes request
          │
          ▼
5. Bedrock Agentic Retrieval searches Knowledge Base
          │
          ▼
6. Relevant document chunks are retrieved
          │
          ▼
7. Amazon Nova Lite generates grounded response
          │
          ▼
8. Guardrail policies are applied
          │
          ▼
9. Automated Reasoning evaluates question/answer
          │
          ▼
10. Lambda builds API response
          │
          ▼
11. Streamlit displays:
          │
          ├── Answer
          ├── Retrieved sources
          ├── Supporting evidence
          ├── Response time
          ├── Backend latency
          └── Pipeline diagnostics
```

---

# Example Application

The Streamlit interface provides a simple interface for interacting with
the RAG backend.

Example:

```text
Question:

A machine is stopped, but it is still connected to its energy source.
Can an employee begin maintenance?
```

The application retrieves relevant safety documentation and generates a
grounded response.

The interface displays:

```text
✓ Grounded Answer
Document-based
```

along with:

```text
Response time
Backend latency
Retrieved chunks
Documents used
```

and the source documents used to support the response.

---

# Example Questions

## Machine Safety

```text
What are the main methods used to safeguard machinery?
```

```text
What should an employee do if a machine guard is missing or damaged?
```

```text
Why should employees avoid loose clothing and jewelry around moving
machinery?
```

---

## Lockout / Tagout

```text
What is lockout/tagout and why is it required during machine servicing?
```

```text
A machine is stopped, but it is still connected to its energy source.
Can an employee begin maintenance?
```

```text
What steps must an employee complete before beginning machine servicing
when hazardous energy is present?
```

---

## Employee Training

```text
What training should employees receive before operating or maintaining
machinery?
```

---

## CNC Troubleshooting

```text
What does FANUC Alarm 950 indicate?
```

```text
What information does PMC diagnostic code PC050 provide?
```

---

# API

The backend exposes an HTTP API through Amazon API Gateway.

## Endpoint

```text
POST /ask
```

## Request

```json
{
  "question": "What is lockout tagout?"
}
```

## Response

The API returns information including:

```json
{
  "question": "What is lockout tagout?",
  "answer": "...",
  "citations": [],
  "automated_reasoning": {},
  "observability": {}
}
```

The response contains the generated answer together with source and
observability information.

---

# LLMOps, Observability & Monitoring

The project includes an LLMOps-oriented observability layer built primarily
with Amazon CloudWatch.

Observability is implemented at both the application level and the
foundation-model level.

## Application-Level Observability

The custom CloudWatch dashboard provides visibility into the RAG application,
including:

- Lambda invocations
- Lambda duration
- Lambda errors
- API Gateway activity
- Retrieved chunk counts
- Retrieval-related metrics
- Agentic Retrieval latency
- Application request information
- Request-level diagnostic information

The Streamlit interface also exposes selected operational information for
each request:

- Response time
- Backend latency
- Retrieved chunks
- Documents used
- Trace events
- Trace warnings
- Trace failures
- Request ID

## Model-Level Observability

Amazon Bedrock model invocation monitoring provides additional visibility
into model usage and performance.

The monitoring environment includes metrics related to:

- Input token usage
- Output token usage
- Total token usage
- Estimated token usage
- Time to First Token (TTFT)
- End-to-end invocation latency
- Invocation counts
- Request/input distribution
- Invocation errors
- Prompt-cache usage where applicable

This provides visibility from the user request through the RAG pipeline to
the underlying foundation-model invocation.

## LLMOps Flow

```text
User Request
     │
     ▼
API Gateway
     │
     ▼
Lambda
     │
     ├── Request metrics
     ├── Latency
     ├── Retrieval metrics
     └── Error information
     │
     ▼
Bedrock Agentic Retrieval
     │
     ├── Retrieved chunks
     ├── Retrieval trace
     └── Retrieval latency
     │
     ▼
Knowledge Base
     │
     ▼
Amazon Nova Lite
     │
     ├── Token usage
     ├── TTFT
     ├── Invocation latency
     └── Invocation errors
     │
     ▼
Guardrails
     │
     ▼
Automated Reasoning
     │
     ├── Policy status
     ├── Findings
     └── Validation signals
     │
     ▼
Streamlit
     │
     ├── Answer
     ├── Sources
     ├── Metrics
     └── Diagnostics
     │
     ▼
CloudWatch


---

# Evaluation

The backend includes an evaluation workflow for testing the system against
a collection of industrial maintenance and safety questions.

The evaluation process can be used to assess:

* Retrieval behavior
* Generated responses
* Grounding
* Source citations
* Automated Reasoning results
* Policy findings
* System behavior across different scenarios

Automated Reasoning can produce different assessment states depending on
how clearly a natural-language scenario maps to the policy definitions.

For example:

```text
VALID
```

indicates that the policy assessment supports the claim.

Other states such as:

```text
SATISFIABLE
TRANSLATION_AMBIGUOUS
NO_TRANSLATIONS
```

provide additional signals about how the natural-language question and
answer map to the Automated Reasoning policy.

The application treats these results as validation signals and does not
assume that every response must produce a `VALID` result.

---

# Knowledge Base

The knowledge base contains approved technical and safety documentation.

Example document categories include:

```text
FANUC / CNC Manuals
OSHA Machine Safety
Maintenance Procedures
```

The retrieval pipeline uses the knowledge base to locate relevant passages
before answer generation.

The application returns source metadata and supporting evidence where
available.

---

# AWS Services

| AWS Service                      | Purpose                                         |
| -------------------------------- | ----------------------------------------------- |
| Amazon S3                        | Stores source technical documents               |
| Amazon Bedrock Knowledge Bases   | Stores and retrieves indexed document knowledge |
| Amazon Bedrock Agentic Retrieval | Performs agentic knowledge retrieval            |
| Amazon Nova Lite                 | Generates grounded responses                    |
| Amazon Bedrock Guardrails        | Provides safety and policy controls             |
| Automated Reasoning              | Provides policy-based validation signals        |
| AWS Lambda                       | Runs the serverless RAG backend                 |
| Amazon API Gateway               | Exposes the backend HTTP API                    |
| Amazon CloudWatch                | Provides logging and operational observability  |
| IAM                              | Controls access between AWS services            |

---

# Security

The application follows a serverless AWS architecture and uses IAM-based
permissions between AWS services.

The Lambda execution role is granted permissions required for:

* Bedrock retrieval
* Knowledge Base access
* Model invocation
* Guardrail access
* Guardrail application
* Automated Reasoning policy invocation

The application does not require long-lived AWS credentials to be
embedded in the frontend.

---

# Project Structure

A typical repository structure is:

```text
industrial-maintenance-rag/
│
├── app.py
│
├── lambda/
│   └── lambda_function.py
│
├── docs/
│   └── architecture.md
│
├── screenshots/
│   ├── safety-question.png
│   ├── training-question.png
│   └── machine-safeguarding.png
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

Do not commit secrets, AWS credentials, or private configuration files to
the repository.

---

# Configuration

The Streamlit application reads the API endpoint from Streamlit secrets.

Example:

```toml
API_URL = "https://YOUR_API_GATEWAY_ID.execute-api.us-east-1.amazonaws.com/ask"
```

The exact endpoint depends on the deployed API Gateway configuration.

The Lambda backend uses environment variables for AWS resource
configuration.

Example:

```text
KNOWLEDGE_BASE_ID
GUARDRAIL_ID
```

AWS credentials should be supplied through the appropriate AWS identity
mechanism rather than hard-coded in application source code.

---

# Running the Streamlit Application

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Configure Streamlit secrets:

```text
.streamlit/
└── secrets.toml
```

Example:

```toml
API_URL = "https://YOUR_API_GATEWAY_ENDPOINT/ask"
```

Start the application:

```bash
streamlit run app.py
```

The application will open in the browser.

---

# Example End-to-End Test

The deployed API can be tested directly with `curl`:

```bash
curl -i -X POST "https://YOUR_API_GATEWAY_ENDPOINT/ask" \
  -H "Content-Type: application/json" \
  -d '{"question":"What is lockout tagout?"}'
```

A successful response should return:

```text
HTTP/2 200
```

followed by the JSON response from the Lambda backend.

---

# Design Decisions

## Why RAG?

Industrial maintenance and safety information should be grounded in the
available technical documentation.

RAG allows the application to retrieve relevant source information before
generating a response.

---

## Why Amazon Bedrock?

Amazon Bedrock provides managed access to foundation models and
knowledge/retrieval capabilities while allowing the application to remain
within an AWS architecture.

---

## Why Agentic Retrieval?

Simple vector search can be insufficient for complex technical questions.

Agentic Retrieval allows the retrieval process to determine how to search
for information and retrieve relevant evidence for the question.

---

## Why Guardrails?

Industrial safety applications require additional controls around model
interaction.

Bedrock Guardrails provide a managed AWS layer for applying configured
safety and policy controls.

---

## Why Automated Reasoning?

Traditional RAG evaluates whether relevant documents were retrieved and
whether the answer is grounded in those documents.

Automated Reasoning adds another layer by evaluating generated content
against explicit logical policy definitions.

This makes it possible to identify situations where:

* A claim is supported by the policy
* A claim conflicts with the policy
* A scenario is logically consistent but not proven
* Natural-language translation is ambiguous
* Parts of the input cannot be translated into the policy

---

# Limitations

This system is a portfolio and engineering demonstration rather than a
certified industrial safety system.

Important limitations include:

* The quality of answers depends on the quality and coverage of the
  knowledge base.
* Retrieved documents may not contain enough information for every question.
* Natural-language questions can sometimes be ambiguous.
* Automated Reasoning results depend on the quality of the policy
  definitions and their mapping to natural language.
* Retrieval and model inference introduce latency.
* The system does not replace site-specific safety procedures.
* The system does not replace qualified safety professionals.
* The system does not replace applicable laws, regulations, standards,
  manufacturer procedures, or employer energy-control programs.

Safety-critical decisions should always be verified against the applicable
authoritative documentation and procedures.

---

# Future Improvements

Potential future improvements include:

* Additional CNC manufacturer documentation
* Larger maintenance knowledge base
* More comprehensive safety policies
* Improved Automated Reasoning policy definitions
* Additional evaluation datasets
* Automated regression testing
* Authentication and user authorization
* API rate limiting
* Persistent conversation history
* Feedback collection
* Retrieval quality evaluation
* Response quality scoring
* Production deployment of the Streamlit frontend
* Infrastructure-as-Code deployment using AWS CDK or Terraform
* CI/CD pipeline for automated deployment

---

# Portfolio Highlights

This project demonstrates practical experience with:

```text
AWS Cloud Architecture
        │
        ├── Amazon S3
        ├── Amazon API Gateway
        ├── AWS Lambda
        ├── IAM
        └── Amazon CloudWatch

Generative AI
        │
        ├── Amazon Bedrock
        ├── Amazon Nova Lite
        ├── Knowledge Bases
        └── Agentic Retrieval

AI Safety & Validation
        │
        ├── Bedrock Guardrails
        └── Automated Reasoning

Application Development
        │
        ├── Python
        ├── Streamlit
        └── REST API

RAG Engineering
        │
        ├── Document ingestion
        ├── Retrieval
        ├── Grounded generation
        ├── Source citations
        └── Evaluation
```

---

# Screenshots

## Streamlit Application

### Industrial Safety Question

![Industrial safety question](screenshots/safety-question.png)

### Employee Training

![Employee training question](screenshots/training-question.png)

### Machine Safeguarding

![Machine safeguarding question](screenshots/machine-safeguarding.png)

---

# Architecture Documentation

For a detailed explanation of the AWS components, request flow, retrieval
pipeline, Guardrails, Automated Reasoning, and deployment architecture,
see:

```text
docs/architecture.md
```

---

# Disclaimer

This project is an AI-assisted technical information retrieval and
question-answering demonstration.

It is not a substitute for:

* Manufacturer documentation
* OSHA or other applicable regulatory requirements
* Site-specific safety procedures
* Employer policies
* Qualified maintenance personnel
* Qualified safety professionals
* Formal engineering or safety assessments

Always verify safety-critical information against the applicable
authoritative source before performing maintenance or operating machinery.

---

# Technology Stack

```text
Python
Streamlit
Amazon S3
Amazon Bedrock
Amazon Bedrock Knowledge Bases
Amazon Bedrock Agentic Retrieval
Amazon Nova Lite
Amazon Bedrock Guardrails
Amazon Bedrock Automated Reasoning
AWS Lambda
Amazon API Gateway
Amazon CloudWatch
AWS IAM
```

---

# Project Status

**Status: Portfolio / Demonstration Project**

The core end-to-end application is implemented and tested through the
Streamlit interface.

The current implementation demonstrates:

* Document-grounded RAG
* Agentic retrieval
* CNC and industrial maintenance Q&A
* Machine-safety Q&A
* Source citations
* Guardrail integration
* Automated Reasoning integration
* Serverless AWS backend
* REST API access
* Streamlit frontend
* Operational diagnostics
* Evaluation capabilities

````


