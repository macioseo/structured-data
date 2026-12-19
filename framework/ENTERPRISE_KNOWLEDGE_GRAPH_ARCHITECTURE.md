# Arquitetura de Grafo do Conhecimento Holístico e Ontologia de Autoridade para Clientes (Enterprise Entity Knowledge Graph)

> **Missão:** Construir a representação ontológica definitiva de qualquer organização, empresa, profissional liberal ou e-commerce, conectando **fontes heterogêneas de dados** (URLs, PDFs, Markdown, Google Docs, Google Sheets, DOCX, XLSX, TXT e YouTube) a um **Grafo do Conhecimento Conectado** baseado em `Schema.org 30.1`, `W3C RDF/OWL` e diretrizes de autoridade **E-E-A-T**.

---

## 1. Visão Sistêmica do Grafo Conectado (The Total Entity Graph)

Diferente do SEO tradicional que enxerga páginas isoladas (`URLs`), a abordagem ontológica modela a organização como uma **rede de entidades reais do mundo** e suas relações formais:

```mermaid
flowchart TD
    subgraph EnterpriseCore["1. O Núcleo da Entidade (Quem é a Organização?)"]
        ORG["Organização Principal<br/>(Corporation / LocalBusiness / ProfessionalService)"]
        WIKI["sameAs: Wikidata / Wikipedia / Redes Sociais"]
        FOUND["Fundadores & Conselho (Person)"]
        AWARDS["Prêmios, Certificações & Patentes"]
    end

    subgraph AuthorityEEAT["2. Camada de Autoridade & Especialistas (E-E-A-T)"]
        AUTHORS["Especialistas & Autores (Person)"]
        CRED["Credenciais Acadêmicas & Registros (OAB, CRM, CREA)"]
        KNOWS["Áreas de Domínio (knowsAbout)"]
        CITATIONS["Artigos Publicados, Whitepapers & Pesquisas"]
    end

    subgraph CatalogServices["3. Catálogo de Ofertas (O Que Entrega?)"]
        CATALOG["OfferCatalog"]
        PRODS["Produtos Físicos / Digitais (Product)"]
        SERVS["Serviços Especializados (Service)"]
        PRICING["Tabelas de Preço, Prazos & Garantias"]
    end

    subgraph MultiFormatSources["4. Hub de Ingestão Multiformato (De Onde Extrai?)"]
        S_URL["URLs Web & Sitemaps"]
        S_PDF["Catálogos & Manuais em PDF"]
        S_DOC["Google Docs & DOCX de Pauta"]
        S_SHEET["Google Sheets & Tabelas XLSX"]
        S_YT["Vídeos do YouTube (Transcrições)"]
    end

    subgraph SemanticWeb["5. Arquitetura do Site (Como Conecta na Web?)"]
        SITE["WebSite Canônico"]
        P_ABOUT["AboutPage (Propósito e História)"]
        P_SERV["ServicePage / ProductPage (Conversão)"]
        P_AUTHOR["ProfilePage (Autoridade do Especialista)"]
        P_FAQ["FAQPage (Respostas Diretas para IA)"]
    end

    MultiFormatSources -->|Ingestão & Extração| EnterpriseCore
    MultiFormatSources -->|Ingestão & Extração| AuthorityEEAT
    MultiFormatSources -->|Ingestão & Extração| CatalogServices

    EnterpriseCore -->|possui| AuthorityEEAT
    EnterpriseCore -->|oferece| CatalogServices
    EnterpriseCore -->|publica| SemanticWeb

    AUTHORS -->|cria / revisa| CITATIONS
    CITATIONS -->|fundamenta| PRODS
    CITATIONS -->|fundamenta| SERVS
    AUTHORS -->|possui| CRED
    AUTHORS -->|domina| KNOWS
```

---

## 2. Os 5 Pilares de Modelagem da Entidade

