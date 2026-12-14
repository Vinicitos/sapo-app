# Identidade visual SAPO
## Conceito
Clareza para evoluir. Uma identidade serena, precisa e acessível para acompanhar maturidade em conscientização. O símbolo combina uma silhueta de sapo, um escudo e uma marca de verificação. Nome oficial conforme o repositório: SAPO — Security Awareness Program Open-source.

## Paleta
| Cor | Hex | Uso |
| --- | --- | --- |
| Floresta | #164B3B | Marca, navegação, ação principal |
| Verde profundo | #102E27 | Cabeçalhos escuros e contraste |
| Lima | #C5EF6B | Destaques, progresso e pequenos acentos |
| Névoa | #F4F7F3 | Fundo geral |
| Branco | #FFFFFF | Cards e áreas de trabalho |
| Texto | #18382E | Conteúdo principal |
| Texto secundário | #52665B | Descrições e legendas |
| Borda | #DCE5DA | Separação discreta |

Estados: sucesso #267047, atenção #8A5700, crítico #B23838 e informação #245E96. Cores de marca não indicam automaticamente nível de risco; estados devem incluir texto e ícone. Use texto profundo sobre lima; não use lima como texto sobre branco.

## Tipografia e composição
Inter quando disponibilizada; fallback Segoe UI/system-ui. Sem dependência de fontes remotas. Títulos com peso 650–750, texto 400–500. Texto base 16px, entrelinha 1,6; títulos 22–60px conforme contexto. Números de dashboards com algarismos tabulares.
Espaçamento em múltiplos de 8px; cards com raio de 16px, campos/botões com 10px. Fundo claro, bordas discretas, poucas sombras. Ícones lineares simples; evitar imagens decorativas que competem com os dados.

## Componentes
Botão principal floresta com texto branco; secundário branco com borda. Destaque lima com texto profundo. Foco visível azul com 3px e deslocamento de 4px. Estados vazios explicam a próxima ação; erros usam linguagem direta. Alvos interativos ao menos 44px. Gráficos devem combinar cor, legenda e rótulos.

## Marca
Logo enviada pelo usuário: sapo verde sobre uma folha. Arquivo aplicado: frontend/public/sapo-logo.svg, com a imagem original incorporada. O filtro SVG remove o branco, inclusive nos olhos e espaços internos; o viewBox recorta as margens grandes sem deformar a silhueta. Nenhuma imagem externa é requisitada. O símbolo anterior fica como artefato histórico, sem uso no cabeçalho.
Preservar proporção e cores. Cabeçalho claro para contraste com a logo verde. Wordmark SAPO com nome completo em duas linhas: “Security Awareness Program” e “Open-source”, sem quebra dentro desta última expressão.

## Aplicação e manutenção
Barra superior minimalista, links sem caixas e seção ativa sublinhada. Navegação aceita novas áreas e, em telas menores, uma linha própria com rolagem horizontal. Idioma e acesso ficam separados dos links. Estilos em frontend/src/top-bar.css.
As ações da avaliação ficam fixas na borda inferior; o formulário reserva espaço para não encobrir campos. A barra não mostra texto de retomada nem origem da planilha. Confirmações, alterações pendentes e erros continuam visíveis.
Tokens em frontend/src/tokens.css. Guia em docs/brand.html. Fontes e células da planilha continuam nos dados/documentação, sem detalhe técnico no questionário.
