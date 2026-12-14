# Inventário da fonte

Revisão do inventário: 73 perguntas e quatro campos numerados de observações. Nenhum dado preenchido de cliente ou fórmula executável foi importado.

| Domínio | Perguntas | Observações |
| --- | ---: | ---: |
| Governança | 20 | 1 |
| Pessoas e Cultura | 14 | 1 |
| Gestão Técnica | 23 | 1 |
| Métricas e Indicadores | 16 | 1 |

## Achados
- Validações x14 recuperadas diretamente do XML do XLSX. Perguntas principais usam Não, Parcial, Mediano, Majoritariamente, Completo; subperguntas usam Sim/Não.
- Fórmulas de Output combinam níveis e contagens binárias; pesos, denominadores e faixas ainda precisam de revisão formal.
- Output!C4 registra denominador 4 para Governança!J12:K17 (seis linhas). Confirmar exclusões/agrupamento antes de formalizar a regra.
- Perguntas citam KnowBe4; adaptação para metodologia independente de fornecedor ainda não aprovada.
- O XLSX original foi somente lido. Não foi regravado nem publicado com o projeto.
- Coordenadas, opções e descrições preservadas em assessment-source.json; o pacote backend contém snapshot catalog.json para importação local.
