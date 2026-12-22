---
last_checked: 2026-12-22
volatility: MONITOR (retrieval APIs and permission features change; the dated benchmark methods are STABLE)
sources:
  - https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-chunking-phase
  - https://www.anthropic.com/research/contextual-retrieval
  - https://www.elastic.co/docs/solutions/search/hybrid-search
  - https://docs.weaviate.io/weaviate/search/hybrid
  - https://docs.voyageai.com/docs/embeddings
  - https://huggingface.co/intfloat/multilingual-e5-large-instruct
  - https://docs.cohere.com/docs/rerank-overview
  - https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview
  - https://qdrant.tech/documentation/tutorials-operations/embedding-model-migration/
  - https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview
  - https://learn.microsoft.com/en-us/azure/search/search-how-to-index-azure-blob-changed-deleted
  - https://arxiv.org/abs/2104.08663
  - https://arxiv.org/abs/2107.05720
  - https://arxiv.org/abs/2210.07316
  - https://arxiv.org/abs/2502.13595
  - https://arxiv.org/abs/2210.09984
  - https://arxiv.org/abs/2407.12883
  - https://arxiv.org/abs/2407.01449
  - https://arxiv.org/abs/2601.08620
  - https://huggingface.co/blog/antoineedy/vidore-v3-pipeline-framework-and-leaderboard
  - https://github.com/beir-cellar/beir/wiki/Metrics-available
  - https://aclanthology.org/2023.emnlp-main.398.pdf
  - https://arxiv.org/abs/2411.06037
  - https://arxiv.org/abs/2404.16130
---

# Retrieval, evidence and source support

The path from source files to retrieved evidence and a supported answer: parsing and chunking,
search, reranking, embeddings, evaluation, and the permission and deletion behaviour of an index.
Long context is in [long-context-and-compaction.md](long-context-and-compaction.md); general
agent evaluation is in [agent-evals.md](agent-evals.md).

All sources were read on 2026-12-22 [as-of 2026-12-22]. **M** means measured research; **L** means
lab or vendor documentation. **Inference** marks this reference's reading of the cited evidence.
For papers, only the abstract was read unless a section is named. No retrieval system or benchmark
was run here; transfer to a new corpus is UNVERIFIED.

## 1. Separate the stages and their checks

Parsing, retrieval, reranking and generation can each fail, and each check answers a different
question. Good ranking cannot recover text that parsing lost, and a relevant passage need not
support the answer that a model wrote (inference).

```mermaid
flowchart TD
  S["Source files, versions, permissions"] --> P["Parse text, layout, tables or page images"]
  P --> C["Check extraction against source pages"]
  C --> I["Chunk, keep source locations, index"]
  Q["Question and trusted caller identity"] --> F["Apply access and corpus filters"]
  F --> R["Retrieve candidates"]
  I --> R
  R --> K["Check evidence recall and ranking"]
  K --> O["Optional rerank and selection"]
  O --> G["Answer or abstain"]
  G --> V["Check answer, citation support and coverage"]
```

## 2. Parsing and chunking come before model choice

