# Relatório de andamento — produção dos artigos

A publicação urbana local `774b3e16d2a24e6c8f4dbaa00e31033f` substitui as estatísticas anteriores do SAEB para o Artigo 3. Dos 54 insumos, mudaram apenas os dois agregados do SAEB de 2007 e 2009. Na Gold, só mudou `fato_saeb.parquet`. Os 19 controles passaram. Os 190 resumos, 62 comparações, 54 pares e 54 decomposições foram recalculados. As proficiências urbanas de 2019 e 2023 coincidem integralmente com as da planilha do IDEB a duas casas.

## Situação

Os três manuscritos estão redigidos em LaTeX e acompanhados de matrizes de
evidências, protocolo bibliográfico e auditorias. A execução de dados e a
análise descritiva do Artigo 3 foram concluídas localmente. **Os manuscritos
continuam sendo rascunhos; ainda não estão prontos para publicação/submissão.**

## Revisão interna de 20/12/2026

As taxas de aprovação de GO e DF nos Anos Finais aparecem em ordem inversa em 2007 e 2009. As proficiências aparecem invertidas em 2007. Mantivemos as associações originais de cada publicação. A [nota da revisão](REVISAO_INTERNA.md) detalha os testes atuais. Os números da instalação limpa e do TCC abaixo identificam as respectivas versões históricas.

## Evidências e análises

- Pipeline do TCC no commit `87dfd0b`: 54/54 insumos Raw verificados por
  SHA-256; 35 etapas do comando `full` (36 etapas registradas com o preflight);
  19/19 controles de dados aprovados.
- Execução Gold: `0ceb844df9e64a3e90d3584b09bff712`; validação standalone
  aprovada; 48 Parquets Bronze,
  5 Silver e 10 Gold; 5.130 observações históricas em quatro fatos e 759.140
  registros PND mantidos em fato separado.
- Suíte executada novamente: 181 testes aprovados em Windows/Python 3.12.10;
  `pip check` sem dependências quebradas. Os 228 subtestes continuam
  reportados separadamente.
- Artigo 3: script versionado gerou 190 resumos anuais para TDI, IDEB, SAEB e
  Rendimento. Os valores da TDI conferem com o TCC após arredondamento.
- A comparação SAEB 2023 foi reexecutada: 0/108 correspondências a duas casas
  decimais; erro absoluto médio de 1,3897 pontos.
- Os três manuscritos e as evidências permanecem vinculados a uma execução
  local; não houve reprodução por grupo externo.

## Revisão de 19 e 20/12/2026

- A [busca bibliográfica](../PROTOCOLO_BIBLIOGRAFICO.md) registra 51 consultas em duas bases, 228 ocorrências e 217 identificadores distintos. Cinco trabalhos foram incorporados, quatro já estavam citados e 208 foram excluídos. As três bibliografias compiladas totalizam 32 obras distintas, com versão, passagens pertinentes e limites registrados nas matrizes. O DOI impresso de Barros et al. não resolveu na consulta; o manuscrito oferece o endereço da SBC.
- A [auditoria técnica](auditoria_tecnica.md) localiza as regras de ingestão e transformação por indicador no commit científico. O reteste das nove edições do SAEB conferiu os 972 registros Silver com as fontes Bronze. O [registro da instalação limpa](../../portfolio-pipeline-dados-educacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md) identifica a execução integral no Windows e os 181 testes.
- O script do Artigo 3 agora verifica as 27 siglas. A Gold urbana forneceu os 190 registros do CSV. Conferiram-se os 122 números das três tabelas e, a partir da Silver reprocessada, os 36 resumos do SAEB. Passaram os três testes do script e os treze [testes de consistência](test_consistencia.py). [Auditoria estatística](auditoria_estatistica.md).
- A [auditoria de sobreposição](auditoria_sobreposicao.md) compara perguntas, tabelas e conclusões com o TCC e entre artigos. No corpo dos manuscritos frente ao TCC, o maior trecho literal observado tem dez tokens e corresponde ao nome do Inep.
- Os Artigos 1 e 2 têm 14 páginas cada e o Artigo 3 tem 15. O Artigo 1 exemplifica a junção na página 8 e a conferência das proficiências na página 9. O Artigo 2 mostra a validação na página 7 e compara os controles na página 10. O Artigo 3 apresenta o cálculo das variações na página 6 e a decomposição numérica do IDEB do Espírito Santo na página 11. As verificações de estrutura, bibliografia e renderização estão na [auditoria editorial](auditoria_abnt.md).

## Resultados acrescentados aos manuscritos

- O Artigo 1 compara 972 proficiências do SAEB e do IDEB, reconstrói a origem de uma medida e localiza as divergências do SAEB. Das 108 reconstruções escolares, 104 excederam o valor oficial.
- O Artigo 2 apresenta 324 ensaios com cópias da Silver. O confronto com a referência detectou 108 alterações que preservaram a estrutura. Quando a referência em memória recebeu a mesma mudança, os dois controles aceitaram os 36 casos. O novo confronto direto com a Raw rejeitou esses 36 casos e outras 108 alterações coordenadas. O ensaio de publicação preservou os dez arquivos Gold e o manifesto.
- Entre 2019 e 2023, o IDEB subiu e Matemática caiu em 29 combinações de UF e etapa (13 nos Anos Iniciais e 16 nos Finais), distribuídas por 18 UFs. O rendimento aumentou nas 29 e compensou a queda da nota conjunta em 24. Com queda superior a um ponto, restam 23 casos, todos com queda da nota conjunta. Ao incluir as escolas rurais no SAEB, a seleção por sinal cai para 25 casos, dos quais 23 tiveram queda da nota conjunta.

O [roteiro para reproduzir os cálculos e figuras](REPRODUZIR_ANALISES.md) identifica quais arquivos constam do portfólio e quais dependem dos dados do pipeline.

## Dependências externas

A avaliação metodológica e a execução do aplicativo por pessoa independente continuam abertas. Milton Rafael de Souza Garcia confirmou a autoria individual dos três artigos. A aplicação do modelo de submissão depende da escolha do destino editorial pelo autor. O endereço institucional do TCC e eventual DOI do projeto permanecem sem confirmação. A [lista de pendências](../PENDENCIAS.md) conserva esses itens.

## Arquivos e dados

Os manuscritos, scripts e relatórios estão neste repositório. Raw e Gold
foram baixados/gerados no repositório do pipeline do TCC e não são
versionados junto aos artigos. O Artigo 2 distingue a revisão original do [reforço dos validadores](reforco_saeb.patch) implementado posteriormente no código local. Não houve alteração da versão distribuída do aplicativo.

Não criar commit, release, DOI, registro Zenodo ou submissão sem autorização.
