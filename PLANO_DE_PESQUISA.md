# Plano de pesquisa e execução

## Delimitação dos manuscritos

| Artigo | Questão | Unidade de análise | Evidência principal |
|---|---|---|---|
| 1 — Engenharia de Dados | Como um pipeline automatizado integra e harmoniza fontes educacionais heterogêneas sem perder correspondência semântica? | Transformações, contratos, layouts e tabelas analíticas do projeto | Código versionado, manifesto Raw, documentação por camada, modelo dimensional e registros de execução |
| 2 — Qualidade e reprodutibilidade | Que propriedades de qualidade, proveniência e repetibilidade os controles implementados efetivamente avaliam? | Controles, testes de software, validadores de dados, manifestos e execuções | Testes, validadores, hashes, estados e relatórios auditáveis |
| 3 — Indicadores educacionais | Que padrões descritivos de evolução e dispersão territorial aparecem nos indicadores de 2007 a 2023? | Observações agregadas por UF, etapa, indicador e edição | Parquets Gold, analisar_series.py e resultados_descritivos.csv (190 linhas) |

## Contribuições pretendidas

O primeiro artigo descreve decisões verificáveis de integração, tratamento de
mudanças de esquema, preservação da proveniência e escolha de granularidade.
O segundo avalia limites e alcances dos controles e distingue teste de
software, validação de dados, identidade binária e correção semântica. O
terceiro apresenta uma análise descritiva independente, sem inferência causal
nem equivalência indevida entre médias estaduais e indicadores nacionais.

Essas contribuições são hipóteses de trabalho, não alegações de originalidade.
A pertinência e a independência de cada artigo devem ser confirmadas após a
busca bibliográfica e a matriz de sobreposição.

## Método e sequência

1. Inventariar o TCC definitivo, código, documentos oficiais, registros de
   execução e saídas disponíveis.
2. Conferir cada afirmação quantitativa com sua fonte e registrar divergências.
3. Executar buscas em português e inglês separadas por artigo; localizar e ler
   o texto integral antes de citar.
4. Fichar referências e construir matrizes bibliográficas e de trabalhos
   correlatos.
5. Delimitar o desenho de cada estudo, as métricas e as ameaças à validade.
6. Reexecutar as análises que dependem de arquivos de dados disponíveis; criar
   scripts versionados para novas estatísticas, sem alterar o pipeline.
7. Desenvolver e revisar os manuscritos individualmente.
8. Auditar referências, evidências técnicas, estatística, método, ABNT,
   integridade e sobreposição.
9. Compilar, inspecionar cada PDF e registrar limitações e pendências.

## Critérios de parada para afirmações

- Não declarar completude de dados além do recorte documentado.
- Não apresentar identidade por hash como prova de correção semântica.
- Não afirmar replicação independente por terceiros.
- Não atribuir causalidade a comparações descritivas.
- Não publicar números cuja fonte, versão, unidade e escopo não estejam
  identificados.
- Não recomendar submissão enquanto houver pendências científicas críticas ou
  altas.

## Limitações de execução já identificadas

No repositório local do pipeline do TCC, a suíte
`python -m unittest discover -s tests -v` passou com 181 testes no commit
`87dfd0b`, usando Python 3.12.10 em Windows. O `requirements.lock` existe para
esse ambiente. A instalação limpa do lock foi concluída no Windows 11/
CPython 3.12.10; a suíte de 181 testes passou no mesmo venv e `pip check`
não encontrou dependências quebradas. A listagem local confirma 35 etapas no
comando `full`. Em 18/12/2026, os 54
insumos Raw foram obtidos e verificados, o pipeline completo aprovou os
controles registrados e a Gold foi publicada. As estatísticas da série
2007--2023 foram recalculadas e estão registradas em
`artigo_03_indicadores_educacionais/resultados_descritivos.csv`; a reprodução
independente por outra pessoa continua pendente.
