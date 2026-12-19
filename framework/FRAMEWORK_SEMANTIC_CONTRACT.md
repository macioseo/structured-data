---
title: Contrato Semântico, Ontológico e Arquitetural do Framework (Enterprise Semantic Knowledge Engine)
version: 4.0
date: 2026-11-26
status: Contrato Vinculante de Engenharia e Arquitetura
sources_consolidated:
  - "Estado da Arte em Ontologias na Era da IA v1.0 (W3C, Universidades e Arquitetura Neuro-Simbólica)"
  - "Estado da Arte em Ontologias na Era da IA v2.0 (Websites, E-commerce, Patentes, Serviços e Agentes)"
  - "Estado da Arte em Ontologias na Era da IA v3.0 (Personas, Dores, JTBD, Jornadas, Funis, RAG Contextual e NBA)"
  - "Padrão Prático Validado em Produção (Magalu Schema.org 30.1 — 6 Entidades com 0 Erros)"
---

# Contrato Mestre do Framework: Enterprise Semantic Knowledge Engine

> **Cláusula Pétrea (Tese Arquitetural):**  
> O LLM não é banco de dados nem fonte da verdade. A arquitetura do framework é **híbrida e neuro-simbólica**: a **Ontologia** define o contrato semântico e as regras; o **Knowledge Graph (RDF/JSON-LD)** mantém fatos, relações e proveniência; o **SHACL** e os **Validadores** impõem integridade estrutural; modelos de **ML/Embeddings** aprendem padrões e similaridades; **APIs/MCP** consultam dados voláteis em tempo real; e o **LLM** atua exclusivamente como interface linguística, planejador de consultas e agente de exploração fundamentada.

---

## CAPÍTULO I — FUNDAMENTOS TÉCNICOS E PADRÕES (CONSOLIDAÇÃO V1.0)

### Art. 1º — Separação Entre Ontologia, Grafo e Validação
1. **Ontologia (TBox / Modelo Conceitual):** Define classes, subclasses, propriedades de objeto, propriedades de dados, domínios, ranges, axiomas e restrições (`OWL 2` — preferencialmente perfil `OWL 2 RL` quando houver inferência por regras).
2. **Knowledge Graph (ABox / Fatos):** Contém instâncias concretas (`@id` estáveis) e suas relações em triplas RDF (`Sujeito — Predicado — Objeto`).
3. **Validação Operacional (`SHACL` + Schema Validator):** **É proibido** depender apenas de axiomas OWL para validar dados de negócio. Toda publicação exige validação explícita por shapes (`pySHACL`) e pelo validador `Schema.org 30.1`.
4. **Proveniência Obrigatória (`PROV-O`):** Todo fato não trivial extraído ou transformado deve registrar origem (`source`), trecho de evidência (`source_excerpt`), método de extração, data (`observedAt`) e estado de validação.
5. **Open World Assumption (OWA):** Ausência de atributo no grafo **nunca** deve ser interpretada como falsidade (`false`), exigindo regras explícitas de completude no SHACL e tratamento de valores desconhecidos.

### Art. 2º — Separação Epistêmica e Anti-Alucinação
O sistema deve segregar fisicamente e logicamente três naturezas distintas de afirmação:
1. **Fatos Confirmados:** Validados contra fonte oficial / SHACL e armazenados no grafo canônico.
2. **Inferências Lógicas:** Derivadas deterministicamente por raciocinador sobre axiomas da ontologia.
3. **Previsões e Hipóteses (ML / Embeddings / LLM):** Toda extração via LLM ou associação por embedding/GNN entra obrigatoriamente com `status: "candidate"` ou estado epistemológico explícito (`Hypothesis` | `Inferred`), sendo **terminantemente proibida** a gravação direta por LLM no grafo canônico sem validação prévia.

---

## CAPÍTULO II — MODELAGEM COMERCIAL, WEBSITES E SERVIÇOS (CONSOLIDAÇÃO V2.0)

