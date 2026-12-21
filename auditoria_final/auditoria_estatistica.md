# Auditoria estatística — reexecução local

As conferências de 19/12 registram a versão anterior. Para os resultados vigentes, consulte a revisão urbana ao final.

**Status: reexecutada localmente.** Os 54 insumos Raw passaram na verificação
SHA-256 e a execução `full` do pipeline, no commit `87dfd0b`, aprovou 19/19
controles de dados. A publicação Gold usada tem o identificador
`0ceb844df9e64a3e90d3584b09bff712`.

O script versionado do Artigo 3 gerou 190 resumos para TDI, IDEB, SAEB e
Rendimento, cada grupo anual cobrindo 27 UFs. Para TDI dos Anos Iniciais,
recalculou média de 27,2963% em 2007 e 9,9444% em 2023, diferença de -17,3519
p.p.; mediana das médias temporais por UF de 18,7118% e amplitude de 23,1353
p.p. (SP 4,8824%; PA 28,0176%). Esses valores confirmam os números do TCC
após arredondamento. O detalhamento está em
`artigo_03_indicadores_educacionais/resultados_descritivos.csv`.

O script de auditoria do pipeline também reproduziu o recálculo de SAEB 2023:
0/108 correspondências a duas casas decimais, com erro absoluto médio de
1,3897 pontos.

IDEB não foi reconstruído por média simples das UFs. SAEB permanece separado
por etapa, disciplina e edição. Não há inferências causais, testes de
significância, ajustes por população ou análise inferencial da janela
pandêmica. A execução não equivale a uma replicação por grupo externo.

## Conferência de 19/12/2026

Uma segunda publicação Gold local, ID `90d5f19ba0a84b5e9d02d23d06bad800`, estava disponível no computador. O manifesto Raw registrado é `c11e5f03c892ed00224c2cf3b1f6eb74193901e68405ad2a089fe37b6b833f96`. A execução de `analisar_series.py --gold-dir <gold/fatos> --output <CSV temporário>` produziu 190 linhas idênticas ao CSV versionado, comparadas nos 13 campos, inclusive empates e valores formatados a oito casas. Preservou-se a atribuição da publicação original no manuscrito.

O validador passou a exigir o conjunto exato das 27 siglas federativas. O teste inclui a substituição do DF por BR mantendo 27 rótulos distintos. Os três testes passaram. Na tabela do Artigo 3, as 14 linhas foram relacionadas por indicador, etapa e subgrupo às edições de 2007 e 2023. As duas médias, a variação calculada antes do arredondamento e os dois extremos de 2023 conferem nos 70 valores apresentados. O cotejo continua sendo local.

### Recortes intermediários dos Anos Iniciais

As médias e amplitudes foram extraídas de `resultados_descritivos.csv`, sempre com 27 UFs. Para cada linha, arredondou-se apenas o resultado final.

| Ano | Média SAEB Matemática | Média IDEB | Média TDI (%) | Amplitude TDI (p.p.) |
|---|---:|---:|---:|---:|
| 2007 | 183,48 | 3,86 | 27,30 | 39,90 |
| 2019 | 216,67 | 5,52 | 14,30 | 19,10 |
| 2021 | 205,00 | 5,37 | 10,19 | 14,40 |
| 2023 | 213,21 | 5,59 | 9,94 | 16,20 |

A amplitude da TDI aumentou 1,80 ponto percentual entre 2021 e 2023, enquanto a média caiu. Na comparação de 2023 com 2019, a média do IDEB superou o valor anterior e a de Matemática do SAEB permaneceu abaixo dele. A comparação não identifica efeitos da pandemia.

O reteste do SAEB a partir da Raw gerou 972 observações Silver. Agrupando-as por ano, etapa e disciplina, foram recuperados os 36 resumos correspondentes no CSV do Artigo 3. Em todos os grupos coincidiram média, mediana, mínimo, máximo, amplitude e as listas de UFs nos dois extremos. As comparações numéricas respeitaram a precisão de oito casas do CSV. Os resultados vêm das mesmas fontes do projeto.

## Revisão de 20/12/2026 após a conferência da localização

A publicação urbana local `774b3e16d2a24e6c8f4dbaa00e31033f` substitui as estatísticas anteriores do SAEB para o Artigo 3. Dos 54 insumos, mudaram apenas os dois agregados do SAEB de 2007 e 2009. Na Gold, só mudou `fato_saeb.parquet`. Os 19 controles passaram. Os 190 resumos, 62 comparações, 54 pares e 54 decomposições foram recalculados. As proficiências urbanas de 2019 e 2023 coincidem integralmente com as da planilha do IDEB a duas casas.

Em `analisar_pares.py` a publicação `774b3e16` forneceu os quatro arquivos de fatos após validação de seus hashes e reprodução dos 190 resumos. A Tabela 2 tem oito linhas com média da diferença, mediana da diferença e três contagens, somando 40 números. Com os 70 da Tabela 1, são 110 números verificados por `test_consistencia.py`. A AIQ é a diferença entre quartis interpolados. A série inclui 34 distribuições de TDI e 62 comparações de intervalos entre todas as medidas, incluindo análises de sensibilidade.

A janela 2007–2023 indica queda da TDI nas duas etapas nas 27 UFs. Ao deslocar o início para 2010, a contagem nos Anos Finais passa a 26. A comparação de 2013 com 2023 mantém queda em Matemática em três UFs nos Anos Finais. Os 54 pares de UF e etapa na Figura 3 provêm de `mudancas_uf.csv`. A escolha dos intervalos adicionais e do corte de um ponto em Matemática ocorreu após examinar os dados.

## Decomposição de 2019 a 2023

Em 20/12/2026 foi verificado o SHA-256 `ee173836cadb7d2cc8ac6cf8fc10b77aa70bb7191ca94169089b9e0d9b8c0bc4` de `raw/ideb/divulgacao_regioes_ufs_ideb.xlsx` contra a publicação `774b3e16`. Usaram-se as abas UF e Regiões (AI) e UF e Regiões (AF), rede Pública (4). Na primeira aba, a linha 10 contém duas colunas rotuladas VL_INDICADOR_REND_2023. A linha 7 diferencia os blocos de 2023 e 2025. A leitura exige que o ano do bloco e o do campo coincidam. A análise não incorpora 2025.

Os 108 índices conferem com a Gold e com o produto N × P a uma casa. Para cada uma das 54 combinações de UF e etapa, a variação da nota multiplicada pelo rendimento médio nos dois anos e a variação do rendimento multiplicada pela nota média recompõem a diferença dos produtos antes do arredondamento. A identidade aritmética usa os componentes publicados pelo Inep. Não houve reestimação de notas a partir de microdados.

A Tabela 3 acrescenta 12 valores aos 110 anteriores. Entre 2019 e 2023, o IDEB subiu e Matemática caiu em 29 combinações de UF e etapa (13 nos Anos Iniciais e 16 nos Finais), distribuídas por 18 UFs. O rendimento aumentou nas 29 e compensou a queda da nota conjunta em 24. Com queda superior a um ponto, restam 23 casos, todos com queda da nota conjunta. Ao incluir as escolas rurais no SAEB, a seleção por sinal cai para 25 casos, dos quais 23 tiveram queda da nota conjunta.
