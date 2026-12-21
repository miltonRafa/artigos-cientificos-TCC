# Conferência de fidelidade das citações no texto

Escopo: afirmações acompanhadas por citação em `main.tex`, confrontadas com os
PDFs/HTML baixados e textos integrais existentes em `textos_referencias/`.
“Fiel” significa que a fonte sustenta a afirmação no nível de detalhe usado;
não certifica por si só toda a qualidade metodológica da fonte.

## Artigo 1 — Engenharia de dados

| Local | Afirmação citada | Conferência na fonte | Estado |
|---|---|---|---|
| Introdução e discussão | Wanderley et al. descrevem BI/ETL e painéis municipais do Acre; Branco et al. descrevem Ecoedu.PB; Ilha desenvolve DW para indicadores INEP; Rodrigues et al. descrevem DataIF em camadas | Wanderley et al. pp. 369–372, 373–378 e 383–384 sustentam arquitetura, fontes, período, painéis e limites; Branco pp. 8–10 descreve DW, ETL, modelagem dimensional e scripts; Ilha, dissertação institucional, pp. 87–89 descreve mapeamento e integração; DataIF pp. 1–3, 9–16 descreve contexto, método, arquitetura e limites. Barros pp. 2–6 e Soares pp. 299–305 sustentam suas caracterizações. | Fiel com tipo e limites identificados; fontes não validam o pipeline deste artigo. |
| Fundamentação | Cheng discute dimensões sintática, estrutural e semântica e trade-offs da harmonização | Cheng pp. 2–3 define as três dimensões e distingue harmonização de integração; pp. 5–9 discute validação, perdas e trade-offs. | Fiel. |
| Fundamentação | Microsoft sustenta grão, fatos, medidas, dimensões e filtragem | A página “tabelas de fatos” define medidas, chaves de dimensão e granularidade, além de tipos de fatos e agregação. Ela não é evidência de que a implementação concreta do projeto esteja correta; é orientação específica do Fabric. | Fiel como conceito; limitar a essa função. |
| Metodologia e arquitetura | Garcia sustenta que o TCC reportou o fluxo em camadas, testes/validadores e controles por camada | TCC pp. 53–54 e 106–107 descreve notebooks, validação e controles por camada. | Fiel como relato primário do mesmo caso; não é confirmação independente. |
| Harmonização histórica | Garcia sustenta colunas físicas variáveis para Rendimento e regras posicionais/zero do SAEB | TCC p. 86 contém a tabela de mapeamento físico de Rendimento; p. 90 documenta layouts/regras de SAEB. | Fiel; o artigo também informa inspeção direta do código correspondente. |
| Resultado SAEB 2023 | Garcia reporta comparação entre médias escolares e agregados oficiais, sem atribuir causa | TCC p. 61 reporta 108 comparações, diferenças e ressalva causal; o artigo recalculou o confronto na execução analisada. | Fiel, com atribuição da estatística do artigo à execução local e uso do TCC como registro anterior. |
| Grão, inventário e resultados | Garcia registra fatos/dimensões, contagens e cardinalidades | TCC pp. 59–60 documenta modelo e inventário da versão anterior; execução corrente está identificada separadamente pelo ID `0ceb844df9e64a3e90d3584b09bff712`. | Fiel; os números da execução de 2026 não são atribuídos exclusivamente ao TCC. |
| Discussão de trabalhos correlatos | Os antecedentes são usados para restringir novidade reivindicável | As fontes descrevem aplicações e escopos distintos. A conclusão de que o recorte do artigo difere é comparação dos autores, não conclusão textual das referências. DataIF informa validação funcional e limitações de escopo/curadoria nas pp. 15–16. | Fiel como síntese comparativa, sem alegar avaliação experimental entre plataformas ou pioneirismo. |

### Triagem das referências candidatas do Artigo 1

Wanderley et al. (2021, RTTC), Branco et al. (2024), Ilha (2021) e Rodrigues
et al. (2026, DataIF) foram incorporados após leitura integral e conferência
das páginas usadas. O preprint
SciELO de Ilha não é citado: seu próprio registro informa que não foi submetido
para publicação; a fonte citada é a dissertação institucional de 157 páginas
do mesmo autor e estudo. Sousa (2025) foi lido integralmente, mas não citado por
redundância com DataIF e foco específico em ENEM; o conflito de curso entre
folha de rosto e ficha catalográfica permanece anotado. O artigo de BI de 2024
foi triado pelo resumo e pelas primeiras páginas, mas não foi incluído porque
os antecedentes selecionados descrevem mais diretamente fontes, arquitetura e
séries educacionais; a leitura integral não foi concluída e ele não é citado.
A busca exploratória não prova exaustividade.

## Artigo 2 — Qualidade e reprodutibilidade

