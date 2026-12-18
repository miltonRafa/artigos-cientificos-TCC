# Auditoria técnica preliminar — Artigo 1

## Evidência confirmada nesta branch

- `python3.12 src/pipeline.py --list` lista 35 etapas no `full`, divididas em
  12 Bronze, 10 Silver e 13 Gold.
- A execução completa `577eed7d64f54f7a8c858996258c6015`, no commit
  `87dfd0b`, verificou 54/54 hashes Raw e aprovou 19/19 controles de dados.
  Foram gerados 48 Parquets Bronze, 5 Silver e 10 Gold; a Gold contém 5.130
  linhas históricas em quatro fatos e 759.140 linhas da PND em fato separada.
- `https://github.com/miltonRafa/portfolio-pipeline-dados-educacionais/blob/main/output/pdf/Template_TCC_UEMG_pos_banca_final.pdf` tem 111 páginas segundo
  `pdfinfo`; divergências de contagem em documentos prévios devem ser
  corrigidas antes de citar paginação.
- Inspeção direta no commit `87dfd0b` confirmou a configuração anual de
  colunas para Rendimento, a preservação de arquivo/linha/coluna de origem na
  Silver, transformações SAEB específicas por edição e os esquemas e grãos
  esperados declarados pelo validador Gold. Os exemplos verificados foram
  registrados em `matriz_evidencias.csv`.
- A comparação de SAEB 2023 foi reexecutada: 0/108 médias coincidem a duas
  casas decimais; erro absoluto médio de 1,3897 pontos. A validação Gold
  aprovou schemas, cardinalidades, domínios, grãos e chaves.

## Atualização bibliográfica

Uma busca exploratória independente no OpenAlex, em 18/12/2026, identificou
três trabalhos incorporados à discussão: Barros et al. (2024), Cheng et al.
(2024) e Soares et al. (2026). Os dois primeiros estudos brasileiros de dados
educacionais e a plataforma municipal de Soares et al. restringem alegações
amplas de originalidade. A busca não é exaustiva e a comparação técnica direta
permanece pendente.

## Limites

Não afirmar novidade, superioridade, generalização para outros domínios ou
equivalência de agregados. A inspeção direta do código foi seletiva e não
cobriu todos os transformadores; ainda não houve avaliação por grupo externo
nem comparação binária das saídas com execuções históricas.
