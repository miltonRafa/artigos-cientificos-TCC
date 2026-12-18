# Relatório de andamento — produção dos artigos

## Situação

Os três manuscritos estão redigidos em LaTeX e acompanhados de matrizes de
evidências, protocolo bibliográfico e auditorias. A execução de dados e a
análise descritiva do Artigo 3 foram concluídas localmente. **Os manuscritos
continuam sendo rascunhos; ainda não estão prontos para publicação/submissão.**

## Evidências e análises

- Pipeline do TCC no commit `87dfd0b`: 54/54 insumos Raw verificados por
  SHA-256; 35 etapas do comando `full` (36 etapas registradas com o preflight);
  19/19 controles de dados aprovados.
- Execução Gold: `577eed7d64f54f7a8c858996258c6015`; validação standalone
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

## Produção bibliográfica e limitações

- Foi realizada uma rodada exploratória no OpenAlex, com dez consultas em
  18/12/2026; ela não é revisão sistemática nem busca exaustiva.
- Trabalhos correlatos relevantes foram incorporados; deduplicação exaustiva,
  fichamento integral e conferência das referências herdadas continuam
  pendentes.
- A inspeção direta dos transformadores do Artigo 1 foi seletiva e precisa
  ser completada.
- A revisão visual página a página dos três PDFs foi concluída e a compilação
  final não registrou avisos de diagramação. Instalação limpa a partir do lock,
  validação editorial ABNT/periódico, revisão de sobreposição e avaliação
  independente por terceiros continuam pendentes.
- Commit científico, release, DOI, endereço institucional do TCC, coautoria e
  periódico/evento dependem de decisão do autor.

## Arquivos e dados

Os manuscritos, scripts e relatórios estão neste repositório. Raw e Gold
foram baixados/gerados no repositório do pipeline do TCC e não são
versionados junto aos artigos. O código-fonte do pipeline não foi alterado;
as saídas de execução permanecem nos diretórios de dados ignorados pelo Git.

Não criar commit, release, DOI, registro Zenodo ou submissão sem autorização.
