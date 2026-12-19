# Integração MCP: Google Knowledge Graph Search (`houtini-ai/google-knowledge-graph-mcp`)

> **Repositório de Origem:** [houtini-ai/google-knowledge-graph-mcp](https://github.com/houtini-ai/google-knowledge-graph-mcp) (`@houtini/google-knowledge-graph-mcp` v1.0.10, Licença **MIT**).
> **Regra White-Label:** Referências ao repositório/MCP ficam restritas à documentação do framework. Nos artefatos de saída de clientes (`.jsonld`, `.ttl`, relatórios), utilizam-se apenas os dados públicos validados (ex.: `sameAs` Wikipedia/Wikidata, `@type`, descrições canônicas).

---

## 1. Auditoria de Segurança (20 arquivos inspecionados)
- **Prompt Injection:** `0` ocorrências.
- **Execução Insegura (`eval`, `new Function`, `child_process`, `execSync`, `spawnSync`):** `0` ocorrências.
- **Unicode Oculto:** `0` ocorrências.
- **Segredos Hardcoded:** `0` ocorrências.
- **Destino de Rede Único:** `https://kgsearch.googleapis.com/v1/entities:search` (API pública oficial do Google Knowledge Graph).
- **Dependências:** Apenas `@modelcontextprotocol/sdk` (`^1.26.0`) e `zod` (`^4.6.7`).

---

## 2. Ferramentas MCP Disponibilizadas e Uso no Framework
1. **`search_knowledge_graph(query, languages?, types?, limit?)`**
   - Pesquisa entidades catalogadas no Google Knowledge Graph (ex.: `Eurofarma`, `Novo Nordisk`, `Anvisa`, `Semaglutida`, `Apple`, `Electrolux`, `Midea`, `iPhone`).
   - Recomendado usar `languages: ["pt", "en"]` para entidades brasileiras/farmacêuticas e filtrar por `types` (`Organization`, `MedicalOrganization`, `GovernmentOrganization`, `Drug`, `Brand`, `Corporation`).
2. **`lookup_knowledge_graph_entities(ids, languages?)`**
   - Consulta entidades específicas pelo Machine ID (`MID`, ex.: `/m/...` ou `/g/...`) retornado na busca inicial.

---

## 3. Fluxo de Validação de Entidades (Sites e Produtos)
Antes de publicar o `knowledge-graph.jsonld` ou os JSON-LDs de página:
1. **Extração:** Listar todas as entidades principais citadas no conteúdo do site/produto (Organização-mãe, Parceiros, Autoridades Governamentais, Princípio Ativo, Marca, Modelo).
2. **Consulta ao Google Knowledge Graph:** Invocar `search_knowledge_graph` para cada entidade.
3. **Classificação de Alinhamento:**
   - **Catalogada (`MATCH`):** Entidade encontrada com `resultScore` relevante e `@type` compatível → alinhar `@type` do nosso JSON-LD e enriquecer `sameAs` (URL oficial / Wikipedia retornada em `detailedDescription.url`).
   - **Divergente (`TYPE_MISMATCH`):** Nosso JSON-LD usa `@type` diferente do já catalogado no Google KG → ajustar ou multi-tipar quando compatível com Schema.org 30.1.
   - **Não Catalogada (`UNCATALOGED`):** Entidade nova ou marca local ainda sem `MID` público (ex.: produto recém-lançado) → reforçar âncoras semânticas ligando-a via `manufacturer`, `parentOrganization`, `activeIngredient` ou `isPartOf` a entidades **já catalogadas** no Google KG.

---

## 4. Como Ativar no Antigravity (`mcp_config.json`)
Requer uma **Google Cloud API Key** gratuita (começa com `AIza...`, **39 caracteres** — *não* usar chave `AQ.` do Gemini/AI Studio) com a **Knowledge Graph Search API** ativada em `https://console.cloud.google.com/`.

```json
{
  "mcpServers": {
    "google-knowledge-graph": {
      "command": "npx",
      "args": ["-y", "@houtini/google-knowledge-graph-mcp"],
      "env": {
        "GOOGLE_KNOWLEDGE_GRAPH_API_KEY": "AIza..."
      }
    }
  }
}
```
*(Ou apontando localmente para `node` + `e:\\Clientes\\Neil Patel\\Clientes\\Magalu\\Dados Estruturados\\26-11\\framework\\vendor\\google-knowledge-graph-mcp\\dist\\index.js` após `npm install && npm run build`).*