### Art. 3º — Separação Estrita de Entidades (Anti-Colapso Ontológico)
É vedado fundir conceitos distintos sob o mesmo nó ou identificador:
- **Produtos:** `Product` (conceito canônico) ≠ `ProductGroup` (família de variação) ≠ `ProductVariant` (SKU/cor/tamanho/voltagem) ≠ `Offer` (condição comercial/preço/vendedor) ≠ `InventorySnapshot` (estoque volátil) ≠ `WebPage` (URL/documento que exibe a entidade).
- **Serviços:** `Service` (conceito do serviço) ≠ `ServiceProvider` (prestador/técnico/empresa) ≠ `ServicePackage` (escopo/pacote) ≠ `ServiceArea` (região atendida) ≠ `ServiceChannel` (presencial/online) ≠ `AppointmentSlot` (disponibilidade em agenda) ≠ `Quote` (orçamento).
- **Autoria e Organização (E-E-A-T):** `Organization` (razão social/fabricante/empresa) ≠ `Brand` (marca comercial) ≠ `Person` (fundador, autor, revisor técnico com `knowsAbout` e `hasCredential`).

### Art. 4º — Dados Estáveis vs. Voláteis/Operacionais
1. O Knowledge Graph armazena **conhecimento semântico estável** (identidade, marca, especificações técnicas normalizadas com unidade explícita, compatibilidades, certificações, estrutura do site).
2. Dados **voláteis** (`price`, `stock`, `deliveryTime`, `appointmentSlot`, `quote`) possuem obrigatoriamente `observedAt`, `validFrom`, `validThrough`, `currency` e `source`.
3. **Regra Transacional:** O Knowledge Graph **não substitui** ERP, PIM, CRM ou sistema de agenda. Antes de qualquer conversão (carrinho, checkout, reserva), sistemas operacionais devem ser consultados em tempo real via API/MCP.

### Art. 5º — Arquitetura Semântica em Dois Níveis (Interno vs. Público)
1. **Nível 1 — Ontologia Interna (`knowledge-graph.jsonld`):** Riquíssima, multimodal, contendo regras de compatibilidade (`compatibleWith`, `incompatibleWith`, `requires`), proveniência, personas, jornadas e avaliações completas anonimizadas.
2. **Nível 2 — Camada de Interoperabilidade Pública (`schema-markup.jsonld` & Feeds):** Tradução rigorosa para **`Schema.org 30.1`** em **5 camadas conectadas por `@id`** (`ItemPage/Breadcrumb`, `Product/Service/Organization/Brand`, `Offer/Shipping/Return/Warranty`, `AggregateRating/Review/Notes`, `PeopleAudience/DefinedTermSet/FAQPage`) e mapeamentos dedicados para feeds comerciais (Google Merchant / OpenAI Agentic Commerce Feeds).
3. **Compatibilidade como Restrição Rígida:** Relações de compatibilidade técnica (`voltage`, `size`, `requires`, `incompatibleWith`) atuam como **filtros determinísticos prévios (hard constraints)**; similaridade vetorial ou ranking de ML nunca podem sobrepor incompatibilidades técnicas.

---

## CAPÍTULO III — INTELIGÊNCIA RELACIONAL, PERSONAS, JORNADAS E RAG (CONSOLIDAÇÃO V3.0)

### Art. 6º — Modelagem Ontológica da Demanda Humana
1. **`Persona` vs. Indivíduo:** `Persona` é um arquétipo de segmento construído sobre pesquisa e dados agregados. É proibido inferir atributos sensíveis ou tratar uma visita anônima como pertencente definitivamente a uma persona.
2. **Jobs to Be Done (`JobToBeDone`):** Toda necessidade deve poder ser conectada pela tríade `Situation` + `Trigger` + `Motivation` → `DesiredOutcome`, permitindo que a busca recupere soluções cross-category fundamentadas.
3. **Dores (`PainPoint`) e Benefícios (`ExpectedBenefit`) como Entidades:**
   - Dores tipadas (`FunctionalPain`, `FinancialPain`, `OperationalPain`, `EmotionalPain`, `InformationPain`, `TrustPain`, `TimePain`, `AccessibilityPain`).
   - Benefícios segregados obrigatoriamente entre: *alegado pelo fabricante*, *demonstrado por evidência*, *esperado pela persona* e *percebido pós-uso*.

