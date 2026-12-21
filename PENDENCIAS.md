# Pendências científicas e editoriais

- [x] Conferir a regra territorial e a edição do SAEB, revisar os três manuscritos e confrontar os 972 valores com as proficiências do IDEB.

- [x] Verificar GO e DF em duas divulgações do IDEB e nos dados de rendimento. Registrar a sensibilidade das trajetórias e preservar os valores publicados.
- [x] Executar a revisão metodológica interna, recompilar os PDFs e atualizar o inventário. A [nota de conferência](auditoria_final/REVISAO_INTERNA.md) especifica o alcance.
- [x] Preparar o [pacote Windows](https://github.com/miltonRafa/PipelineDadosEducacionais/blob/80ab6ad182bc736879d6b2fb4f1066e496aa36d8/docs/release_v1.3.0.md), testar a migração em cópia e comparar os 63 Parquets.

## Histórico das verificações e dependências externas

- [x] Executar uma rodada exploratória independente no OpenAlex e registrar as
      consultas e fontes selecionadas em `PROTOCOLO_BIBLIOGRAFICO.md`.
- [x] Concluir a busca estruturada, a deduplicação, o fichamento das obras citadas e a conferência bibliográfica no recorte definido. Consultar `PROTOCOLO_BIBLIOGRAFICO.md`, as fichas nas matrizes e `auditoria_final/triagem_bibliografica.csv`.
- [x] Completar as matrizes bibliográficas e de trabalhos correlatos dos três manuscritos; páginas, seções ou tabelas identificam as passagens pertinentes.
- [x] Executar `python -m unittest discover -s tests -v` no repositório do
      pipeline do TCC, commit `87dfd0b`, Python 3.12.10/Windows: 181 testes
      aprovados. Os 228 subtestes continuam reportados separadamente.
- [ ] Solicitar que uma pessoa não envolvida execute o app da Microsoft Store
      em outro computador, guarde os relatórios `full` e `validate-gold` e
      registre o resultado conforme
      `auditoria_final/INSTRUCOES_REPRODUCAO_INDEPENDENTE.md`.
- [x] Instalar `requirements.lock` em venv limpo no Windows 11/CPython 3.12.10
      x64; registro em `../portfolio-pipeline-dados-educacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md`.
- [x] Executar `python src/pipeline.py full` no venv limpo, commit científico
      `87dfd0bd7fc33de6751ae29f0f2d8b0a29726c40`: 35 etapas de processamento,
      Raw íntegra e 19/19 controles aprovados. Registro em
      `../portfolio-pipeline-dados-educacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md`.
- [x] Executar a suíte automatizada também no venv limpo: 181 testes aprovados
      em 9,954 s; registro em
      `../portfolio-pipeline-dados-educacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md`.
- [x] Obter e verificar 54/54 insumos Raw; executar o pipeline `full` no
      commit `87dfd0b` (35 etapas e 19/19 controles aprovados).
- [x] Reexecutar as estatísticas do Artigo 3 com script versionado e registrar
      os resumos em `resultados_descritivos.csv`.
- [x] Conferir os 122 valores das três tabelas do Artigo 3, as figuras e os recortes intermediários. Reexecutar as verificações de Bronze e Silver do SAEB nas nove edições.
- [x] Conferir as estatísticas de TDI com o TCC após arredondamento e vincular
      a nova execução ao manifesto Raw e à publicação Gold.
- [x] Conferir no Artigo 3 as autocitações ao TCC com páginas específicas,
      verificar a fidelidade das fontes usadas e remover do BibTeX as
      entradas não citadas (Dias et al. e Leal), mantendo a triagem documentada.
- [x] Completar as autocitações do Artigo 1 com páginas específicas do TCC e
      conferir a fidelidade das afirmações citadas, separando os resultados da
      execução atual dos resultados registrados na revisão pós-banca.
- [x] Ler e avaliar as referências candidatas diretas do Artigo 1; incluir
      Wanderley et al. (2021), Branco et al. (2024), Ilha (2021) e Rodrigues
      et al. (2026) com páginas e limitações; registrar as candidatas excluídas.
- [x] Executar as consultas dos Artigos 1–3 no recorte registrado e triar os resultados exportados. Limites de cobertura e de ranking estão explícitos no protocolo.
- [ ] Avaliação científica e metodológica dos artigos e da seleção bibliográfica por pessoa externa.
- [x] Ampliar os métodos, resultados e discussões dos três artigos. Documentar a reconstrução do SAEB, os 324 ensaios em cópias, os pareamentos por UF e os [procedimentos de reprodução](auditoria_final/REPRODUZIR_ANALISES.md).
- [x] Implementar e testar a conferência direta do SAEB com a Raw, verificar o bloqueio em ambiente isolado e documentar a comparação antes e depois na Tabela 3 do Artigo 2.
- [x] Compilar os três manuscritos com as ferramentas LaTeX disponíveis.
- [x] Configurar as citações autor-data em caixa mista e compilar usando o estilo
      ABNT versionado no repositório.
- [x] Revisar visualmente os PDFs e resolver os avisos e problemas de
      formatação que permanecerem.
- [x] Confirmar as edições consultadas das normas de referências, citações e
      apresentação: NBR 6023:2025, NBR 10520:2023 e NBR 14724:2024 (versão
      corrigida em 2025).
- [x] Conferir a estrutura, resumos, citações, referências, tabelas e PDFs dos três artigos. Ver `auditoria_final/auditoria_abnt.md`.
- [ ] Aplicar as instruções específicas do periódico/evento depois que o autor definir o destino editorial.
- [x] Conferir as 38 entradas citadas (32 obras), as versões, os localizadores e os DOI informados. Busca de avisos documentada em `auditoria_final/auditoria_bibliografica.md`.
- [x] Comparar perguntas, tabelas, conclusões e sobreposição literal entre os três artigos e o TCC. Ver `auditoria_final/auditoria_sobreposicao.md`.

## Versões identificadas e marcadores que dependem do autor

- Revisão das fontes dos artigos e dos experimentos em [6b7d05a](https://github.com/miltonRafa/PipelineDadosEducacionais/tree/6b7d05ad06860c1d6e15eaa46f09f5a57e8c063b). Aplicativo [1.3.0](https://github.com/miltonRafa/PipelineDadosEducacionais/tree/80ab6ad182bc736879d6b2fb4f1066e496aa36d8) preparado para a loja, sem submissão nesta revisão.
- Referência histórica da arquitetura e da primeira rodada de ensaios: `87dfd0bd7fc33de6751ae29f0f2d8b0a29726c40`
- Release histórica do aplicativo: `v1.2.5` (tag no commit `76fe0ff`; anterior ao commit científico analisado)
- PDF do TCC citado nos três artigos: versão do commit
  `b1a9293a03524440810cf7f0a17f72c9a8ccd3cd`, último commit que alterou o
  arquivo.
- DOI do projeto, caso seja atribuído: [PENDENTE]
- Endereço institucional do TCC na UEMG: [PENDENTE]
- [x] Autoria individual dos três artigos confirmada por Milton Rafael de Souza Garcia.
- Periódico ou evento de submissão: [PENDENTE]

## Restrições observadas

- Não criar commit, release, DOI, registro Zenodo ou submissão sem autorização.
- Não incluir orientador como coautor sem decisão humana.
- Não chamar os manuscritos de prontos para publicação enquanto pendências
  científicas relevantes permanecerem.