| Local | Afirmação citada | Conferência na fonte | Estado |
|---|---|---|---|
| Introdução | Qualidade na publicação de dados se relaciona a acesso, descrição, proveniência e reúso | Andrade et al. pp. 12–15 e 21–22 discutem acesso, metadados/documentação, licença, identificadores, proveniência e reúso entre diretrizes. É uma revisão integrativa, explicitamente não uma revisão sistemática (p. 7). | Fiel, desde que apresentada como síntese da revisão, sem chamar de consenso universal ou revisão sistemática. |
| Introdução | De Visser recomenda práticas FAIR para workflows; não prova que o pipeline as cumpre | De Visser et al. pp. 2–9 apresentam dez recomendações FAIR4RS. A distinção entre FAIR de dados e FAIR de software/workflows aparece na p. 2. O próprio texto do artigo qualifica a citação como critério, não evidência de conformidade. | Fiel. |
| Introdução, parágrafo sobre FAIR4RS | Os princípios FAIR foram adaptados ao software de pesquisa e incluem dimensões como metadados, versionamento e proveniência | Barker et al. resumem os princípios FAIR4RS e os critérios de software nas pp. 2–5. O texto ressalta que são princípios aspiracionais e apresenta a formação/adaptação do referencial, não uma auditoria deste pipeline. | Fiel como referencial; a ressalva de não conformidade está expressa. |
| Introdução, definição de proveniência | Proveniência registra entidades, atividades e agentes ligados à produção/influência/entrega e pode informar avaliação de qualidade/confiabilidade | O resumo e a seção 1 da recomendação W3C definem proveniência nesses termos. Seção 2.1 apresenta uso/produção de entidades por atividades sob influência de agentes; seção 5 formaliza os conceitos. É modelo conceitual, não prova de implementação no caso. | Fiel; uso limitado à definição conceitual. |
| Conceitos, distinções operacionais | Os termos de repetibilidade/reprodutibilidade/replicabilidade variam entre áreas; o artigo explicita os sentidos que adota | Plesser (PDF pp. 1–3, Tabela 1) compara convenções de ACM, metrologia, computação e Goodman et al. e demonstra divergência terminológica. | Fiel como justificativa para declarar definições próprias; não atribui consenso universal à fonte. |
| Conceitos, dimensões de qualidade | Qualidade é multidimensional/contextual; completude pode ser situada como contextual | Wang e Strong (paginação impressa, pp. 18–22) apresentam quatro categorias derivadas de pesquisas com consumidores; completude aparece entre dimensões contextuais. A pesquisa é organizacional e exploratória, não universal. | Fiel com delimitação contextual. O manuscrito preserva suas categorias como operacionais. |
| Método, testes automatizados | Asserções e testes unitários, de integração e regressão são práticas para verificar software científico | Wilson et al. (PDF pp. 2–5) recomendam essas práticas e explicam seus usos. A fonte alerta que testes correspondem às expectativas sobre o problema. | Fiel para boas práticas; corretamente não usada como validação dos dados reais nem da metodologia educacional. |
| Método/controles/resultados do caso | Arquitetura, controles por camada, distinção testes/validadores e resultados da revisão pós-banca | TCC, pp. 53–54, 60–61 e 106–107. A execução corrente do artigo, commit `87dfd0b`, fica separada da revisão pós-banca identificada no TCC. | Fiel como fonte primária do caso, com páginas e versões explicitadas. |

## Artigo 3 — Indicadores educacionais

| Local | Afirmação citada | Conferência na fonte | Estado |
|---|---|---|---|
| Dados e definições | IDEB combina desempenho e fluxo; SAEB separa disciplinas/etapas; rendimento e TDI medem outros aspectos | Nota técnica do IDEB, pp. 1–4, define combinação de desempenho padronizado e aprovação. Página INEP de matrizes informa que matrizes são referências de habilidades e lista etapas/disciplinas; não são currículo completo. Cartilha de rendimento, pp. 3–7, define aprovação, reprovação, abandono, denominadores e não resposta. Dicionário INEP 2004, p. 17, define distorção idade-série. | Fiel. O texto identifica a definição histórica de 2004. A página de matrizes não documenta a série analisada inteira. |
| Introdução | Ernica mede aprendizagem e desigualdades por grupos sociais dentro de municípios; Cito analisa PISA entre UFs e ressalta amostras | Ernica et al. resumo e seção de apresentação (PDF pp. 1–3) definem IDeA municipal e grupos por nível socioeconômico, raça e sexo. Cito & Marôco resumo/método/limitações (pp. 1 e 23 da edição publicada) analisam PISA 2022 em escala estadual, com comparação SAEB e limitações de estimação/amostragem. | Fiel quanto ao desenho. Não transportar coeficientes ou n do modelo final de Cito: há inconsistências entre narrativa e tabela. |
| Introdução | Soares descreve plataforma municipal integrada | Soares pp. 299–305 sustenta fontes IBGE/INEP, indicadores sintéticos, R/Shiny e escala municipal. | Fiel. |
| Introdução; discussão | Andrade e Andrade analisam escolas públicas do RN, 5º ano, SAEB 2023; unidade escola e comparação urbano/rural | Andrade & Andrade pp. 23–25 sustentam população de 783 escolas (545 urbanas, 238 rurais), 5º ano e diferenças médias de 12,48 e 12,96 pontos. O desenho é descritivo. | Fiel para unidade/recorte e médias. A fonte também afirma diferenças ao longo de toda a distribuição (resumo e discussão); não converter isso em causalidade. O artigo atual corretamente não reivindica que ano/etapa sejam distintos. |