### Art. 7º — Separação Entre Jornada Temporal (`CustomerJourney`) e Funil (`MarketingFunnel`)
1. **`CustomerJourney`:** Modela a experiência temporal **não-linear** (permite retornos, pausas, abandono, reengajamento e múltiplos canais/touchpoints) composta por eventos ordenados cronologicamente (`JourneyEvent`).
2. **`MarketingFunnel`:** Modela a progressão operacional e mensurável de negócio (funis distintos para aquisição, e-commerce, orçamento, agendamento, SaaS/assinatura, retenção).
3. **`Content` como Entidade Semântica:** Todo conteúdo (`Article`, `Video`, `ProductGuide`, `ComparisonGuide`, `FAQ`, `CaseStudy`) deve ser anotado com `targetsPersona`, `addressesPainPoint`, `answersObjection`, `supportsJourneyStage` e `hasEvidence`.

### Art. 8º — RAG Contextualizado em 6 Camadas, NBC e NBA
1. **Recuperação Híbrida Contextual (Não apenas vetorial):** Quando houver KG RDF disponível, é proibido substituí-lo por GraphRAG textual genérico. O pipeline de recuperação segue:
   - *Camada 1:* Detecção de Intenção (`intent`);
   - *Camada 2:* Contexto e Consentimento (`locale`, canal, etapa);
   - *Camada 3:* Consulta Ontológica (`SPARQL` / navegação em subgrafo de dores, benefícios, compatibilidade e conteúdos);
   - *Camada 4:* Recuperação Vetorial/Lexical (sinônimos, reviews, descrições);
   - *Camada 5:* Consulta Operacional em tempo real (preço, estoque, agenda);
   - *Camada 6:* Síntese fundamentada com bundle completo de evidências e capacidade explícita de abstenção quando não houver prova.
2. **Next Best Content (NBC) & Next Best Action (NBA):** O agente recomenda conteúdos ou ações autorizadas que maximizem a utilidade e reduzam o risco da decisão (inclusive esclarecer specs faltantes ou contraindicar produto incompatível), nunca maximizando apenas conversão imediata sobre vulnerabilidades.

### Art. 9º — Governança Epistêmica, Privacidade e Limites Éticos
1. **Estados Epistemológicos:** Todo relacionamento comportamental ou extraído carrega obrigatoriamente `evidence_status` ∈ `{Hypothesis, Declared, Observed, Inferred, Validated, Rejected, Expired}`.
2. **Três Níveis de Privacidade:** Nível A (`Persona Agregada`) ≠ Nível B (`Contexto de Sessão`) ≠ Nível C (`Perfil Individual` sob base legal LGPD e consentimento explícito).
3. **Atribuição vs. Causalidade:** Modelos de atribuição em funis não provam causalidade sem desenho experimental / grupos de controle.

---

## CAPÍTULO IV — CONTRATO OPERACIONAL, INGESTÃO MULTIFORMATO E VALIDAÇÃO DE PRODUÇÃO

### Art. 10º — Estrutura Obrigatória de Projetos de Clientes
Sempre que um novo projeto for criado no workspace, a estrutura canônica de diretórios é:
```text
e:\Clientes\Neil Patel\Clientes\<Nome do Cliente>\<yy-mm>\
├── profile/     <- client-profile.json (domínio, CNPJ, stack, prefixo PII, redes sameAs, políticas)
├── sources/     <- Entradas multiformato brutas (URLs, PDFs, MDs, Docs, Sheets, DOCX, XLSX, TXT, YouTube)
└── entities/    <- Saídas validadas por entidade (produto, serviço, autor ou institucional)
```

### Art. 11º — Pipeline de Ingestão Multiformato (`Ingestion Hub`)
Todas as fontes enviadas em `sources/` são processadas antes da síntese ontológica:
- **URLs Web & Sitemaps:** Extração determinística (HTML semântico, JSON-LD pré-existente, metatags, tabelas, breadcrumbs) + extração estruturada assistida.
- **PDFs / Manuais / Catálogos:** Extração via `pdfplumber` preservando especificações numéricas, normas regulatórias (Inmetro, Procel, Anatel) e garantias.
- **Google Docs / DOCX / MDs / TXTs:** Extração de narrativas institucionais, biografias de autores (`Person`, `hasCredential`, `knowsAbout`), objeções e reviews.
- **Google Sheets / XLSX / CSV:** Conversão tabular para `OfferCatalog`, `ProductGroup` e matrizes de variantes.
- **YouTube (Vídeos & Transcrições):** Modelagem de `VideoObject`, extração de capítulos, provas técnicas e pares para `FAQPage`.

