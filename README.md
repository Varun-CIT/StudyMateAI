# StudyMate AI

## Industry-Oriented Document Question Answering System Using Generative AI

**Author:** Varun B
**Degree:** B.E. Computer Science and Engineering

---

## Overview

StudyMate AI is a Retrieval-Augmented Generation (RAG) based document question answering system that enables users to upload PDF documents and ask questions in natural language.

The system extracts text from uploaded documents, generates semantic embeddings, retrieves the most relevant document sections using vector similarity search, and produces context-aware answers grounded in the source document.

This project demonstrates the practical application of Generative AI, Prompt Engineering, Semantic Search, and Retrieval-Augmented Generation techniques used in modern enterprise AI systems.

---

## Problem Statement

Organizations store large volumes of documents such as policies, manuals, reports, and academic materials. Employees and students spend significant time manually searching through these documents to find relevant information.

Industry-grade Generative AI systems solve this problem by combining document retrieval techniques with Large Language Models to provide accurate and context-aware answers.

---

## Objective

To build a Generative AI-powered document question answering system that:

* Accepts PDF documents as input
* Extracts and processes document content
* Generates semantic embeddings
* Retrieves relevant document chunks
* Uses prompt engineering for answer generation
* Produces grounded responses from document context
* Handles unsupported queries gracefully

---

## Features

### Document Ingestion and Text Extraction

* PDF upload support
* Multi-page document processing
* Automated text extraction

### Chunking and Embedding Generation

* Intelligent document chunking
* Semantic embedding generation
* Vector representation of document content

### Retrieval-Augmented Generation (RAG)

* FAISS-based semantic retrieval
* Context-aware answer generation
* Prompt engineering for grounded responses

### Answer Grounding

* Answers generated from uploaded documents
* Retrieval of relevant source chunks
* Reduced hallucination risk

### Missing Information Handling

When information is unavailable in the uploaded document, the system returns:

Information not found in textbook.

instead of generating unsupported answers.

---

## System Architecture

PDF Upload

↓

Text Extraction

↓

Chunking

↓

Embedding Generation

↓

FAISS Vector Index

↓

User Query

↓

Query Embedding

↓

Similarity Search

↓

Relevant Context Retrieval

↓

Prompt Construction

↓

LLM Response Generation

↓

Grounded Answer + Sources

---

## Technology Stack

| Component            | Technology                           |
| -------------------- | ------------------------------------ |
| Programming Language | Python                               |
| Frontend             | Streamlit                            |
| Embedding Model      | Sentence Transformers                |
| Vector Database      | FAISS                                |
| Document Processing  | PyPDF                                |
| AI Framework         | OpenAI API / LLM API                 |
| AI Technique         | Retrieval-Augmented Generation (RAG) |
| Prompting            | Context-Aware Prompt Engineering     |

---

## Project Workflow

### Step 1: Document Upload

The user uploads a PDF document through the Streamlit interface.

### Step 2: Text Extraction

Text is extracted from all pages of the uploaded PDF.

### Step 3: Chunking

The extracted text is divided into smaller chunks to improve retrieval efficiency.

### Step 4: Embedding Generation

Sentence Transformers generate semantic embeddings for every chunk.

### Step 5: Index Construction

Embeddings are stored in a FAISS vector index.

### Step 6: User Query Processing

The user's question is converted into an embedding.

### Step 7: Semantic Retrieval

Relevant chunks are retrieved using similarity search.

### Step 8: Context-Aware Prompt Construction

Retrieved chunks are combined with the user query to build the prompt.

### Step 9: Answer Generation

The LLM generates an answer based on the retrieved document context.

### Step 10: Source Display

The application displays source sections used for answer generation.

---

## Evaluation

### Functional Test Results

