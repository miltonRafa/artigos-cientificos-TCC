# Protocolo bibliográfico

## Estado

Em 18/12/2026 foram executadas buscas exploratórias independentes no OpenAlex
para os três artigos. Elas localizaram textos integrais pertinentes e
resultaram em novas citações nos manuscritos, mas não constituem revisão
sistemática nem esgotam as bases planejadas. Os trabalhos herdados do TCC
continuam identificados separadamente.

## Bases e fontes a consultar

Para Engenharia de Dados e reprodutibilidade: ACM Digital Library, IEEE
Xplore, SpringerLink, ScienceDirect, Crossref, OpenAlex e repositórios
institucionais. Para indicadores educacionais: SciELO, ERIC, Google Scholar
como mecanismo de descoberta, Portal de Periódicos CAPES quando autorizado,
INEP, IPEA, IBGE, UNESCO e OCDE. A lista definitiva dependerá de acesso e
pertinência; snippets e resumos não serão usados como substitutos do texto
integral.

## Consultas planejadas

### Artigo 1

- `"data engineering" AND public data AND (integration OR harmonization)`
- `"schema evolution" AND data pipelines AND historical data`
- `educational data pipeline AND Brazil`
- `"open government data" AND integration AND data quality`
- `("medallion architecture" OR layered architecture) AND data pipeline`
- `engenharia de dados AND integração de dados públicos`
- `harmonização histórica AND indicadores educacionais`

### Artigo 2

- `"data provenance" AND automated validation AND data pipeline`
- `"computational reproducibility" AND research software AND data`
- `"data quality dimensions" AND public data AND validation`
- `"research software" AND repeatability AND reproducibility`
- `proveniência AND linhagem de dados AND validação automatizada`
- `reprodutibilidade computacional AND software de pesquisa`
- `qualidade de dados AND completude AND consistência AND dados públicos`

### Artigo 3

- `Brazil educational indicators AND state inequalities AND IDEB`
- `Brazil SAEB learning outcomes AND regional disparities`
- `school flow indicators AND Brazil AND age-grade distortion`
- `educational outcomes Brazil COVID-19 SAEB descriptive`
- `desigualdades educacionais regionais Brasil IDEB SAEB`
- `aprovação abandono escolar Brasil desigualdades estaduais`
- `distorção idade-série Brasil unidades federativas`

## Recorte, idiomas e seleção

O recorte preferencial é 2022–2026, complementado por referências anteriores
fundamentais. Serão pesquisados português e inglês. Entram estudos com texto
integral acessível, metadados confirmáveis e contribuição direta ao problema
do artigo. Saem duplicatas, textos sem versão integral consultável, trabalhos
cujo método/objeto não sustente a afirmação pretendida e registros
bibliográficos não verificáveis.

Cada busca deve registrar data real, plataforma, consulta literal, filtros,
número de resultados visíveis/exportados, duplicatas, textos integrais obtidos
e motivo de inclusão/exclusão. Não se reportarão contagens até que a busca seja
realizada. O desenho será descrito como busca estruturada ou narrativa, não
como revisão sistemática, salvo se forem cumpridos os requisitos
metodológicos correspondentes.

## Conferência e fichamento

Para cada texto integral, registrar autores, título, ano, veículo, volume,
número, páginas/identificador, DOI, URL integral, tipo de estudo, objetivo,
método, resultados, limitações, passagens relevantes e páginas. Conferir
retrações/correções e diferenciar preprint, TCC, tese, artigo revisado por
pares e documento técnico.

## Registro de execução

As consultas abaixo foram executadas no OpenAlex em 18/12/2026, sem filtros
de idioma ou período e ordenadas por relevância. Os totais são o número de
registros retornados pelo índice, não o número de estudos triados ou incluídos;
consultas amplas podem recuperar muitos resultados irrelevantes e duplicatas.

### Consultas exploratórias executadas

| Artigo | Consulta literal | Resultados do índice | Triagem/decisão |
|---|---|---:|---|
| 1 | `educational data warehouse INEP Brazil` | 105 | Barros et al. (2024), texto integral obtido e revisado; incluído. |
| 1 | `historical data harmonization schema evolution integration` | 10.051 | Cheng et al. (2024), texto integral obtido e revisado; incluído como base conceitual. |
| 1 | `dados educacionais INEP integração harmonização` | 959 | Soares et al. (2026), anais integrais obtidos e revisados; incluído como trabalho correlato próximo. |
| 2 | `computational reproducibility research software workflows FAIR` | 69.429 | de Visser et al. (2023), artigo integral consultado; incluído como orientação, não como validação experimental do pipeline. |
| 2 | `data quality pipelines provenance scientific workflows reproducibility` | 19.475 | Resultados adicionais não contabilizados como incluídos; triagem estruturada pendente. |
| 2 | `qualidade dados pipeline proveniência reprodutibilidade` | 126 | Candidato de tese da UFPE identificado, mas texto integral não obtido; não citado. |
| 3 | `Brazil SAEB IDEB regional inequality school indicators` | 145 | Cito e Marôco (2026), texto integral e seções metodológicas/resultados consultados; incluído com ressalvas amostrais. |
| 3 | `Brazil school inequality SAEB IDEB inequality learning regional` | 159 | Ernica et al. (2025), texto integral e seções conceituais/metodológicas/resultados consultados; incluído para delimitar unidade e conceito. |
| 3 | `IDEB SAEB desigualdades educacionais Brasil` | 5.394 | Soares et al. (2026), anais integrais consultados; incluído como plataforma municipal correlata. |
| 3 | `age-grade distortion Brazil education trends school inequalities` | 3.145 | Nenhum novo trabalho foi incluído nesta triagem inicial. |

O artigo de Andrade e Andrade (2026) foi examinado a partir de PDF já
disponível no repositório do TCC; não é contado como resultado independente
do OpenAlex. A dissertação da UFPE permanece excluída enquanto o texto integral
não puder ser obtido. A busca em Crossref encontrou limitação de requisições
HTTP 429 em consultas anteriores, sem contagens aproveitáveis.

| Artigo | Base | Consulta/data | Identificados | Integrais obtidos/revistos | Incluídos nesta etapa | Excluídos e motivo |
|---|---|---|---:|---:|---:|---|
| 1 | OpenAlex | 3 consultas exploratórias, 18/12/2026 | Contagens por consulta acima; não somadas | 3 | 3 | Sem contagem de exclusões deduplicada; triagem adicional pendente |
| 2 | OpenAlex | 3 consultas exploratórias, 18/12/2026 | Contagens por consulta acima; não somadas | 1 | 1 | Tese UFPE sem texto integral; outros resultados ainda não triados |
| 3 | OpenAlex | 4 consultas exploratórias, 18/12/2026 | Contagens por consulta acima; não somadas | 3 | 3 | Andrade e Andrade (2026) é fonte local herdada, não resultado independente; demais resultados não triados |

Não foram exportados conjuntos completos de resultados nem calculadas
duplicatas/exclusões de forma exaustiva. A busca, a conferência de correções,
o fichamento página a página e a avaliação editorial das fontes continuam
pendentes antes da submissão.
