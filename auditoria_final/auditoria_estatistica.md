# Auditoria estatística — reexecução local

**Status: reexecutada localmente.** Os 54 insumos Raw passaram na verificação
SHA-256 e a execução `full` do pipeline, no commit `87dfd0b`, aprovou 19/19
controles de dados. A publicação Gold usada tem o identificador
`577eed7d64f54f7a8c858996258c6015`.

O script versionado do Artigo 3 gerou 190 resumos para TDI, IDEB, SAEB e
Rendimento, cada grupo anual cobrindo 27 UFs. Para TDI dos Anos Iniciais,
recalculou média de 27,2963% em 2007 e 9,9444% em 2023, diferença de -17,3519
p.p.; mediana das médias temporais por UF de 18,7118% e amplitude de 23,1353
p.p. (SP 4,8824%; PA 28,0176%). Esses valores confirmam os números do TCC
após arredondamento. O detalhamento está em
`artigo_03_indicadores_educacionais/resultados_descritivos.csv`.

O script de auditoria do pipeline também reproduziu o recálculo de SAEB 2023:
0/108 correspondências a duas casas decimais, com erro absoluto médio de
1,3897 pontos.

IDEB não foi reconstruído por média simples das UFs. SAEB permanece separado
por etapa, disciplina e edição. Não há inferências causais, testes de
significância, ajustes por população ou análise inferencial da janela
pandêmica. A execução não equivale a uma replicação por grupo externo.
