# Auditoria técnica — Artigo 1

O Artigo 1 agora compara as proficiências do SAEB com as divulgadas no IDEB por UF. Das 972 combinações, 968 coincidem a duas casas após selecionar a localização urbana e as planilhas do portal em 2007 e 2009. A inversão dos dois pares de GO e DF permanece sinalizada. A reconstrução de 2023 reproduz o recorte histórico do TCC e é uma análise complementar.

## Atualização de 19/12/2026

Busca estruturada, matrizes, conferência das citações e compilação foram atualizadas. A instalação limpa consta do relatório técnico do pipeline. A inspeção das 17 módulos de ingestão e transformação está documentada na matriz de evidências. A avaliação por pessoa independente permanece pendente.

## Registro da etapa anterior, 18/12/2026

## Evidência confirmada nesta branch

- `python3.12 src/pipeline.py --list` lista 35 etapas no `full`, divididas em
  12 Bronze, 10 Silver e 13 Gold.
- A execução completa `0ceb844df9e64a3e90d3584b09bff712`, no commit
  `87dfd0b`, verificou 54/54 hashes Raw e aprovou 19/19 controles de dados.
  Foram gerados 48 Parquets Bronze, 5 Silver e 10 Gold; a Gold contém 5.130
  linhas históricas em quatro fatos e 759.140 linhas da PND em fato separada.
- O PDF do TCC citado está fixado no commit `b1a9293a03524440810cf7f0a17f72c9a8ccd3cd`,
  tem 111 páginas e SHA-256 coincidente com a cópia local; as autocitações
  indicam páginas impressas específicas.
- Inspeção direta no commit `87dfd0b` confirmou a configuração anual de
  colunas para Rendimento, a preservação de arquivo/linha/coluna de origem na
  Silver, transformações SAEB específicas por edição e os esquemas e grãos
  esperados declarados pelo validador Gold. Os exemplos verificados foram
  registrados em `matriz_evidencias.csv`.
- A comparação de SAEB 2023 foi reexecutada: 0/108 médias coincidem a duas
  casas decimais; erro absoluto médio de 1,3897 pontos. A validação Gold
  aprovou schemas, cardinalidades, domínios, grãos e chaves.

## Atualização bibliográfica

Uma busca exploratória independente no OpenAlex, em 18/12/2026, foi
complementada por leitura de antecedentes diretos: Wanderley et al. (2021),
Branco et al. (2024), Ilha (2021), Barros et al. (2024), Soares et al. (2026)
e Rodrigues et al. (2026). As autocitações ao TCC agora indicam páginas
impressas; a execução corrente está separada dos resultados registrados no
TCC. O manuscrito limita a contribuição às regras por edição, à preservação do
grão e à execução validada. A busca de 18/12 foi exploratória e
a comparação experimental entre artefatos não foi feita.

## Limites

Não afirmar novidade, superioridade, generalização para outros domínios ou
equivalência de agregados. A inspeção de 19/12 cobriu os módulos citados. A validação do SAEB conferiu os 972 registros Silver nas nove edições e distinguiu a seleção por nome em 2011 da seleção por posição em 2013/2015. Ver [auditoria técnica](../auditoria_final/auditoria_tecnica.md). Não houve avaliação por grupo externo nem comparação binária com arquivos históricos indisponíveis. A busca estruturada de 19/12 tem cobertura delimitada pelo protocolo.

## Análise complementar da versão ampliada

O mapeamento das colunas e a composição das 5.130 observações aparecem em tabelas próprias. As figuras distinguem o caminho da fonte oficial da reconstrução por escolas e mostram as diferenças nas 108 combinações de UF, etapa e disciplina. Os valores oficiais de Minas Gerais de 2011 e 2023 foram localizados nos registros Silver.

Os comandos de reprodução constam do [roteiro de análise](../auditoria_final/REPRODUZIR_ANALISES.md).