### Art. 12º — Entregáveis Padrão por Entidade e Entrega Consolidada (Os 6 Artefatos Obrigatórios)
Cada produto, serviço, autor ou organização gerada em `entities/<slug-entidade>/` deve entregar:
1. `knowledge-graph.jsonld` — Grafo ABox completo (ontologia interna + proveniência + reviews anonimizados + personas/JTBD).
2. `knowledge-graph.md` — Documentação humana/executiva com diagramas Mermaid, triplas (Sujeito → Predicado → Objeto), ficha técnica, públicos, casos de uso e trade-offs.
3. `schema-markup.jsonld` — Payload público `Schema.org 30.1` em 5 camadas pronto para produção.
4. `schema-ssr-snippet.html` — Bloco `<script type="application/ld+json">` pronto para SSR/SSG com escape XSS (`<` → `\u003c`), zero injeção via GTM e compatível com CMPs.
5. `implementation-guide.md` — Guia de engenharia específico para a stack do cliente + Épico e tickets de Jira detalhados (BFF, Frontend, MarTech, CRO, QA).
6. `<cliente>-dados-estruturados-google-docs.md` (Entrega Consolidada em `entities/` + Artefato para Google Docs) — Documento Markdown pronto para colagem no Google Docs reunindo todas as URLs/entidades validadas no formato padrão:
   ```text
   N. <Título da Seção / Página>
   Na URL: <URL canônica> (<orientações técnicas necessárias, ex.: personalização por produto, SSR vs JS, noindex>):

   <script type="application/ld+json">
   { ... }
   </script>
   ```

### Art. 13º — Regras Invioláveis de Validação `Schema.org 30.1` & Rich Results
Herdadas das 6 rodadas reais de auditoria no `validator.schema.org` e Google Rich Results Test (`framework/scripts/validate_schema.py`):
1. **Single Product na PDP:** Apenas o item principal da página usa `@type: "Product"`. Modelos comparados usam `@type: "ProductModel"`; acessórios de cross-sell vão em `additionalProperty`.
2. **Domínio/Alcance Estritos:**
   - `operatingSystem` **nunca** vai na raiz de `Product` (vai em `specification[]` como `PropertyValue`).
   - `manufacturer` aponta obrigatoriamente para `@type: "Organization"` (nunca `Brand`).
   - `inProductGroupWithID` recebe apenas string literal (`Text`); para apontar ao objeto `ProductGroup`, usar **`isVariantOf`**.
   - `predecessorOf` / `successorOf` conectam apenas nós `@type: "ProductModel"` (nunca `Product`).
3. **Datas e Unidades:**
   - `datePublished`, `releaseDate`, `validFrom` sempre em **ISO 8601 (`YYYY-MM-DD`)**.
   - `WarrantyPromise.durationOfWarranty` sempre como nó `@type: "QuantitativeValue"` (`value`, `unitCode: "ANN"`) + `description` (nunca `warrantyScope` em texto livre).
4. **Eficiência Energética e Merchant Listings:**
   - `hasEnergyEfficiencyCategory`, `energyEfficiencyScaleMin` e `energyEfficiencyScaleMax` usam estritamente `http://schema.org/EUEnergyEfficiencyCategory*` (protocolo `http://` + prefixo `EU`).
   - `Product.image` obrigatório; `ProductGroup.hasVariant` inclui `"size"` quando `variesBy` listar `size`.
   - `OfferShippingDetails` inclui `deliveryTime` (`ShippingDeliveryTime` em `DAY`); `MerchantReturnPolicy` inclui `returnMethod: "https://schema.org/ReturnByMail"`.
   - Sem `SpeakableSpecification` (`xpath`/`cssSelector`) em PDPs comerciais.
5. **Privacidade e Neutralidade Absoluta:**
   - `0` nomes reais de usuários ou dados PII (usar prefixo anonimizado do cliente, ex.: `#MGL-XX`, `#REV-XXX`).
   - `0` menções a marketplaces ou concorrentes externos listados no perfil do cliente.

