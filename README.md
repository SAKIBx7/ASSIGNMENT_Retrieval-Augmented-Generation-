# RAG Policy Question Answering Assistant

## Overview
This project implements a **Retrieval-Augmented Generation (RAG)** system that answers
user questions based strictly on provided company policy documents.

The system retrieves relevant document chunks and generates grounded responses,
avoiding hallucinations when information is missing.

This project focuses on:
- Prompt engineering
- Retrieval quality
- Hallucination control
- Evaluation and reasoning

## Architecture Overview

1. Load policy documents (TXT / PDF)
2. Split documents into chunks
3. Generate embeddings
4. Store embeddings in a vector database (Chroma)
5. Retrieve top-k relevant chunks
6. Generate answers strictly from retrieved context

"# ASSIGNMENT_Retrieval-Augmented-Generation-" 
"# ASSIGNMENT_Retrieval-Augmented-Generation-" 
