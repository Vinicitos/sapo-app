<p align="center">
  <img src="frontend/public/sapo-mark.svg" alt="SAPO" width="80">
</p>

# SAPO

**Security Awareness Program Open-source**

Uma aplicação para avaliar a maturidade e acompanhar a evolução de programas de conscientização em Segurança da Informação. Execute na sua infraestrutura, com interface e documentação em português e inglês.

## Funcionalidades

- Avaliação de maturidade com 73 perguntas em quatro domínios.
- Resultados por domínio, gráfico de teia e histórico de evolução.
- Planos de ação gerados a partir das respostas.
- Planejamento e acompanhamento de campanhas de phishing e treinamento.
- Biblioteca com questionários, guias e indicadores do framework.

## Instalação

Tenha o Docker com suporte a containers Linux e o Docker Compose disponíveis.

```sh
git clone https://github.com/Vinicitos/sapo-app.git
cd sapo-app
```

**Windows — PowerShell**

```powershell
.\Start-SAPO.ps1
```

**Linux / macOS** — requer OpenSSL.

```sh
sh start-sapo.sh
```

Acesse **http://localhost:5173** e crie a empresa e sua conta no primeiro acesso.

## Documentação

- [Biblioteca do framework — português e inglês](biblioteca/README.md)
- [Questionário de maturidade](biblioteca/pt-BR/maturity-questions.md)
- [Pontuação e interpretação dos resultados](biblioteca/pt-BR/scoring-and-interpretation.md)
- [Catálogo de indicadores](biblioteca/pt-BR/indicator-catalog.md)
- [Guia de instalação](docs/COMO-RODAR.md)

## Contribua

Sugestões, correções e melhorias são bem-vindas. Abra uma [issue](https://github.com/Vinicitos/sapo-app/issues) ou envie um pull request. Para contribuir com código, consulte a [arquitetura](docs/ARCHITECTURE.md) e as [orientações do projeto](AGENTS.md).

## Tecnologias

Python · FastAPI · MariaDB · React · TypeScript · Docker

## Framework

Baseado no [SAPO Security Awareness](https://github.com/Vinicitos/sapo_security_awareness). Os materiais do framework mantêm a [licença MIT](biblioteca/LICENSE).
