# Pendências científicas e editoriais

## Bloqueios para versão de submissão

- [x] Executar uma rodada exploratória independente no OpenAlex e registrar as
      consultas e fontes selecionadas em `PROTOCOLO_BIBLIOGRAFICO.md`.
- [ ] Completar a busca estruturada, deduplicação, fichamento integral e
      conferência bibliográfica antes de qualquer submissão.
- [ ] Completar as matrizes bibliográficas e de trabalhos correlatos com
      metadados e páginas verificadas.
- [x] Executar `python -m unittest discover -s tests -v` no repositório do
      pipeline do TCC, commit `87dfd0b`, Python 3.12.10/Windows: 181 testes
      aprovados. Os 228 subtestes continuam reportados separadamente.
- [ ] Solicitar que uma pessoa não envolvida execute o app da Microsoft Store
      em outro computador, guarde os relatórios `full` e `validate-gold` e
      registre o resultado conforme
      `auditoria_final/INSTRUCOES_REPRODUCAO_INDEPENDENTE.md`.
- [ ] Repetir a instalação a partir do `requirements.lock` em ambiente limpo e
      registrar a execução vinculada a um commit científico definitivo.
- [x] Obter e verificar 54/54 insumos Raw; executar o pipeline `full` no
      commit `87dfd0b` (35 etapas e 19/19 controles aprovados).
- [x] Reexecutar as estatísticas do Artigo 3 com script versionado e registrar
      os resumos em `resultados_descritivos.csv`.
- [x] Conferir as estatísticas de TDI com o TCC após arredondamento e vincular
      a nova execução ao manifesto Raw e à publicação Gold.
- [x] Compilar os três manuscritos com as ferramentas LaTeX disponíveis.
- [x] Revisar visualmente os PDFs e resolver os avisos e problemas de
      formatação que permanecerem.
- [ ] Verificar versões vigentes das normas ABNT aplicáveis e os requisitos
      editoriais do periódico/evento escolhido.
- [ ] Conferir cada citação e cada referência, inclusive retratações, DOI e
      acesso integral.
- [ ] Revisar independência das contribuições e sobreposição textual com o TCC.

## Marcadores que dependem do autor

- Commit científico de referência: [PENDENTE]
- Release científica: [PENDENTE]
- DOI do projeto, caso seja atribuído: [PENDENTE]
- Endereço institucional do TCC na UEMG: [PENDENTE]
- Definição de coautoria: [PENDENTE]
- Periódico ou evento de submissão: [PENDENTE]

## Restrições observadas

- Não criar commit, release, DOI, registro Zenodo ou submissão sem autorização.
- Não incluir orientador como coautor sem decisão humana.
- Não chamar os manuscritos de prontos para publicação enquanto pendências
  científicas relevantes permanecerem.
