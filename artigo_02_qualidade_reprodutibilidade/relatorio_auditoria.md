# Auditoria técnica preliminar — Artigo 2

## Evidências

- O comando `python3.12 src/pipeline.py --list` confirma 35 etapas no fluxo
  `full`: 12 Bronze, 10 Silver e 13 Gold.
- README, relatório pós-banca e TCC registram 181 testes aprovados e
  distinguem testes de software dos validadores sobre arquivos reais.
- A documentação reporta quatro execuções e igualdade SHA-256 de 63 Parquets;
  os registros históricos não foram reexecutados nesta branch.
- A contagem vigente é 181 testes aprovados, confirmada pelo autor e pelos
  documentos finais; os 228 subtestes são registrados separadamente. A
  contagem preliminar de 178 foi supersedida.

## Execução local

`python3.12 -m pytest -q` não iniciou: `pytest` não está instalado.
`python3.12 -m unittest discover -s tests -v` encontrou módulos com testes
executáveis, mas encerrou com 10 erros de importação por dependências ausentes
(incluindo `pandas` e `openpyxl`). O resultado não é aprovação nem reprovação
funcional da suíte completa.

## Conclusão e pendências

O registro final da suíte referencia o commit `4d1519e`. A suíte completa não
foi reexecutada nesta branch por dependências ausentes. Não afirmar
reprodutibilidade independente,
identidade entre sistemas operacionais ou correção semântica global.
