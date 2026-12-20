# Diário de leitura integral

Registro de cobertura textual, distinto de extração automática e de inspeção visual.
As páginas citadas são as impressas, salvo indicação de página do PDF.

## Leituras concluídas

Além das quatro fontes registradas em `LEITURA_CRITICA_REFERENCIAS.md`:

### Branco et al. (2024), Ecoedu.PB

Texto integral das 20 páginas, inclusive referências. Métodos nas pp. 8–10:
ETL, armazenamento dimensional, PostgreSQL/MySQL, WordPress, Metabase e
NextCloud. Discussão de mudança de estrutura dos dados em 2021 (p. 9).
Resultados: 17 painéis, filtros e comparações intra e interestaduais (pp. 13–17).
É antecedente pertinente à integração de indicadores e à visualização no
Artigo 1. Não demonstra impacto causal na educação nem comparação experimental
de desempenho com este pipeline. Não afirmar que trabalha somente dentro da
Paraíba: também apresenta comparações entre estados. Figuras conferidas em 19/12, conforme a leitura crítica.

### Sousa (2025), AutoMicroETL

Texto integral das 28 páginas do PDF, incluindo ficha, código, referências e
folha de autenticação. Experimento descrito: um ZIP do ENEM 2023, execução
local Docker/Airflow/MinIO (pp. 16–18). A generalização para RAIS, CAGED e PNAD
é proposta, não validada por esses dados. A p. 23 reconhece atualização manual
das URLs e ausência de módulo genérico de análise/visualização.

Limites materiais: o código impresso nas pp. 19–21 verifica apenas existência
local do arquivo; o retorno booleano de um PythonOperator não estabelece,
sozinho, desvio/curto-circuito na DAG. A função denominada padronização apenas
extrai o ZIP no trecho exibido; a passagem a ouro move arquivos do primeiro
nível. Portanto, não citar esse trecho como prova de detecção remota de novas
versões, normalização semântica, preservação integral de prata ou portabilidade
testada em diferentes ambientes. O texto informa outros scripts em repositório,
que não foram executados nesta leitura. Ficha catalográfica diverge do curso
na capa e folha de rosto; manter Engenharia de Computação, registrando a
divergência. Pode sustentar uma comparação de arquitetura, com esses limites.

### Barros et al. (2024)

Texto integral das 10 páginas, inclusive referências. Censo Escolar 2010–2021,
remoção de 36 de 370 variáveis, renomeação e combinação por OR conforme os
dicionários (PDF p. 3). Tabelas temáticas (p. 4). Estimativas populacionais
municipais por idade usam censos, nascidos vivos, mortalidade infantil e
estimativas totais; a confiança diminui com idade (p. 5). Metadados, proveniência,
versões e licença CC BY 4.0 são descritos nas pp. 5–6: não alegar ausência de
rastreabilidade. Monitoramento do PNE é aplicação ilustrativa, sem avaliação
causal de políticas. Há diferentes janelas no texto (educação 2010–2021,
população 2014–2020, conclusão 2014–2021); explicitar a qual conjunto se refere.

### De Visser et al. (2023)

Texto integral das 13 páginas, inclusive 69 referências. Recomendações de
especialistas, não experimento que certifique este pipeline. Registro/DOI por
versão (pp. 2–4), metadados ricos (p. 4), código e licença (pp. 4–5), entradas
e saídas de exemplo e testes (pp. 5–6), formatos (pp. 6–7), portabilidade e
ambiente (pp. 7–8), configuração (pp. 8–9), modularização/documentação (p. 9).
Não confundir FAIR de workflows com FAIRificação dos dados (p. 2), nem afirmar
conformidade integral só porque há GitHub e hashes. DOI, licença, ambiente,
metadados e reexecução são dimensões distintas.

### Cheng et al. (2024)