### Art. 14º — Contrato Operacional do Agente e Ferramentas (MCP)
Quando acoplado a assistentes conversacionais, o agente operará via ferramentas segregadas por permissão (padrão MCP):
- **Leitura Semântica:** `search_knowledge_graph`, `lookup_knowledge_graph_entities`, `query_sparql`, `get_product_compatibility`, `get_service_requirements`, `retrieve_evidence`.
- **Consulta Operacional Real-Time:** `check_price`, `check_inventory`, `estimate_delivery`, `get_available_slots`, `request_service_quote`.
- **Transação (requer autenticação + confirmação explícita):** `add_to_cart`, `book_service`, `create_order`.
- **Proibição Absoluta:** O agente conversacional não possui permissão de escrita direta no grafo canônico.

### Art. 15º — Pipeline Declarativo de Extração, Fusão e Mapeamento (`Extraction → Fusion → Querying`)
Conforme detalhado em `framework/GRAPHSTER_INTEGRATION.md` (baseado na arquitetura de referência `wisecubeai/graphster`, Apache 2.0):
1. **Segregação por Fase:** Toda ingestão heterogênea (grafos RDF/OWL, tabelas CSV/TSV/planilhas e texto não estruturado) deve passar por **Extração tipada** → **Fusão com resolução de entidades, metonímia e blank nodes** → **Consulta (`SPARQL` / JSON-LD)**.
2. **Mapeamento Declarativo:** Regras de conversão tabular-para-tripla (colunas, concatenações, fallbacks, literais tipados e literais com idioma `@pt-BR`) devem ser declaradas de forma configurável, separadas do código de parsing.
3. **Higiene White-Label nos Artefatos de Saída:** Referências a `graphster`, `wisecubeai` ou `orpheus` são **estritamente restritas à documentação interna do framework** e **nunca** podem vazar para entregáveis de clientes (`entities/`, `profile/`, `monitoring/`, JSON-LD, TTL ou relatórios).

### Art. 16º — Validação e Extração de Entidades (Google Knowledge Graph MCP + Wikidata MCP)
Conforme detalhado em `framework/GOOGLE_KG_MCP_INTEGRATION.md`:
1. **Confronto de Entidades Catalogadas (Google KG + Wikidata):** Toda entidade central extraída do site ou produto (empresa-mãe, marca, fabricante, autoridade regulatória, princípio ativo, modelo) deve ser verificada via `search_knowledge_graph` / `lookup_knowledge_graph_entities` e via **Wikidata MCP** (`https://wd-mcp.wmcloud.org/mcp/`).
2. **Regra de Busca Bilíngue no Wikidata (`pt` → `en`):** Pesquisar sempre os termos primeiro em **português (`pt`)** e, em caso de inexistência ou ausência de item correspondente (`Q-ID`), pesquisar os **equivalentes em inglês (`en`)** para extração de `Q-ID`, declarações estruturadas e `sameAs` (`https://www.wikidata.org/wiki/Q...`).
3. **Estratégia de Ancoragem:** Entidades já catalogadas devem ter `@type` alinhado e `sameAs` enriquecido com URLs canônicas oficiais (Wikidata / Wikipedia / site oficial); entidades recém-lançadas ainda não catalogadas (`UNCATALOGED`) devem ser ancoradas explicitamente em entidades já catalogadas (`parentOrganization`, `manufacturer`, `activeIngredient`).

### Art. 17º — Vinculação à Taxonomia de Produtos do Google (E-commerce)
Sempre que o cliente for um **e-commerce**, é obrigatório consultar a versão mais recente da taxonomia oficial do Google Product Category e vincular cada produto/categoria:
1. **Fontes Oficiais (consultar versão vigente no momento da auditoria):**
   - `pt-BR` (prioritária para rótulos e `category`): `https://www.google.com/basepages/producttype/taxonomy-with-ids.pt-BR.txt`
   - `en-US` (referência canônica / fallback): `https://www.google.com/basepages/producttype/taxonomy-with-ids.en-US.txt`
