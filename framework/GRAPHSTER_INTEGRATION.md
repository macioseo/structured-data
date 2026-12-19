# Integração Arquitetural: `wisecubeai/graphster` no Framework Semântico

> **Referência de Origem:** [wisecubeai/graphster](https://github.com/wisecubeai/graphster) (Licença **Apache 2.0**, `com.graphster.orpheus`, Zenodo DOI `10.5281/zenodo` / `419904389`).
> **Regra de Saída (White-Label):** As referências a `graphster`, `wisecubeai` e `orpheus` devem permanecer **exclusivamente na documentação do framework**. **Nenhum artefato de saída para clientes** (`entities/`, `profile/`, `monitoring/`, `.jsonld`, `.ttl`, `.md`, `.tsv`) deve conter menções a `graphster`, `wisecubeai` ou `orpheus`.

---

## 1. Auditoria de Segurança Realizada (Pré-Importação)
Antes da importação para `framework/vendor/graphster/` (sem `.git`), todos os **144 arquivos** do repositório foram inspecionados estaticamente (sem execução de código):
- **Prompt Injection:** `0` ocorrências detectadas.
- **Execução Insegura (`eval`, `exec`, `subprocess`, `os.system`, `pickle.loads`, `yaml.load`):** `0` ocorrências detectadas.
- **Segredos/Chaves Hardcoded:** `0` ocorrências detectadas.
- **Unicode Oculto:** Apenas `5` BOMs UTF-8 padrão (`\ufeff` na linha 1 dos notebooks Zeppelin `.zpln`) — benignos.
- **Licença:** Apache License 2.0 (compatível com uso comercial e integração arquitetural, mantendo atribuição na documentação interna).
- **Nota de Runtime:** O código-fonte principal é **Scala / Apache Spark** (`build.sbt`, `SparkNLP`), mantido em `framework/vendor/graphster/` como referência arquitetural e de modelagem (não é executado automaticamente pelos scripts Python do framework).

---

## 2. Capacidades Concatenadas ao Nosso Framework

### A. Pipeline Unificado em 3 Fases (`Extraction → Fusion → Querying`)
Complementa nossa ingestão multiformato (`framework/ingestion/multiformat_parser.py`) estruturando a construção do Grafo de Conhecimento em 3 etapas formais:
1. **Extraction (Extração tipada por fonte):**
   - *Graph Data* (OWL/RDF) → normalização tabular de triplas.
   - *Structured Data* (CSV, TSV, planilhas, bancos) → validação de completude, nulos e tipagem antes da conversão em triplas.
   - *Text Data* (PDFs, artigos, páginas web) → camada de abstração NLP (NER + Entity Linking + Relation Extraction) desacoplada do motor específico.
2. **Fusion (Fusão e Mapeamento para o Schema-Alvo):**
   - **Matching de entidades** contra o grafo canônico existente (evitando duplicação de `@id`).
   - **Reversão de direção semântica** (ex.: `wrote` ↔ `author`).
   - **Resolução de Metonímia e Nós em Branco (Blank Nodes):** Quando uma fonte traz relação indireta (ex.: gene ↔ químico em vez de proteína ↔ químico), inferir via caminho intermediário ou usar nó em branco resolúvel antes da publicação final.
3. **Querying (Consulta SPARQL / Agêntica):**
   - Alinha-se diretamente ao `Art. 14º` (`query_sparql`, `search_knowledge_graph`, `retrieve_evidence`) do `FRAMEWORK_SEMANTIC_CONTRACT.md`.

### B. Configuração Declarativa de Mapeamento (`Conf` → Triplas)
Inspirado no módulo `core/config` do Graphster (`ColumnValueConf`, `ConcatValueConf`, `FallbackValueConf`, `LiteralValueConf`, `URIGraphConf`, `DataLiteralGraphConf`, `LangLiteralGraphConf`):
- **Regra no Framework:** Nunca codificar URIs ou regras de fallback diretamente dentro de parsers; declarar mapeamentos explícitos entre colunas/campos de entrada e predicados RDF/Schema.org (com idioma `@pt-BR` para `LangLiteral` e tipos XSD para `DataLiteral`).

### C. Módulo Biomédico e Ensaios Clínicos (`datasets/` + Schema.org)
O `graphster` traz conectores e exemplos nativos para **ClinicalTrials**, **MeSH** e mapeamento direto para **Schema.org** (`http://schema.org/MedicalTrial`, `http://schema.org/MedicalCondition`, `http://schema.org/MedicalProcedure`), reforçando nossa vertical **YMYL / Saúde** (ensaios como `NCT03693430` / STEP 5 e `FLOW` vinculados a `Drug` e `MedicalScholarlyArticle`).
