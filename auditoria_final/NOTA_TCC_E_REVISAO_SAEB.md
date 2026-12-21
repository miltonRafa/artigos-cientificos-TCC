# TCC e revisão das proficiências do SAEB nos artigos

Conferência local em 20 de dezembro de 2026. Esta nota acompanha a pesquisa posterior à banca. O PDF do TCC permaneceu intacto. Não houve verificação da cópia recebida pela universidade nem de seu estado de publicação.

## O que o TCC investigou

A [versão local pós-banca](../../portfolio-pipeline-dados-educacionais/output/pdf/Template_TCC_UEMG_pos_banca_final.pdf) registra o total de localizações no SAEB nas tabelas 12 e 15, páginas impressas 90 e 94. Em 2011, por exemplo, a seleção usa ID_LOCALIZACAO igual a 0. A seção 5.4, páginas 66–67, descreve dois cruzamentos de aprovação, um com IDEB e outro com Matemática. O texto não apresenta essa proficiência como uma reprodução exata do componente do IDEB.

A comparação das médias escolares com o agregado estadual nas páginas 60–61 usa o total de localizações. Os 108 resultados podem ser reproduzidos com essa definição. Aplicar o filtro urbano apenas ao lado estadual mudaria a pergunta e criaria outra diferença de cobertura.

## O que mudou nos artigos

| Decisão | Evidência e consequência |
|---|---|
| Selecionar escolas públicas urbanas da capital e do interior ao comparar proficiências por UF com o IDEB | A [nota do Inep](https://download.inep.gov.br/ideb/nota_informativa_ideb_2023.pdf#page=2), pp. 2–3, delimita essa população nas duas etapas e associa a continuidade do método à comparabilidade. Não especifica a motivação inicial da restrição urbana. O confronto entre edições é uma verificação empírica. |
| Distinguir duas publicações oficiais de 2007 e 2009 | Os relatórios de amostragem, p. 4, nos pacotes de [2007](https://download.inep.gov.br/microdados/MICRODADOS_SAEB_2007_RECALCULADO.zip) e [2009](https://download.inep.gov.br/microdados/MICRODADOS_SAEB_2009_RECALCULADO.zip) descrevem o recálculo posterior. As planilhas do portal de resultados foram adotadas integralmente por edição. Os endereços e hashes constam no inventário. |
| Manter os quatro valores do SAEB divergentes em 2007 | Das 972 proficiências, 968 coincidem a duas casas com a [planilha do IDEB](https://download.inep.gov.br/ideb/resultados/divulgacao_regioes_ufs_ideb_2025.zip), limitada a 2007–2023. Os dois pares de GO e DF nos Anos Finais aparecem invertidos. A origem da inversão permanece indeterminada. [Células e valores](../artigo_01_engenharia_de_dados/concordancia_saeb_ideb.csv). |
| Separar validação técnica de escolha de população | O Artigo 2 retém o conjunto histórico para os [ensaios controlados](../artigo_02_qualidade_reprodutibilidade/ensaios_saeb.csv). Erros introduzidos em cópias de teste não demonstram corrupção nos resultados entregues. |
| Refazer as análises que dependem da proficiência | O Artigo 3 compara [todas as localizações](../artigo_03_indicadores_educacionais/mudancas_total_uf.csv) e [escolas urbanas](../artigo_03_indicadores_educacionais/mudancas_uf.csv). Entre 2019 e 2023, a contagem de alta do IDEB com queda em Matemática passa de 25 para 29 pares de UF e etapa. A [decomposição](../artigo_03_indicadores_educacionais/decomposicao_ideb.csv) distingue rendimento de desempenho. |

## Investigação complementar

As taxas de aprovação de GO e DF nos Anos Finais aparecem em ordem inversa em 2007 e 2009. As proficiências aparecem invertidas em 2007. Mantivemos as associações originais de cada publicação. Veja a [Tabela 3 reconstituída](../artigo_01_engenharia_de_dados/go_df.csv) e a [avaliação interna](REVISAO_INTERNA.md).

## Como conferir as versões

O [inventário de fontes e arquivos](fontes_revisao_saeb_20261220.csv) fixa os 54 insumos da execução urbana, as duas versões substituídas, os 12 arquivos escolares e dicionários adicionais, quatro documentos metodológicos e os arquivos locais da análise. Cada SHA-256 corresponde ao arquivo identificado na linha. Quando o endereço leva a um ZIP, o hash é do arquivo extraído. Os endereços dos insumos vêm do plano de download local. Links oficiais podem mudar. A identificação do TCC corresponde ao PDF local também usado na comparação textual.

A comparação dos manifestos históricos e urbanos identificou mudanças em dois dos 54 arquivos de entrada e em um dos dez Parquets Gold, fato_saeb.parquet. As execuções de referência são 90d5f19ba0a84b5e9d02d23d06bad800 e 774b3e16d2a24e6c8f4dbaa00e31033f. O [roteiro de reprodução](REPRODUZIR_ANALISES.md) distingue os dados de cada ensaio. Para reproduzir gráficos do TCC, use a versão histórica. A atualização do painel com a Gold urbana pode alterar valores.

## Critério para eventual correção

A revisão responde a uma pergunta posterior. Nas seções verificadas não se identificou motivo para substituir o TCC. Uma inconsistência comprovada entre a regra declarada e a executada, um resultado incorreto sob a regra original ou uma conclusão que dependesse de populações idênticas justificaria reavaliar o texto com a orientação e a unidade.

A [Portaria UEMG nº 213, de 30 de novembro de 2026, arts. 5º, 8º e 15](https://www.escavador.com/diarios/25834387/DOEMG/diario-do-executivo/2026-12-02?page=44), publicada no Diário do Executivo de Minas Gerais em 2 de dezembro de 2026, p. 44, prevê a versão aprovada e procedimento formal com registro para correções ou substituições. A referência é uma reprodução do Diário Oficial. Esta nota não constitui pedido de alteração institucional.