### Pilar 1: Entidade Raiz e Identidade Canônica (`Organization` / `LocalBusiness` / `ProfessionalService`)
- **Propósito:** Definir inequivocamente quem é a organização para os algoritmos de busca e LLMs, conectando-a a bases globais de conhecimento.
- **Propriedades Essenciais (`30.1`):**
  - `@id`: URN canônica (`urn:entity:organization:nome-do-cliente`).
  - `name`, `legalName`, `alternateName`, `taxID` (CNPJ / EIN).
  - `url`, `logo`, `address` (`PostalAddress`), `telephone`, `email`.
  - `sameAs`: Conexões semânticas de alta confiança (`Wikidata`, `Wikipedia`, `Crunchbase`, canais oficiais de mídia social).
  - `hasCredential` / `award`: Certificações ISO, registros em conselhos federais, prêmios do setor.
  - `founder` / `alumniOf`: Conexão com os fundadores e sua linhagem de formação.

### Pilar 2: Especialistas, Autores e E-E-A-T (`Person` / `ProfilePage`)
- **Propósito:** Eliminar o anonimato de conteúdos corporativos, comprovando ao Google e aos motores generativos que o conteúdo é assinado ou revisado por autoridades humanas reais.
- **Propriedades Essenciais (`30.1`):**
  - `@type: "Person"`
  - `name`, `jobTitle`, `worksFor` (`@id` da Organização).
  - `alumniOf` (`EducationalOrganization` de renome).
  - `hasCredential`: Diplomas de mestrado/doutorado, certificações da indústria, registros profissionais (CRM, OAB, CFP).
  - `knowsAbout`: Lista de tópicos específicos e ontológicos dominados pelo especialista (ex.: `["Direito Tributário Internacional", "Machine Learning em Saúde"]`).
  - `sameAs`: Perfis acadêmicos e profissionais externos (`LinkedIn`, `Lattes`, `Google Scholar`, `ORCID`).

### Pilar 3: Catálogo Holístico de Serviços (`Service` / `OfferCatalog`)
- **Propósito:** Mapear serviços institucionais, B2B ou profissionais liberais com o mesmo rigor que aplicamos a produtos físicos de e-commerce.
- **Tipos Especializados:** `Service`, `FinancialProduct`, `LegalService`, `MedicalBusiness`, `ConsultingService`.
- **Propriedades Essenciais (`30.1`):**
  - `serviceType`, `provider` (aponta para a Organização), `areaServed` (`AdministrativeArea` / `Country`).
  - `hasOfferCatalog` com múltiplos planos ou pacotes de atendimento.
  - `termsOfService`, `serviceOutput` (entregáveis tangíveis do serviço).
  - `audience` (`PeopleAudience`): Empresas atendidas, faixa de faturamento, perfil de tomador de decisão.
  - `hoursAvailable`, `availableChannel` (presencial, telemedicina, consultoria remota).

### Pilar 4: Produtos e Variantes (`Product` / `ProductGroup`)
- **Propósito:** A estrutura que construímos para o Magalu (5 camadas, Single-Product, especificações ricas, políticas comerciais, prova social anonimizada e conformidade Merchant).
- **Extensível para:** Produtos físicos, bens duráveis, bens de consumo rápido (CPG), softwares (SaaS) e cursos online.

### Pilar 5: Arquitetura Semântica de Páginas e Interlinking
- **Propósito:** Mapear a tipologia de cada URL do site para que o robô entenda a função de cada página na jornada do usuário:
  - `AboutPage`: Apresenta a história, missão e liderança da organização.
  - `ContactPage`: Concentra pontos de contato e atendimento.
  - `ItemPage`: Página de conversão dedicada a um único produto ou serviço.
  - `CollectionPage` / `SearchResultsPage`: Categorias e listagens de catálogo.
  - `ProfilePage`: Página dedicada ao especialista / autor.
  - `Article` / `TechArticle`: Peças de conteúdo técnico assinadas e revisadas.
  - `FAQPage`: Perguntas e respostas objetivas para captura de posição zero e AI Overviews.

---

## 3. Pipeline de Ingestão Multiformato (Como Ingerir Todas as Fontes)

Para permitir que você alimente o framework com **qualquer tipo de arquivo** de um cliente, o motor divide o processamento em 4 estágios:

