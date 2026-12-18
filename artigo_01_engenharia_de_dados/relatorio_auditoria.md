# Auditoria técnica preliminar — Artigo 1

## Evidência confirmada nesta branch

- `python3.12 src/pipeline.py --list` lista 35 etapas no `full`, divididas em
  12 Bronze, 10 Silver e 13 Gold.
- `https://github.com/miltonRafa/portfolio-pipeline-dados-educacionais/blob/main/output/pdf/Template_TCC_UEMG_pos_banca_final.pdf` tem 111 páginas segundo
  `pdfinfo`; divergências de contagem em documentos prévios devem ser
  corrigidas antes de citar paginação.
- A documentação do repositório reporta 54 insumos, 48/5/10 Parquets por
  camada, 5.130 observações históricas e cinco fatos/cinco dimensões. Esses
  números foram reportados, mas não foram recalculados nesta branch.
- O TCC descreve exemplos de mapeamento de posição de coluna por edição e a
  decisão de preservar o agregado oficial de SAEB 2023. A inspeção dos scripts
  correspondentes ainda precisa ser concluída e ligada à matriz.

## Limites

Não afirmar novidade, superioridade, generalização para outros domínios ou
equivalência de agregados. A busca bibliográfica independente e o fichamento
dos estudos correlatos não foram feitos. O ambiente não contém Raw/Gold para
reexecutar as cardinalidades.