Texto integral das 14 páginas, inclusive referências e declarações. Comentário
metodológico baseado em literatura e experiência com oito bases de respostas
à COVID-19, sem teste do nosso conjunto educacional. Sintaxe, estrutura e
semântica (p. 2); distinção entre harmonização e integração (p. 3); retrospectiva
e prospectiva, mapeamento e fusão (pp. 3–5). Etapas iterativas, validação e
documentação das escolhas (pp. 5–6). Perda de granularidade e de diversidade
conceitual (pp. 7–8); erros herdados e cobertura incompleta persistem (p. 9).
Arquivos compatíveis não provam equivalência de conceitos; mesma nomenclatura
não prova mesma medida. Pertinente ao Artigo 1, com limites de comparabilidade.

### Microsoft, tabelas de fatos

Conteúdo integral do elemento principal do HTML arquivado, incluindo exemplo
SQL, tipos de tabela, medidas, auditoria e atualização de 06/04/2025. Sustenta
dimensões, granularidade, medidas não aditivas e preservação de numeradores e
denominadores para razões. Não usar orientação específica do Fabric como
prova universal de desempenho nem de correção semântica do Gold.

### INEP, Matrizes e Escalas

Conteúdo integral do elemento principal do HTML arquivado. Publicação de 2020,
atualizada em 07/07/2026. Matrizes são recortes de competências/habilidades,
não currículos completos. O texto declara manutenção da matriz antiga em
2023 para LP/Matemática no 5º/9º ano e ensino médio; isso não basta para
eliminar efeitos de participação/composição na série. Links para matrizes e
escalas são documentos adicionais, não foram lidos por consequência da leitura
desta página. Não atribuir à página validação psicométrica de toda a série.

## Leituras adicionais concluídas e leitura em curso

### Barker et al. (2022), FAIR4RS

Leitura integral das 6 páginas concluída. O artigo apresenta os princípios
FAIR adaptados a software de pesquisa, incluindo identificadores persistentes,
metadados ricos, versões, licença, proveniência e reúso. Os próprios autores
descrevem os princípios como aspiracionais; a publicação não avalia este
pipeline. Adequado como referencial, com ressalva explícita contra alegar
conformidade sem avaliação.

### W3C (2013), PROV-DM

Leitura integral concluída a partir do texto extraído do documento oficial
(4116 linhas). Resumo e seção 1 definem proveniência como registro sobre
entidades, atividades e agentes envolvidos na produção, influência ou entrega
de dados/objetos, útil para avaliações de qualidade e confiança. Seções 2.1 e
5 definem entidades, atividades, agentes, uso, geração, derivação e atribuição;
seção 5.2.1 informa que a explicitação de uso, atividade e geração pode
facilitar análise de proveniência e reprodutibilidade. É modelo genérico e não
declara que o pipeline em análise o implemente. Citação inserida apenas para a
definição conceitual.

### Plesser (2018), terminologia de reprodutibilidade

Leitura integral das 4 páginas concluída. O artigo de opinião compara as
convenções de metrologia, ACM, computação científica e Goodman et al.; mostra
que repetibilidade, reprodutibilidade e replicabilidade podem nomear
configurações diferentes entre disciplinas. A Tabela 1 sintetiza as
convenções comparadas. Sustenta a decisão editorial de declarar as definições
operacionais do manuscrito, não a afirmação de que uma delas seja universal.
DOI 10.3389/fninf.2017.00076.

### Wang e Strong (1996), qualidade dos dados

Leitura integral das 30 páginas concluída. O estudo combina duas pesquisas e
duas etapas de ordenação para agrupar atributos de qualidade percebidos por
consumidores em dimensões intrínsecas, contextuais, representacionais e de
acessibilidade (paginação impressa, pp. 18–22). Completude integra a dimensão contextual. A
rastreabilidade aparece entre atributos iniciais, mas é excluída da taxonomia
refinada por não ser consistentemente agrupada (pp. 16–19 e 31–32). É uma
estrutura empírica contextual, não uma taxonomia universal nem uma avaliação
do pipeline. DOI 10.1080/07421222.1996.11518099.

### Wilson et al. (2014), boas práticas para computação científica