| Test Case | Query                                              | Expected Outcome                   | Actual Outcome                        | Status |
| --------- | -------------------------------------------------- | ---------------------------------- | ------------------------------------- | ------ |
| 1         | What are the course objectives?                    | Retrieve objectives from document  | Retrieved course objectives correctly | Passed |
| 2         | What is Bubble Sort?                               | Retrieve definition from textbook  | Returned correct definition           | Passed |
| 3         | Explain Linear Search                              | Retrieve explanation from document | Retrieved explanation successfully    | Passed |
| 4         | Difference between Linear Search and Binary Search | Retrieve comparison                | Retrieved comparison correctly        | Passed |
| 5         | Give C++ code for Heap Sort                        | Retrieve code from document        | Returned Heap Sort implementation     | Passed |
| 6         | Explain Hashing                                    | Retrieve hashing concept           | Returned textbook explanation         | Passed |
| 7         | Explain collision handling techniques              | Retrieve hashing methods           | Returned chaining and probing methods | Passed |
| 8         | Explain Heap Sort fully                            | Retrieve detailed explanation      | Generated grounded answer             | Passed |
| 9         | Who is the founder of Zoho?                        | Reject unsupported query           | Returned fallback response            | Passed |
| 10        | Explain Quantum Computing                          | Reject unsupported query           | Returned fallback response            | Passed |

### Evaluation Summary

| Metric                                 | Result                    |
| -------------------------------------- | ------------------------- |
| Documents Tested                       | Multiple PDF Documents    |
| Test Queries Executed                  | 10                        |
| Successful Retrievals                  | 8                         |
| Unsupported Queries Correctly Rejected | 2                         |
| Answer Grounding                       | Enabled                   |
| Source Attribution                     | Enabled                   |
| Hallucination Prevention               | Enabled                   |
| Overall Functional Accuracy            | Successfully Demonstrated |

---

## Screenshots

### Home Screen

[View Full Image](screenshots/home.png)

![Home Screen](screenshots/home.png)

The main interface of StudyMate AI where users upload documents and interact with the AI assistant.

### Document Upload and Processing

[View Full Image](screenshots/upload.png)

![Upload Screen](screenshots/upload.png)

PDF upload and document processing workflow.

### Question Answering Example

[View Full Image](screenshots/bubblesort.png)

![Bubble Sort Query](screenshots/bubblesort.png)

Example showing retrieval-augmented answering from uploaded academic documents.

### Code Generation Example

[View Full Image](screenshots/coding.png)

![Coding Example](screenshots/coding.png)

Demonstration of document-grounded programming assistance.

### Handling Unsupported Queries

[View Full Image](screenshots/fallback.png)

![Fallback Response](screenshots/fallback.png)

The system gracefully handles unsupported questions by returning a fallback response.

---

## Requirements Addressed

### Core Requirements

* Document ingestion and text extraction
* Chunking and embedding generation
* Context-aware prompt design
* Query understanding and response generation
* Answer grounding from document context

### Additional Tasks

* Handling irrelevant or missing information
* Evaluation of answer accuracy
* System workflow documentation

---

## Learning Outcomes

This project provided practical experience in:

* Generative AI application development
* Retrieval-Augmented Generation
* Semantic search systems
* Vector databases
* Prompt engineering
* Enterprise AI workflows

---

## Expected Outcomes Achieved

* Hands-on experience with document-based AI systems
* Understanding of Retrieval-Augmented Generation
* Development of an industry-ready AI portfolio project
* Exposure to enterprise-grade AI workflows

---

## Job Relevance

This project aligns with skills required for:

* Generative AI Engineer
* Prompt Engineer
* AI Application Developer
* NLP Engineer
* Machine Learning Engineer
* AI Solutions Developer

---

## Future Enhancements

* Multi-document querying
* Conversation memory
* Hybrid search
* Citation highlighting
* Cloud deployment
* User authentication
* Document summarization
* Additional file format support

---

## Installation

git clone https://github.com/Varun-CIT/StudyMateAI.git

cd StudyMateAI

pip install -r requirements.txt

streamlit run app.py

---

## License

This project is developed for educational, research, and portfolio purposes.