2. **Representação em Schema.org 30.1:**
   - Em `Product` / `ProductGroup`, preencher `category` com o caminho completo oficial em `pt-BR` (ex.: `"Eletrônicos > Comunicações > Telefonia > Celulares"`) e registrar o ID numérico oficial em `additionalProperty` (`@type: "PropertyValue"`, `propertyID: "google_product_category"`, `name: "<caminho>"`, `value: "<ID>"`) e no `knowledge-graph.jsonld`.

### Art. 18º — Artefato Único Consolidado de Entrega (`<CLIENTE>_DADOS_ESTRUTURADOS.md`)
Toda auditoria deve gerar, além dos arquivos individuais `.jsonld` validados, um único documento consolidado seguindo o modelo `framework/templates/DELIVERY_STRUCTURED_DATA_TEMPLATE.md`:
- Seções numeradas iniciando por `# 1. Todas as páginas - informações sobre o site e a marca`;
- Linha `Na URL: <URL> — <comentários breves de implementação, ajustes e adequações necessárias>` (sem envolver o texto dos comentários em `< >`);
- Bloco `<script type="application/ld+json"> ... </script>` pronto para cópia/injeção.

### Art. 19º — Unicidade Canônica de Entidades (`@id` Único) e No-UNA
**Entidades únicas devem ser tratadas como únicas em toda a arquitetura semântica**, independentemente de idioma, rota ou canal:
1. **`Organization`, `WebSite`, `Product`, `SoftwareApplication`, `Drug`, `Person`, `Service` e `Dataset`** representam entidades canônicas únicas e **devem manter exatamente o mesmo `@id` global** em todas as páginas e versões de idioma (ex.: `/pt`, `/en`, `/es`).
2. **Apenas os documentos/representações por rota e idioma** (`WebPage`, `AboutPage`, `FAQPage`, `MedicalWebPage`, `BreadcrumbList`) recebem `@id` específicos por URL (ex.: `/pt#webpage`, `/en#webpage`, `/es#webpage`), conectando-se ao mesmo `WebSite` via `isPartOf` e entre si via `workTranslation` / `translationOfWork`.
3. **No Unique Name Assumption (No-UNA):** Em OWL/RDF, dois IRIs diferentes podem referir-se à mesma entidade até que se declare o contrário. No grafo interno (`ontology.ttl` / `knowledge-graph.jsonld`), entidades canônicas distintas devem ser explicitamente separadas via `owl:differentFrom` ou `owl:AllDifferent`, usando `framework/ontology/core.ttl` como TBox base e validando via `validate_shacl.py` (`base-shapes.ttl`) e `validate_owl.py`.

### Art. 20º — Padrão Permanente de Diretórios para Todas as Auditorias (Ontologia, RAG, Grafo de Conhecimento e Dados Estruturados)
Fica definido como padrão obrigatório para todas as auditorias daqui por diante:
1. **Projeto / Framework Central:** `E:\Clientes\Dados Estruturados\framework\` (com `schemaorg-main\` em `E:\Clientes\Dados Estruturados\schemaorg-main\`).
2. **Artefatos de Cada Cliente:** Sempre salvos em `E:\Clientes\Neil Patel\<nome do cliente>\<ano-mes>\Dados Estruturados\`, contendo:
   - `profile/client-profile.json`
   - `sources/` (sínteses e dados extraídos)
   - `entities/` (`ontology.ttl`, `knowledge-graph.jsonld`, `knowledge-graph.md`, `*-shapes.ttl`, `rag-context.md`, JSON-LDs por página validados com `0` erros em Schema.org 30.1, `IMPLEMENTATION_GUIDE.md` e `<CLIENTE>_DADOS_ESTRUTURADOS.md`).

---

## CAPÍTULO V — CRITÉRIOS DE ACEITE DE QUALQUER ENTREGA

Nenhuma entrega gerada por este framework será considerada concluída sem atingir simultaneamente:
1. **`0` Erros e `0` Avisos** no validador automatizado local (`validate_schema.py` contra `schemaorg-current-https.jsonld` v30.1).
2. **`0` IDs `@id` órfãos** no `@graph`.
3. **`0` Vazamentos de PII** ou termos concorrentes proibidos.
4. **100% de Proveniência e Separação Ontológica** respeitada entre `Product`/`Service`, `Offer`, `WebPage`, `Persona`, `Journey` e `Funnel`.