## Conclusão e correções necessárias

Nas passagens conferidas, as alegações estão delimitadas pelo desenho de cada fonte. A versão de 19/12 identifica as páginas das autocitações, o caráter histórico da definição de TDI e os limites de inferência estadual de Cito e Marôco.

A matriz abaixo atualiza as localizações e incorpora as novas fontes da rodada estruturada. A [leitura crítica](LEITURA_CRITICA_REFERENCIAS.md) registra a inspeção das figuras e tabelas de interesse. Metadados, versões e avisos são tratados na [auditoria bibliográfica](auditoria_bibliografica.md).

## Cotejo da versão de 19/12/2026

A paginação da cartilha **Taxas de rendimento escolar** foi corrigida na seção de dados e definições do Artigo 3. No PDF, a p. 1 é a capa e a p. 2 está em branco. As definições, a população de cálculo e as fórmulas estão nas pp. 3–6. O dicionário de 2004 é identificado como definição histórica. As autocitações nos três artigos já localizam os resultados do TCC.

| Chamada nova ou alterada | Resultado do cotejo |
|---|---|
| A1, Ecoedu.PB e harmonização | Branco et al., pp. 8–17, abrangem a modelagem e os painéis. Cheng et al., pp. 2–8, tratam de dimensões da harmonização e de perdas de granularidade. |
| A2, diretrizes e proveniência | Andrade et al., pp. 18–22, discutem diretrizes de publicação; o quadro de dimensões continua na p. 22. PROV-DM, §§ 2.1 e 5.1, dá as definições adotadas. Barker, pp. 2–3, e de Visser, pp. 2–9, dão princípios e recomendações. |
| A2, restrições e linhagem | Bertucini et al., pp. 5–9 do PDF, apresentam as restrições e a exceção para indivíduos equivalentes. Silva et al., pp. 634–641, documentam os metadados e a aplicação a licitações. A interpretação dos limites da chave e do hash é do Artigo 2. |
| A2, ambiente computacional | Dhruv e Dubey, v2, pp. 2–5, descrevem versões, ambiente e estrutura de um experimento Flash-X. Os resultados do teste no Windows provêm dos relatórios do projeto. |
| A3, comparações territoriais | A Tabela 2 de Buranello et al. mostra redução de 2018 a 2021 em cada uma das cinco regiões. A p. 1 de Venâncio et al. delimita o IDEB de 2005 a 2023 e a p. 38 retoma a comparação com as metas do ES. Nenhuma das fontes valida numericamente a média das 27 UFs. |
| A3, PISA | Na edição publicada de Cito e Marôco, a p. 1 descreve a hierarquia estudante–escola–estado e a p. 23 localiza a ressalva sobre amostragem estadual. |

## Ajustes da versão ampliada

A discussão do Artigo 3 remete às pp. 1–4 da nota do Inep. A p. 2 apresenta o desempenho em Português e Matemática e as páginas seguintes explicitam a padronização e o rendimento por série. A leitura dos dois componentes em conjunto não atribui causalidade às mudanças observadas. Os novos cálculos dos três manuscritos estão vinculados às respectivas matrizes de evidências. O confronto por chave em cópias da Silver e as variações pareadas por UF são análises da versão ampliada, sem atribuição desses resultados ao TCC.

## Conferência complementar de 21/12/2026

| Manuscrito | Afirmação | Verificação |
|---|---|---|
| Artigo 1 | Mudança de etapa na coluna 15 | TCC, p. 86, Tabela 9. A coluna corresponde aos Anos Iniciais em 2007 e aos Finais em 2008. |
| Artigo 1 | Comparabilidade das edições | Nota informativa do IDEB 2023, p. 2. O documento explica a continuidade do método, sem isolar o motivo original do filtro urbano. |
| Artigos 1 e 3 | Composição do IDEB | Nota técnica do Inep, p. 1. A fonte sustenta a definição do produto. A conferência numérica de GO e DF é cálculo do estudo. |
| Artigo 2 | Exemplo do Acre em 2007 | O pacote recalculado e a planilha do portal estão vinculados diretamente ao trecho. As células I20 e I13 têm localização e versão diferentes. |
| Artigo 3 | Composição da rede pública | TCC, pp. 90 e 94, e arquivos do SAEB de 2011 e 2013. A referência ao TCC diz respeito à composição da rede. A seleção urbana é posterior. |
| Artigo 3 | Correspondências cruzadas de GO e DF | Planilhas de rendimento de 2007 e 2009, aba de Anos Finais do IDEB e [confronto por célula](../artigo_01_engenharia_de_dados/aprovacao_ideb.csv). A análise não atribui o problema a uma fonte específica. |
