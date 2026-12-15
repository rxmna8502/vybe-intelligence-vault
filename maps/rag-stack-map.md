# RAG Stack Map

## Overview
Retrieval-Augmented Generation for grounding LLM outputs in verified databases.

## Core Concepts
Semantic search, vector embeddings, chunking strategies, reranking, hybrid search.

## Key Tools and Frameworks
Qdrant, Pinecone, Milvus, pgvector, llamaindex, LangChain.

## Recommended Resources from the Vault
*   [Builder, Defender, Breaker: Measurable Independence and Bounded Autonomy When Generative Models Build, Defend and Test Software](https://arxiv.org/abs/2607.03215)
*   [When Feedback Misleads the Teacher:Behavioral Credit Assignment for Recursive Self-Distillation](https://arxiv.org/abs/2610.08514)
*   [Retrieval Augmented Generation with Huggingface Transformers and Ray](https://huggingface.co/blog/ray-rag)
*   [Train a Sentence Embedding Model with 1B Training Pairs](https://huggingface.co/blog/1b-sentence-embeddings)
*   [Making automatic speech recognition work on large files with Wav2Vec2 in 🤗 Transformers](https://huggingface.co/blog/asr-chunking)

## Project Ideas
*   PDF QA script that processes papers and saves vector embeddings to pgvector.

## Recommended Learning Path
Implement semantic lookup on plain text, then integrate chunking, and final LLM synthesis.

## Related Folders
*   [workspace-archive/rag-systems/](../workspace-archive/rag-systems/README.md)
