# Leitura crítica das referências

Em 19/12, as decisões sobre candidatos, a versão publicada de Cito e a conferência de páginas foram consolidadas no [diário](DIARIO_LEITURA_INTEGRAL.md) e na [auditoria bibliográfica](auditoria_bibliografica.md). A seção final reúne as verificações posteriores à etapa exploratória.

## Registro de 18/12/2026

Esta rodada não concluiu a leitura de toda a bibliografia. Extração de texto,
download e abertura de PDF não equivalem a leitura. Os textos extraídos em
`textos_referencias/` são auxiliares; a paginação válida é a do PDF original.
O inventário registra hashes para evitar contar cópias repetidas como novas fontes.

## Leituras textuais realizadas nesta rodada

| Fonte | Cobertura textual | Evidência e limite |
|---|---|---|
| INEP, Nota Técnica do Ideb | PDF completo, 4 páginas | p. 1: combinação de desempenho e aprovação; pp. 2–4: produto, normalização e rendimento. Não sustenta reconstrução do IDEB nacional pela média das UFs. |
| INEP, Taxas de rendimento escolar | PDF completo, 8 páginas, incluindo capas | pp. 3–5: situações finais e denominador APR+REP+ABA; p. 6: taxa de não resposta e tratamento de transferidos; p. 7: consulta e atualização dos relatórios. Somar taxas em 100% não prova completude: SIR fica fora do denominador dessas taxas. |
| Soares et al., Panorama Educacional Brasileiro | Texto completo, pp. 299–307 | pp. 302–303: harmonização temporal/espacial, chave municipal IBGE e R/Shiny; p. 303: indicadores do Censo Escolar ainda em incorporação; p. 304: validação interna relatada; p. 305: séries históricas e comparações municipais. Não permite afirmar ausência de análise temporal nem validação independente. Figura da interface ainda exige inspeção visual. |
| Andrade e Andrade, desigualdades rural/urbano | Texto completo, pp. 17–32 | pp. 23–24: 783 escolas públicas do RN, 545 urbanas e 238 rurais, 5º ano, SAEB 2023; p. 25: diferenças de 12,48 e 12,96 pontos; pp. 30–31: limites descritivos e ausência de identificação causal. Figuras precisam de inspeção visual antes de validar afirmações sobre a distribuição inteira. |
| INEP, Dicionário de Indicadores Educacionais | PDF integral, 29 páginas, leitura concluída | p. 17 define distorção idade-série por idade adequada e matrícula na série. Documento de 2004: definição histórica, não prova de que regra e série atual permanecem idênticas. p. 19 distingue rendimento de fluxo/coorte; pp. 23–24 definem gasto por aluno; fórmulas e limites estão no fichamento detalhado. |
| Branco et al., Ecoedu.PB | PDF integral, 20 páginas | Integração ETL/modelagem e 17 painéis; comparação intra e interestadual; antecedente relevante para Artigo 1, sem avaliação causal. |
| Wanderley et al., BI no Acre (RTTC) | Artigo integral, 19 páginas, lido no portal do periódico | ETL a partir de fontes IBGE/INEP/SIOPE, modelo relacional e painéis municipais; a amostra cobre 2013–2019 e há avaliação de usabilidade com 20 respondentes. Limita dados imprecisos e séries curtas. Antecedente direto, sem harmonização histórica nacional por edição. |
| Sousa, AutoMicroETL | PDF integral, 28 páginas | Um caso ENEM 2023. A expansão para RAIS/CAGED/PNAD é proposta, não experimento. O código impresso não demonstra detecção remota robusta de novas versões. |
| Ilha, Data Warehouse com indicadores do INEP | Dissertação institucional integral, 157 páginas | Estudo aplicado com gestores municipais de Santa Maria/RS; cria DW e painéis com indicadores do INEP. Citada em lugar do preprint SciELO, cujo registro informa que não foi submetido para publicação. |
| Rodrigues et al., DataIF | TCC integral, 18 páginas | Integra microdados da Plataforma Nilo Peçanha com ETL, orquestração, camadas e registros de execução. Validação funcional restrita; curadoria semântica e avaliação de usuários continuam pendentes. |
| Barros et al., workflow de dados públicos | PDF integral, 10 páginas | Censo Escolar harmonizado 2010–2021; remoção/combinação de variáveis documentadas, metadados, proveniência e versionamento. Não alegar ausência dessas práticas. |
| de Visser et al., FAIR workflows | PDF integral, 13 páginas | Dez recomendações para workflows; guia, não avaliação do pipeline. Distingue FAIR de dados e FAIR4RS. |
| Barker et al., FAIR4RS | PDF integral, 6 páginas | Princípios para software de pesquisa; identificadores, metadados, versões, licença, proveniência e reúso. Princípios aspiracionais; não são avaliação de conformidade do pipeline. DOI 10.1038/s41597-022-01710-x. |
| W3C, PROV-DM | Recomendação integral; texto extraído com 4116 linhas | Define proveniência como registro de entidades, atividades e agentes envolvidos na produção, influência ou entrega de algo; estrutura relações entre entidades, atividades e agentes. Modelo conceitual genérico, não evidência de implementação formal no pipeline. URL oficial: https://www.w3.org/TR/prov-dm/. |
| Plesser, terminologia de reprodutibilidade | PDF integral, 4 páginas | Compara terminologia de metrologia, ACM, computação e Goodman et al.; confirma que os termos não são uniformes entre comunidades. Usado para justificar definições operacionais explícitas, sem alegar consenso único. DOI 10.3389/fninf.2017.00076. |
| Wang e Strong, qualidade dos dados | PDF integral, 30 páginas | Estudo com duas pesquisas e duas fases de ordenação; organiza atributos percebidos por consumidores em dimensões intrínsecas, contextuais, representacionais e de acessibilidade. Completude é contextual. Rastreabilidade aparece como atributo preliminar e não integra a taxonomia refinada; a estrutura não deve ser tratada como universal. DOI 10.1080/07421222.1996.11518099. |
| Wilson et al., software científico | PDF integral, 7 páginas | Recomenda automação, controle de versão, asserções e testes unitários, de integração e regressão. Orientação geral de boas práticas; não valida este pipeline nem as regras substantivas sobre os indicadores. DOI 10.1371/journal.pbio.1001745. |
| Garcia, TCC do caso | Páginas pertinentes lidas; PDF de 111 páginas no commit `b1a9293`, com SHA-256 coincidente com a cópia local | pp. 53–54 distinguem testes e validadores e descrevem execução; pp. 60–61 registram evidências e contagens da revisão pós-banca; pp. 106–107 detalham os controles por camada. Fonte primária do caso; valores daquela revisão são identificados separadamente dos resultados reexecutados para o artigo. |
| Cheng et al., harmonização | PDF integral, 14 páginas | Define harmonização semântica/estrutural e riscos de perda; comentário metodológico, não validação do nosso conjunto. |
| Cito e Marôco, artigo publicado | PDF integral, 27 páginas | PISA 2022 por UF e comparação com SAEB 2021, mas há discrepâncias entre resultados no texto/tabela (inclusive n e coeficientes) e ressalvas de amostra estadual. Usar apenas descrição do desenho e limites consistentes; não repetir coeficientes contestados. |
| Microsoft, tabelas de fatos | Página HTML arquivada, conteúdo principal integral | Granularidade, tipos de fatos e medidas. Guia específico do Fabric. |
| INEP, Matrizes e Escalas | Página HTML arquivada, conteúdo principal integral | Matrizes são recortes de habilidades, não currículos; a página cita transição e uso de matrizes em 2023. Links externos não foram incluídos nesta leitura. |

