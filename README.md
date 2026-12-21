# Produção dos artigos científicos

Este portfólio reúne três estudos derivados do mesmo TCC. Em 19/12/2026 foram atualizados os manuscritos e as matrizes, concluída a busca estruturada no recorte declarado e conferidas as referências, a sobreposição com o TCC e a apresentação dos PDFs. O fechamento para submissão depende da avaliação independente e das decisões do autor e do veículo.

## Artigos

1. `artigo_01_engenharia_de_dados/`: arquitetura, integração e harmonização
   histórica.
2. `artigo_02_qualidade_reprodutibilidade/`: qualidade, proveniência,
   validação e repetibilidade.
3. `artigo_03_indicadores_educacionais/`: análise descritiva dos indicadores
   históricos. A PND 2025 permanece fora desta série.

## Compilação

Na raiz do portfólio, com Python, pdfLaTeX e BibTeX instalados, execute
`python -B auditoria_final/compilar_artigos.py`. O script compila os três
manuscritos em pastas temporárias e grava `Artigo 1.pdf`, `Artigo 2.pdf` e
`Artigo 3.pdf` nas respectivas pastas. Cada manuscrito usa `main.tex`,
`referencias.bib` e o estilo `abntex2-alf.bst` da raiz do repositório.

## Versão revisada em 20/12/2026

| Manuscrito | Questão central | PDF |
|---|---|---|
| Engenharia de dados | Quais regras permitem harmonizar fontes e preservar o grão por edição? | [Artigo 1](artigo_01_engenharia_de_dados/Artigo%201.pdf) |
| Qualidade e reprodutibilidade | Que propriedades os controles realmente testam? | [Artigo 2](artigo_02_qualidade_reprodutibilidade/Artigo%202.pdf) |
| Indicadores educacionais | Como variam as distribuições estaduais dos indicadores de 2007 a 2023? | [Artigo 3](artigo_03_indicadores_educacionais/Artigo%203.pdf) |

Consulte a [revisão científica interna](auditoria_final/REVISAO_INTERNA.md), a [nota sobre o TCC](auditoria_final/NOTA_TCC_E_REVISAO_SAEB.md) e o [inventário de fontes](auditoria_final/fontes_revisao_saeb_20261220.csv). A análise urbana usa o pipeline em [6b7d05a](https://github.com/miltonRafa/PipelineDadosEducacionais/tree/6b7d05ad06860c1d6e15eaa46f09f5a57e8c063b).

O Artigo 2 preserva os ensaios históricos. A publicação urbana local `774b3e16d2a24e6c8f4dbaa00e31033f` substitui as estatísticas anteriores do SAEB para o Artigo 3. Dos 54 insumos, mudaram apenas os dois agregados do SAEB de 2007 e 2009. Na Gold, só mudou `fato_saeb.parquet`. Os 19 controles passaram. Os 190 resumos, 62 comparações, 54 pares e 54 decomposições foram recalculados. As proficiências urbanas de 2019 e 2023 coincidem integralmente com as da planilha do IDEB a duas casas. A PND 2025 fica fora da série escolar. A busca nas duas bases produziu 217 registros distintos por identificador; o protocolo distingue consultas com exportação integral e consultas limitadas por relevância.

O [relatório final](auditoria_final/relatorio_final.md) liga os resultados às evidências. O [checklist](PENDENCIAS.md) identifica as decisões do autor, a reprodução externa e a avaliação metodológica independente que permanecem abertas. O [roteiro para execução externa](auditoria_final/INSTRUCOES_REPRODUCAO_INDEPENDENTE.md) acompanha os manuscritos.

## Verificação local

Na raiz, execute `python -B auditoria_final/test_consistencia.py -v` para conferir os vínculos entre consultas, triagem, fichas, DOI, citações, ensaios e as três tabelas estatísticas. A checagem usa a biblioteca padrão do Python e os arquivos versionáveis. Ela não repete consultas às bases nem avalia o mérito científico das referências.

## Análises e figuras

O [relatório de contribuições](Contribuicoes_dos_3_artigos.pdf) resume os três estudos em uma página. Os artigos incluem nove tabelas e oito figuras. Os fluxogramas explicam a escolha das fontes, a junção das tabelas e a conferência das 972 proficiências no Artigo 1, a rastreabilidade e o bloqueio de uma publicação no Artigo 2 e a comparação entre IDEB e Matemática na mesma UF no Artigo 3. Para conferir os ensaios, gerar as figuras ou repetir o processamento sobre dados locais, consulte o [roteiro dos cálculos](auditoria_final/REPRODUZIR_ANALISES.md).
