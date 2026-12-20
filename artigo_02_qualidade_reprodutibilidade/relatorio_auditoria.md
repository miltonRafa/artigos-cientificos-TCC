# Auditoria técnica — Artigo 2

## Atualização de 19/12/2026

Busca estruturada, matrizes, conferência das citações e compilação foram atualizadas. A instalação limpa consta do relatório técnico do pipeline. A comparação com o caso Flash-X explicita o papel do registro de dependências. A avaliação por pessoa independente permanece pendente.

## Registro da etapa anterior, 18/12/2026

## Evidências

- O comando `python3.12 src/pipeline.py --list` confirma 35 etapas no fluxo
  `full`: 12 Bronze, 10 Silver e 13 Gold.
- README, relatório pós-banca e TCC registram 181 testes aprovados e
  distinguem testes de software dos validadores sobre arquivos reais.
- O pipeline completo foi reexecutado no commit `87dfd0b`, Windows/Python
  3.12.10: 54/54 arquivos Raw passaram na verificação SHA-256, 36 etapas
  (incluindo o preflight Raw) foram registradas e 19/19 controles de dados
  foram aprovados. Foram gerados 48 Bronze, 5 Silver e 10 Gold Parquets.
- A publicação Gold local tem identificador `0ceb844df9e64a3e90d3584b09bff712`.
  Os hashes dos Parquets históricos não estavam disponíveis para comparação
  binária com a nova execução.
- A contagem vigente é 181 testes aprovados, confirmada pelo autor e pelos
  documentos finais; os 228 subtestes são registrados separadamente. A
  contagem preliminar de 178 foi supersedida.

## Execução local

No repositório do pipeline do TCC, commit `87dfd0b`, Windows e Python
3.12.10, `python -m unittest discover -s tests -v` concluiu com **181 testes
aprovados**. O comando `python -m pip check` também não encontrou dependências
quebradas. A instalação limpa do lock e a suíte também foram executadas em Windows;
esta execução local não constitui teste em Linux nem reprodução por terceiros. Os 228 subtestes continuam sendo
reportados separadamente nos documentos do projeto.

## Conclusão e pendências

Uma rodada exploratória independente no OpenAlex incluiu de Visser et al.
(2023), cuja recomendação FAIR para workflows agora contextualiza a avaliação.
Não afirmar reprodução por terceiros, identidade binária com as execuções
históricas, equivalência entre sistemas operacionais ou correção semântica
global. A instalação limpa foi validada. Em 19/12 a busca estruturada incorporou os estudos sobre restrições SHACL em Curitiba, linhagem no projeto Céos e ambiente do Flash-X. A referência do artigo sobre fluxos FAIR passou a incluir Anna Niehues. A tabela identifica a fonte dos controles. A execução por terceiro permanece aberta.