[Azure's chunking guide](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
separates text parsing, layout analysis with OCR, language-model augmentation and prebuilt
extraction; layout analysis aims to keep headings, tables and figures (L). A retriever comparison
therefore holds the parser fixed, and a parser change is tested on extraction itself (inference).
Sampling source pages exposes lost table headers, wrong reading order and OCR errors that a
ranking score hides (inference).

[Anthropic's Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)
(2024-09-19) prepends generated, chunk-specific context to each chunk before both embedding and
BM25 indexing. Over code, fiction and paper corpora, with its best embedding configuration and 20
chunks retrieved, the failure rate fell from 5.7% to 3.7% with contextual embeddings and to 2.9%
with contextual BM25 added (M, vendor experiment). It is a candidate for chunks that lose their
subject or date. It fixes no chunk size or result count for another corpus. The generated context
is a derived claim, so keeping it apart from the original text permits a support check
(inference).

## 3. Retrieval, fusion and reranking do different work

[SPLADE](https://arxiv.org/abs/2107.05720) (SIGIR 2021) learns sparse term weights with
expansion, so it keeps inverted-index search and exact matching (M). A learned sparse model is a
separate candidate from both BM25 and dense embeddings (inference). Anthropic's post above gives
the usual reason to add BM25 to embeddings: exact identifiers such as error codes (L).

[BEIR](https://arxiv.org/abs/2104.08663) (2021, v4) compares lexical, sparse, dense,
late-interaction and reranking systems over 18 datasets. BM25 was a robust baseline; reranking and
late interaction did best on average, at high computational cost (M). It does not rank current models
on a new corpus.

[Elastic](https://www.elastic.co/docs/solutions/search/hybrid-search) recommends reciprocal rank
fusion of full-text and vector rankings; [Weaviate](https://docs.weaviate.io/weaviate/search/hybrid)
fuses BM25F and vector results with configurable method and weights (L). The word *hybrid* thus
fixes neither the fusion nor the weighting, and a comparison has to state them (inference).

[Cohere's Rerank API](https://docs.cohere.com/docs/rerank-overview) orders a supplied list of
documents by relevance (L). It cannot add evidence that the list lacks, so reranking is measured
on a fixed candidate pool and then end to end (inference).

## 4. An embedding choice is a configuration

[Voyage's documentation](https://docs.voyageai.com/docs/embeddings) exposes query and document
input types, several output dimensions and data types, and truncation that is on by default. It
says vectors from its 4 series are compatible with each other (L). Equal dimensions do not make
other models compatible. Record model, input type or instruction, dimension, precision and
truncation with each index (inference).

The [multilingual-e5-large-instruct card](https://huggingface.co/intfloat/multilingual-e5-large-instruct)
wants a one-sentence task instruction on each query and none on documents, lists truncation at 512
tokens as a limitation, and warns that low-resource languages may perform worse (L).

| Need | Candidates to compare | What settles it (inference) |
| --- | --- | --- |
| Exact names, codes and paraphrases | BM25, learned sparse, dense, a fusion | Exact-match and paraphrase cases from the task |
| Text across languages | An open instruction model, a hosted model | The actual query and document language pairs |
| Ordering of a known candidate pool | No reranker, a reranker | Fixed-pool ranking and end-to-end support |
| Tables, diagrams and page layout | OCR text retrieval, visual late interaction, both | A visual benchmark plus source-page checks |
| Themes across a large collection | Passage retrieval, graph summaries | Global questions apart from fact lookup and counting |

## 5. Query planning needs a bounded comparison

Azure's [agentic retrieval](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview)
can have a language model split a request into subqueries, using chat history, run them in
parallel and rerank each. Ordinary `minimal` effort skips model planning and searches every candidate
source; Microsoft Retriever 1, in the `2026-11-01-preview` API, behaves differently. The generally
available contract is `2026-10-01`, with a smaller feature set than the preview (L).
[BRIGHT](https://arxiv.org/abs/2407.12883) (v4) tests retrieval that needs reasoning, and explicit
reasoning about the query raised retrieval scores there (M). Neither shows that rewriting every
query helps. Compare the original query with a rewrite and, for multi-fact tasks, a
decomposition; keep identifiers, dates, negation and access filters, and count searches, time and
tokens (inference).

## 6. Evaluate retrieval and generation separately

BEIR's [metric list](https://github.com/beir-cellar/beir/wiki/Metrics-available) includes nDCG,
recall and precision at k, and *Hole*, the share of top results that annotators never judged (L).
An unjudged result is not a confirmed miss. Document, page and passage recall answer different
questions, and finding one source of several is not complete coverage (inference).

[ALCE](https://aclanthology.org/2023.emnlp-main.398.pdf) (EMNLP 2023) scores answer correctness
apart from citation quality: an entailment model checks that cited passages support each statement
and flags irrelevant citations (section 3.3). Cohen's kappa against people was 0.698 for citation recall and
0.525 for citation precision (section 6). The precision score can mark a citation as irrelevant although it
supports part of the statement (section 3.3, Limitations and appendix E) (M). A working link or a relevant
title does not show support (inference).

[Sufficient Context](https://arxiv.org/abs/2411.06037) separates missing evidence from failure to
use it. The larger models tested often answered wrongly instead of abstaining when context was
insufficient; smaller ones also abstained or erred when it was sufficient (M). Test answerable and
unanswerable cases apart (inference).

A compact record holds: extraction (evidence survives with its location), retrieval (recall, rank,
unjudged results, all required facts), generation (correctness, support per claim), abstention
(missing, conflicting and inaccessible evidence) and operation (index lag, denials, deletion,
latency, cost) (inference).

## 7. Benchmark scope (STABLE)

| Benchmark | What it measures | Limit |
| --- | --- | --- |
| [MTEB](https://arxiv.org/abs/2210.07316) | 8 embedding tasks, 58 datasets, 112 languages; no method led on all (M) | An aggregate can hide the task that matters |
| [MMTEB](https://arxiv.org/abs/2502.13595) | Over 500 tasks in over 250 languages, with long-document and code retrieval (M) | The task and language subset matter |
| [BEIR](https://arxiv.org/abs/2104.08663) | Zero-shot text retrieval across domains (M) | No parser, permissions or generated answer |
| [MIRACL](https://arxiv.org/abs/2210.09984) | Native-speaker judgments, 18 languages, query and corpus in the same language (M) | Not a cross-language test |
| [BRIGHT](https://arxiv.org/abs/2407.12883) | Reasoning-intensive retrieval (M) | Not comparable with scores on other task mixes |
| [ViDoRe v3](https://arxiv.org/abs/2601.08620) | Visually rich corpora, about 26,000 pages and 3,099 queries, with relevance, bounding boxes and reference answers (M) | Retrieval success still differs from correct visual grounding |

A [ViDoRe pipeline article](https://huggingface.co/blog/antoineedy/vidore-v3-pipeline-framework-and-leaderboard)
(2026-02-27) compares whole pipelines on eight public datasets with page images and extracted
text, and reports indexing and search time (L). A model score cannot stand in for a pipeline
score (inference).

## 8. Permission, deletion and freshness are retrieval properties

Azure's [document-level access](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview)
page separates application-built security filters from identity-based checks on ingested
permission metadata. Several native paths are generally available in the 2026-10-01 REST API,
others stay in preview, and every generated chunk has to keep the permission metadata (L). Test
with the trusted caller identity and with a revoked document in the corpus (inference).

Azure's [blob deletion guide](https://learn.microsoft.com/en-us/azure/search/search-how-to-index-azure-blob-changed-deleted)
says an indexer detects changes but not deletions. A soft-delete policy has to exist from the first
indexer run, the retention has to outlast the indexer interval, and neither soft-delete method
applies to one-to-many indexing, where entries are deleted through the API (L). Removing a source
file therefore does not prove that its chunks are gone (inference).

[Qdrant's migration guide](https://qdrant.tech/documentation/tutorials-operations/embedding-model-migration/)
gives two paths. The blue-green path fills a second collection while writes go to both; deletes and
partial updates have to pause or get extra logic. The other path adds a second named vector to the same
collection. It needs Qdrant 1.18 or later and a collection that was created with named vectors. New
inserts continue during the backfill and must write both named vectors; updates and deletes of existing
points have to pause (L).

One lifecycle check follows a synthetic document through add, update, revocation and delete, then
queries every serving path, including summaries and caches made from it (inference).

## 9. Visual and graph retrieval extend the question, not the proof

[ColPali](https://arxiv.org/abs/2407.01449) (ICLR 2025) embeds page images as multiple vectors
with late interaction and introduced ViDoRe (M). It is a candidate where text extraction loses
layout. Retrieving the right page does not show that a generator reads its table correctly
(inference).

[GraphRAG](https://arxiv.org/abs/2404.16130) (v2) builds an entity graph with community summaries
and combines partial answers. On global questions over collections of about a million tokens it
gave more comprehensive and diverse answers than a conventional RAG baseline (M). This does not
show better fact lookup, exhaustive counting or superiority over long context. Counting needs its
own method ([model-labels-for-counts.md](model-labels-for-counts.md)).
