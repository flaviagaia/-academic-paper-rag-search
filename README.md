# Academic Paper RAG Search

## PT-BR

### Visão rápida
Este projeto mostra como estruturar uma experiência de **busca e Q&A sobre papers acadêmicos usando RAG**. O sistema recebe uma pergunta, recupera os trechos mais relevantes do corpus científico local e monta uma resposta grounded com citações explícitas.

### Por que este projeto faz sentido para Elsevier
Produtos de informação científica precisam equilibrar:
- descoberta de conteúdo;
- precisão de recuperação;
- transparência da evidência usada;
- experiência de leitura e confiança na resposta.

Esse projeto foi desenhado justamente para esse tipo de cenário: **scholarly search com grounding**.

### O que o projeto faz
1. Gera um corpus local de abstracts, methods, discussion e conclusions.
2. Indexa o corpus com `TF-IDF`.
3. Recupera os papers mais relevantes para a pergunta.
4. Constrói uma resposta grounded com citações.
5. Exporta um relatório estruturado em `JSON`.
6. Expõe uma `FastAPI` simples para integração com engenharia.

### Arquitetura conceitual
```mermaid
flowchart LR
    A["Academic paper corpus"] --> B["Lexical retrieval"]
    B --> C["Top-k scientific evidence"]
    C --> D["Grounded answer builder"]
    D --> E["JSON report and API response"]
```

### Estrutura do repositório
- [src/sample_data.py](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/src/sample_data.py)
  Gera o corpus local de papers.
- [src/retrieval.py](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/src/retrieval.py)
  Implementa o retrieval com `TF-IDF + cosine similarity`.
- [src/generation.py](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/src/generation.py)
  Constrói a resposta grounded e as citações.
- [src/pipeline.py](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/src/pipeline.py)
  Orquestra o run ponta a ponta.
- [app.py](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/app.py)
  Expõe a API de busca/Q&A.
- [tests/test_project.py](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/tests/test_project.py)
  Valida o contrato do pipeline.

### Corpus científico local
O corpus simula um catálogo pequeno de papers com foco em:
- RAG para educação;
- chunking e retrieval;
- citation fidelity;
- vector search;
- produção de APIs de RAG;
- mitigação de hallucination.

### Técnicas utilizadas
#### 1. Retrieval reproduzível
O projeto usa `TF-IDF` com `cosine similarity` como baseline lexical determinístico.

Por que isso importa:
- facilita teste e debugging;
- permite benchmark claro;
- é um bom ponto de partida antes de embeddings e reranking.

#### 2. Grounded answer with citations
A resposta usa o paper mais relevante como base principal e adiciona evidência secundária quando ela também é útil.

Isso ajuda a demonstrar:
- grounding;
- citação explícita;
- controle de confiança;
- melhor rastreabilidade da resposta.

#### 3. API pronta para produção
O projeto inclui `FastAPI` para mostrar como a funcionalidade pode ser plugada em um backend maior de busca científica ou assistente editorial.

### Contrato de saída
O pipeline gera:
- [academic_rag_search_report.json](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/data/processed/academic_rag_search_report.json)

Campos principais:
- `query`
- `answer`
- `confidence`
- `sources`
- `limitation_note`

### Resultado atual
- `dataset_source = academic_paper_local_sample`
- `document_count = 8`
- `top_source = PAPER-1003`
- `top_similarity = 0.2149`
- `confidence = 0.4083`

### Como executar
```bash
python3 main.py
python3 -m unittest discover -s tests -v
```

### Como rodar a API
```bash
uvicorn app:app --reload
```

Endpoints:
- `GET /health`
- `POST /search`

Exemplo:
```json
{
  "query": "How do grounded RAG systems reduce hallucinations and improve citation quality?",
  "top_k": 3
}
```

### Contrato da API
`POST /search` retorna:
- `query`
- `answer`
- `confidence`
- `sources`
- `limitation_note`

Esse contrato é útil para:
- scholarly search assistants;
- evidence panels;
- editorial copilots;
- logging e observabilidade de retrieval.

### Do básico ao avançado
No nível básico, este é um pipeline de busca lexical + resposta estruturada.

No nível intermediário, ele é um **RAG acadêmico grounded**.

No nível avançado, ele permite discutir:
- scholarly retrieval;
- citation fidelity;
- confiança e observabilidade de resposta;
- API handoff para engenharia;
- evolução para embeddings, hybrid ranking e citation graph signals.

### Como defender este projeto em entrevista
- ele tem aderência direta a conteúdo científico;
- mostra RAG com foco em busca e não só chatbot;
- enfatiza grounding e citação, pontos muito relevantes em contexto editorial e acadêmico;
- é fácil de evoluir para um stack mais próximo de produção.

### Arquitetura alvo em produção
Uma evolução natural deste MVP seria:
- ingestão de abstracts e seções completas;
- hybrid search com lexical + vetorial;
- reranking;
- sinais adicionais de citation graph e freshness;
- API consumida por produto de descoberta científica.

## EN

### Quick overview
This project structures an **academic paper RAG search** workflow. It receives a research-style question, retrieves the most relevant scientific passages, and builds a grounded answer with explicit citations.

### Why this fits Elsevier-like use cases
Scientific information products need to balance:
- discovery;
- retrieval precision;
- evidence transparency;
- answer trustworthiness.

This repository is designed for that setting: **scholarly search with grounding**.

### What the project does
1. Builds a local scientific paper corpus.
2. Indexes it with `TF-IDF`.
3. Retrieves top-ranked papers for a question.
4. Builds a grounded answer with citations.
5. Exports a structured `JSON` report.
6. Exposes a simple `FastAPI` service.

### Output contract
The project exports:
- [academic_rag_search_report.json](/Users/flaviagaia/Documents/CV_FLAVIA_CODEX/-academic-paper-rag-search/data/processed/academic_rag_search_report.json)

Main fields:
- `query`
- `answer`
- `confidence`
- `sources`
- `limitation_note`

### Current result
- `dataset_source = academic_paper_local_sample`
- `document_count = 8`
- `top_source = PAPER-1003`
- `top_similarity = 0.2149`
- `confidence = 0.4083`

### Run locally
```bash
python3 main.py
python3 -m unittest discover -s tests -v
```

### API
```bash
uvicorn app:app --reload
```

### Advanced discussion points
This repository is useful to discuss:
- scholarly retrieval;
- grounded scientific answers;
- citation transparency;
- evolution toward hybrid search and richer production RAG systems.

### Production-facing interpretation
This MVP already separates:
- corpus preparation;
- retrieval;
- answer building;
- API delivery.

That is a useful handoff shape for engineering teams building scientific information products.
