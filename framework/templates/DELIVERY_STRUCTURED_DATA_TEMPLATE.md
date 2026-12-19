# Modelo Padrão de Entrega Única — Dados Estruturados (`<CLIENTE>_DADOS_ESTRUTURADOS.md`)

> Toda auditoria deve consolidar os scripts JSON-LD validados (Schema.org 30.1, 0 erros) em um único documento pronto para entrega ao time de desenvolvimento, seguindo estritamente esta estrutura:

```markdown
# 1. Todas as páginas - informações sobre o site e a marca
Na URL: https://cliente.com.br/ — Breves comentários acerca da implementação da marcação, como ajustes necessários em SSR, <title>, <h1>, remoção de query-input ou substituição do JSON-LD legado.

<script type="application/ld+json">
...
</script>

# 2. Nome da Página / Produto / Serviço / Persona
Na URL: https://cliente.com.br/rota — Breves comentários acerca da implementação da marcação, ajustes de HTML/SEO na rota e substituições de placeholders.

<script type="application/ld+json">
...
</script>
```
