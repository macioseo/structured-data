# Enterprise Semantic Knowledge Engine & Structured Data Framework

An open, neuro-symbolic framework for building **Enterprise Knowledge Graphs**, **OWL 2 ontologies**, **SHACL validation pipelines**, and **Schema.org 30.1 JSON-LD** structured data implementations ready for search engines, AI agents, and Retrieval-Augmented Generation (RAG).

## Core Architecture

- **Semantic & Ontological Separation:** Strict separation between TBox (`OWL 2 RL` in `framework/ontology/core.ttl`), ABox (`knowledge-graph.jsonld`), Closed-World operational validation (`SHACL` in `framework/ontology/base-shapes.ttl`), and public interoperability (`Schema.org 30.1`).
- **Logical & Structural Rigor:** Built around Open World Assumption (OWA), No Unique Name Assumption (No-UNA via `owl:differentFrom` / `owl:AllDifferent`), epistemic status tracking, and `PROV-O` provenance.
- **Automated Validation:**
  - `framework/scripts/validate_schema.py` — Schema.org 30.1 & Rich Results validator.
  - `framework/scripts/validate_shacl.py` — Closed-World SHACL validator (`pyshacl` + `rdflib`).
  - `framework/scripts/validate_owl.py` — OWL 2 logical consistency & entailment checker (`owlready2`).
- **Multi-Format Ingestion & Entity Grounding:** Pipelines for web pages, PDFs, spreadsheets, and transcripts, grounded against **Google Knowledge Graph** and **Wikidata**.

## How to Generate Structured Data at Scale

All raw data is placed in a project's `sources/` directory alongside a `profile/client-profile.json` configuration (domain, stack, `sameAs` links, and anonymization rules). The multi-format ingestion hub (`framework/ingestion/multiformat_parser.py`) normalizes heterogeneous inputs **at scale** before ontological synthesis:

- **Web URLs & Sitemaps:** Deterministic extraction of semantic HTML, existing JSON-LD, meta tags, tables, and breadcrumbs.
- **PDFs, Manuals & Catalogs:** Numeric specification, regulatory compliance, and warranty extraction (via `pdfplumber`).
- **Documents (Google Docs, DOCX, Markdown, TXT):** Institutional narratives, author credentials (`Person`, `hasCredential`, `knowsAbout`), objections, and reviews.
- **Spreadsheets (Google Sheets, XLSX, CSV):** Tabular conversion into `OfferCatalog`, `ProductGroup`, and variant matrices.
- **YouTube Videos & Transcripts:** `VideoObject` modeling, chapters, technical evidence, and `FAQPage` pairs.

## Output Artifacts & How to Use Them

For each validated entity or domain scope, the framework produces structured deliverables in `entities/`:

1. **`ontology.ttl` & `*-shapes.ttl`** — Domain OWL 2 TBox and Closed-World SHACL shapes. *Use for:* logical consistency checks (`validate_owl.py`) and data completeness gates (`validate_shacl.py`).
2. **`knowledge-graph.jsonld`** — Full internal ABox graph with provenance (`PROV-O`), epistemic status, personas, and compatibility rules. *Use for:* loading into RDF triplestores, querying via `SPARQL`, and grounding hybrid **RAG** pipelines.
3. **`knowledge-graph.md`** — Human-readable documentation with Mermaid diagrams, triples (`Subject -> Predicate -> Object`), and trade-offs. *Use for:* stakeholder alignment and architecture reviews.
4. **`schema-markup.jsonld`** — Public `Schema.org 30.1` payload in 5 `@id`-linked layers. *Use for:* validation against `validate_schema.py` and Google Rich Results / Merchant Listings.
5. **`schema-ssr-snippet.html`** — Production-ready `<script type="application/ld+json">` block with XSS escaping (`<` -> `\u003c`). *Use for:* direct **SSR/SSG** injection (never via GTM).
6. **`implementation-guide.md`** — Stack-specific engineering guide and Jira tickets. *Use for:* frontend, BFF, MarTech, and QA handoff.
7. **`<client>-dados-estruturados-google-docs.md`** — Consolidated delivery document ready to paste into **Google Docs**, organized by URL with implementation notes and JSON-LD blocks.

## Quick Start

```bash
pip install -r framework/requirements.txt
python framework/scripts/validate_schema.py <your-schema.jsonld>
python framework/scripts/validate_shacl.py <your-graph.jsonld> framework/ontology/base-shapes.ttl
python framework/scripts/validate_owl.py framework/ontology/core.ttl
```

## Warm Acknowledgments & Credits

This project stands on the shoulders of giants. We extend our warmest gratitude to the authors, maintainers, researchers, and communities behind the open standards, educational resources, and open-source repositories that made this framework possible:

- **W3C Semantic Web Standards:** To the working groups and editors behind **RDF**, **RDFS**, **OWL 2**, **SHACL**, **SKOS**, **PROV-O**, **JSON-LD**, and **SPARQL** for establishing the formal mathematical and engineering foundations of the Semantic Web.
- **Schema.org Community:** To the **Schema.org** maintainers and contributors (v30.1) for providing the universal vocabulary that bridges enterprise knowledge graphs with search engines and AI systems.
- **Skema Learn (`learn.skema.world`):** To the creators of **Skema Learn** for their clear, rigorous, and freely accessible curriculum on Knowledge Representation, Description Logic, OWA vs. CWA, and No-UNA.
- **Wisecube AI (`wisecubeai/graphster`):** To the authors of **Graphster** (Apache 2.0) for their inspiring declarative `Extraction -> Fusion -> Querying` architecture for heterogeneous knowledge graph construction.
- **Google Knowledge Graph & Wikidata Communities:** To the **Wikidata** contributors and the authors of **Google Knowledge Graph MCP** for enabling open, verifiable entity linking and grounding.
- **Python Semantic Web Ecosystem:** To the maintainers of **`rdflib`**, **`pySHACL`**, **`owlready2`**, and **`pdfplumber`** for making formal ontology reasoning and validation practical in Python.