Leitura integral das 7 páginas concluída. O artigo recomenda automação,
controle de versão, asserções, testes de unidade/integração/regressão e
conversão de erros encontrados em casos de teste (PDF pp. 2–5). Os autores
ressalvam que testes refletem as expectativas do pesquisador sobre o problema;
portanto, apoiam a verificação do comportamento implementado, mas não provam
por si sós a validade científica ou a correção dos dados do caso. DOI
10.1371/journal.pbio.1001745.

### Garcia (2026), TCC do caso

As páginas pertinentes do PDF final de 111 páginas no commit `b1a9293` foram lidas; o SHA-256
confere com a cópia local manifestada nas referências do Artigo 2. As pp.
53–54 descrevem testes e validadores e separam seus objetos. As pp. 60–61 registram a revisão
pós-banca: quatro execuções anteriores, comparação de 63 Parquets e 181 testes
mais 228 subtestes. As pp. 106–107 especificam os controles por camada. Esses
valores são citados como registro histórico do TCC; o artigo identifica à
parte sua própria execução no commit `87dfd0b`.

Silva (2025), proveniência: caracteres 0–48000 do texto extraído integralmente
lidos. O intervalo 48000–98000 sofreu truncamento de exibição e deve ser relido
em blocos menores. Não marcar a dissertação como lida integralmente ainda.

### Complemento de leitura — Artigo 1 (18/12/2026)

Branco, Dias Júnior e Jezine (2024), artigo integral de 20 páginas: leitura
concluída. As pp. 8–10 descrevem modelagem dimensional, arquitetura de DW,
scripts ETL e planejamento; as pp. 10–17 apresentam a plataforma e os painéis.
É antecedente próximo de BI estadual para a Educação Básica, sem avaliação
causal ou reprodução independente do artefato.

Ilha (2021), dissertação institucional integral de 157 páginas: leitura
concluída. O cap. 5, pp. 87–89, detalha mapeamento e integração de indicadores
do INEP em um DW; o estudo se volta à gestão escolar municipal de Santa Maria.
A dissertação foi preferida ao preprint SciELO do mesmo estudo, cujo registro
declara que não foi submetido para publicação. O PDF e seu hash estão no
inventário de referências do Artigo 1.

Rodrigues et al. (2026), DataIF, TCC integral de 18 páginas: leitura concluída.
As pp. 1–3 apresentam escopo e método; pp. 9–12 descrevem arquitetura, fluxo e
camadas raw/staging/curated; pp. 13–16 apresentam validação funcional,
resultados e limitações. O trabalho demonstra um caso institucional com PNP,
mas reconhece curadoria semântica incremental e ausência de avaliação
sistemática com usuários finais. É citado como antecedente acadêmico, não como
validação independente do pipeline analisado neste artigo.

Sousa (2025), TCC integral de 28 páginas: leitura concluída. O trabalho propõe
e implementa um fluxo de ETL para ENEM com Docker, MinIO e Airflow. Sua expansão
para outras fontes é proposta, e não resultado observado; a folha de rosto e a
ficha catalográfica informam cursos diferentes. Não foi incluído no artigo
porque DataIF é antecedente mais próximo para a comparação de camadas e
rastreabilidade, tornando redundante uma segunda proposta de ETL com escopo
ENEM.

Moniz Junior et al. (2024), artigo sobre BI no sistema educacional brasileiro:
triagem do resumo e das primeiras páginas concluída, mas a leitura integral não
foi feita e o texto não é citado. O escopo geral de BI, ETL e dashboards não
fundamenta diretamente as regras de harmonização histórica deste artigo; não é
contado entre as referências usadas.