## Correções identificadas no Artigo 3

1. A introdução dizia que Andrade e Andrade usam etapa e ano distintos.
   O 5º ano e 2023 coincidem com parte do recorte: a distinção correta é entre
   agregados por escola no RN em um ano e agregados por UF ao longo da série.
2. A discussão opunha o foco espacial de Soares et al. à evolução histórica.
   A fonte também descreve séries históricas (p. 305). A comparação deve se
   concentrar na escala municipal e nas funcionalidades da plataforma.
3. A descrição de rendimento pode explicitar o denominador e a não resposta
   com apoio nas pp. 4–6 da cartilha. Essa leitura não comprova que a TNR foi
   medida no conjunto Gold; a ausência dessa avaliação deve ser assumida.

## Conferência visual e decisões de 19/12/2026

A inspeção das páginas renderizadas complementou a leitura das passagens utilizadas. A coluna de objetivo e as demais colunas da matriz bibliográfica de cada artigo formam a ficha da obra. As referências não selecionadas permanecem na triagem com seu motivo de exclusão. O exame por passagens relevantes não pressupõe uma segunda leitura linear de toda obra.

| Fonte | Elementos conferidos e consequência para o manuscrito |
|---|---|
| Branco et al. | As figuras 4 e 5, pp. 14–15, organizam os indicadores. As figuras 6 e 7, pp. 16–17, mostram mapas e painéis de TDI para estados e para municípios da Paraíba. Mantida a comparação em ambas as escalas. |
| Soares et al. | A figura 1, p. 304, mostra quatro módulos. A p. 305 descreve séries temporais e comparações municipais. A contribuição distintiva do Artigo 3 é a distribuição entre UFs. |
| Andrade e Andrade | Tabelas 1–4 e figuras 1–2, pp. 24–29. As 545 escolas urbanas e 238 rurais correspondem às 783 da amostra. Os gráficos separam disciplinas e localização. O texto restringe a comparação à unidade escolar e ao ano da avaliação. |
| Ernica et al. | Tabelas 1 e 3, pp. 18 e 27, e 8–13, pp. 33–37. Os níveis de aprendizagem e de desigualdade usam distribuições e grupos no município. A amplitude entre UFs não mede a mesma propriedade. |
| Bertucini et al. | Figuras 4 e 5, p. 9 do PDF. As mensagens mostram violações em classes de transporte e educação. O tratamento de equivalência de indivíduos é descrito no parágrafo anterior às figuras. |
| Silva et al. | Figuras 4 e 5, p. 640. A tela de qualidade e o painel de linhagem documentam recursos diferentes. Não se infere identidade binária da visibilidade do fluxo. |

A dissertação de Silva sobre vocabulários de metadados, Dias et al. e Leal foram excluídos por escopo. O artigo de Silva et al. sobre o projeto Céos é uma obra distinta. Para Cito e Marôco vale a paginação da versão publicada. O cotejo de Garcia inclui as páginas citadas e a comparação dos corpos dos textos no [relatório de sobreposição](auditoria_sobreposicao.md). A cartilha de rendimento fundamenta o denominador adotado. A taxa de não resposta não foi estimada.
