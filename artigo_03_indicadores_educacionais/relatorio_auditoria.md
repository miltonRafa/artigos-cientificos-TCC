# Auditoria estatística preliminar — Artigo 3

## Escopo

O artigo trata exclusivamente das séries escolares de 2007–2023. A PND 2025
fica excluída por se referir a outra avaliação e população. O recorte e as
estatísticas abaixo são provenientes do TCC definitivo e de seus registros;
nenhuma estatística nova foi calculada nesta branch.

## Validações sem conclusão

- Não há diretórios de dados Raw ou Gold disponíveis na árvore rastreada.
- O ambiente Python não possui as dependências analíticas do projeto.
- As médias, mediana, amplitude e diferenças de TDI precisam ser recalculadas
  por script versionado antes de serem tratadas como resultados do artigo.
- Não há análise estatística independente da janela pandêmica.
- Médias estaduais simples não são indicadores nacionais oficiais e não
  permitem inferência individual.

## Regras semânticas

- IDEB: não calcular o valor nacional pela média aritmética de UFs.
- SAEB: preservar edição, etapa e disciplina; não agregar LP e MT sem desenho
  e justificativa próprios.
- Rendimento e TDI: expressar diferenças entre taxas em pontos percentuais.
- Ausências: não substituir por zero nem interpolar sem regra justificada.
- Inferência: manter o estudo descritivo, sem afirmações causais.