Wanderley et al. (2021), versão de periódico da Revista Técnica dos Tribunais
de Contas, integral de 19 páginas: leitura concluída na página oficial. As pp.
369–372 descrevem estudo de caso com fontes INEP, IBGE e SIOPE, amostra
2013–2019 e ETL; pp. 373–378 detalham modelo relacional e painéis; pp. 383–384
registram avaliação de usabilidade com 20 respondentes e limitações por
imprecisão de dados/séries curtas. A versão publicada acrescenta três autores
à cópia anterior do TCC UFCG; o artigo cita a versão publicada. A página
oficial permitiu leitura integral, embora o endpoint de download direto tenha
retornado HTML nesta sessão; a cópia anterior do TCC está arquivada na pasta de
referências como apoio de consulta, não como a versão citada.

## Fichamentos consolidados em 19/12/2026

| Fonte e localização | Objetivo, método, achado e limite para uso nos artigos |
|---|---|
| Garcia, TCC, caps. 4–6, apêndices A e D e controles nas pp. 106–107 | Caso aplicado que documenta arquitetura, execução, painel e testes. A p. 70 traz os resultados de TDI retomados pelo Artigo 3. Os resultados da revisão pós-banca têm outra proveniência que os da reexecução local. As tabelas e conclusões foram cotejadas na auditoria de sobreposição. |
| Ernica, Rodrigues e Soares, pp. 2, 5–8, 17–27 e 30–38 | Propõem o IDeA municipal para distinguir nível de aprendizagem e sua distribuição por grupo. Constroem medidas a partir de distribuições de proficiência e analisam trajetórias por etapa e disciplina. Uma melhoria da média pode coexistir com maior desigualdade. Uma média estadual simples não permite reproduzir o estimando do IDeA. |
| Silva, caps. 5–7 | Mapeamento de elementos de Dublin Core, DataCite e DDI em relação a PROV-O; quadros distinguem correspondência exata, relativa e ausente. A síntese nas pp. 143–146 explicita a baixa correspondência de DDI. A dissertação foi excluída da bibliografia citada porque seu resultado diz respeito a vocabulários de repositório. |
| Dias et al., artigo e262210; Leal, monografia da UFOP | As duas decisões do Artigo 3 ficam encerradas por escopo. Dias discute interpretação e metas do IDEB. Leal discute causas, permanência e mitigação da distorção nos anos finais. Esses objetos não fornecem os resumos por UF ou a fórmula oficial usada no manuscrito. |
| Dhruv e Dubey, arXiv v2, 6 p. | Registro necessário para reconstruir um experimento de simulação em HPC. As pp. 2–5 descrevem composição do ambiente, configuração e arquivamento, com exemplos do Flash-X. A contribuição para o Artigo 2 é um caso concreto de documentação. |
| Bertucini et al., PDF da SBC, pp. 5–9 | Aplicam restrições SHACL a dados conectados de educação e mobilidade após fusão. A equivalência indicada por owl:sameAs muda a interpretação de duplicatas. O Artigo 2 delimita o alcance da unicidade por chave. |
| Silva et al., SBBD, pp. 634–641 | O projeto Céos registra metadados da coleta e transformação de licitações. As tabelas e os painéis permitem localizar recursos e processos. A avaliação preliminar não comprova repetibilidade de arquivos. |
| Buranello et al., Tabela 2 e discussão | Série ecológica de TDI de 2018–2021. A queda em todas as regiões é diretamente observável. As correlações com IDH e matrícula dependem das unidades agregadas e da janela; o Artigo 3 usa apenas a comparação descritiva. |
| Venâncio, Monte e Gomes, pp. 1 e 38 | Estudo quantitativo e comparativo de metas do plano do ES em períodos distintos por eixo. O IDEB dos anos iniciais atingiu a meta reportada. A contribuição para o manuscrito é distinguir o confronto a metas da dispersão entre UFs. |
| Cito e Marôco, PDF Springer, 27 p. | O modelo relaciona alunos, escolas e estados. A seção de limitações, p. 23, delimita as inferências por UF permitidas pelo desenho amostral do PISA. A paginação dos dois suportes foi distinguida no inventário. |

O quadro registra passagens e decisões verificáveis. As fontes de triagem excluídas não são contadas como obras citadas ou como leituras linha a linha.