```mermaid
flowchart LR
    subgraph Ingestion["1. Ingestão Multiformato"]
        U["URLs & Sitemaps"]
        P["PDFs & Relatórios"]
        D["Google Docs & DOCX"]
        S["Google Sheets & XLSX"]
        Y["YouTube & Vídeos"]
        T["TXT & Markdown"]
    end

    subgraph Normalization["2. Normalização & Limpeza"]
        N1["Extração de Texto Limpo"]
        N2["Higienização PII / Privacidade"]
        N3["Neutralização de Terceiros"]
    end

    subgraph EntityExtraction["3. Extração de Entidades (NLP/IA)"]
        E1["Identidade Corporativa"]
        E2["Especialistas & Credenciais"]
        E3["Produtos, Serviços & Preços"]
        E4["Casos de Uso & Depoimentos"]
    end

    subgraph KnowledgeSynthesis["4. Síntese Ontológica"]
        K1["JSON-LD 5 Camadas (Schema 30.1)"]
        K2["Grafo ABox RDF/OWL"]
        K3["Documentação Mermaid + Triplas"]
        K4["Tickets Jira & Guia Técnico"]
    end

    Ingestion --> Normalization
    Normalization --> EntityExtraction
    EntityExtraction --> KnowledgeSynthesis
```

### Formatos Suportados e Tratamento:
1. **URLs Web (Crawling & Scrape):** Leitura de páginas HTML institucionais, extração de meta tags, cabeçalhos (`h1`-`h6`), tabelas de preço e rich text.
2. **PDFs (Manuais, Catálogos, Balanços):** Processamento via `pdfplumber` extraindo especificações técnicas, diagramas, dados regulatórios e selos.
3. **Google Docs & DOCX:** Extração de artigos, whitepapers, posicionamento de marca e biografias de executivos.
4. **Google Sheets, XLSX & CSV:** Conversão de matrizes de produtos, tabelas de atributos, listas de serviços e filiais em grafos relacionais.
5. **Vídeos do YouTube:** Extração de metadados (`VideoObject`), minutagem/capítulos e transcrição de áudio para enriquecer casos de uso e autoridade de fala de fundadores e especialistas.

---

## 4. O Impacto Estratégico no SEO e na IA (SEO + GEO)

Esta arquitetura atua em duas frentes complementares:

### Frente A: SEO Orgânico Clássico (Google Search & Merchant)
- **Rich Results Máximos:** Elegibilidade automática para Rich Snippets de Produto, Artigo, FAQ, Vídeo, Breadcrumb e Sitelinks.
- **Painel do Conhecimento (Knowledge Panel):** Ao estruturar `Organization` com `sameAs` conectando a bases globais (Wikidata, Wikipedia), a probabilidade de o Google consolidar o Knowledge Panel da empresa dispara.
- **Passagem nos Algoritmos de Qualidade (E-E-A-T):** Os conteúdos passam com louvor nos critérios de *Helpful Content* por possuírem vínculo formal com autores credenciados (`knowsAbout`, `hasCredential`).

### Frente B: Generative Engine Optimization (GEO — AI Overviews, Perplexity, ChatGPT Search)
- Os motores de IA não leem páginas inteiras: eles extraem **fatos estruturados** em grafos semânticos.
- O bloco de `FAQPage`, `PeopleAudience` e `DefinedTermSet` fornece as respostas diretas que os modelos utilizam para sintetizar resumos de AI Overview sem alucinar, colocando a marca e seus serviços como a **fonte primária e autoritativa** recomendada pela IA.

---

## 5. Como Operar Este Novo Framework no Seu Dia a Dia

Para rodar em qualquer cliente a partir de agora:

1. **Crie a pasta do cliente em `clients/<nome-do-cliente>/`**.
2. **Preencha o `client-profile.json`** com os dados básicos da empresa (nome, CNPJ, domínio, redes).
3. **Coloque as fontes** na pasta `sources/` (links, PDFs, transcrições, tabelas).
4. **Acione o assistente com a skill `enterprise-semantic-knowledge-engine`**:
   - O assistente processará todos os arquivos, extrairá as entidades, montará os nós ontológicos interconectados e entregará os artefatos prontos e auditados com **0 erros** no validador.
