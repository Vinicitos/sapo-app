"""Vendor-neutral editorial presentation; source catalog and saved policies stay intact."""

WORDING_VERSION = "vendor-neutral-v1"
WORDING = {
    "3.1": {
        "text": "A organização utiliza indicadores para gerir o risco humano?",
        "description": "Avalia se a organização utiliza indicadores para entender, priorizar e tratar riscos relacionados aos comportamentos das pessoas, independentemente da ferramenta adotada.",
    },
    "3.1.1": {
        "text": "Existem metas definidas para risco humano, propensão ao phishing e participação nos treinamentos?",
        "description": "Verifica se existem metas documentadas para acompanhar o risco humano, os resultados das simulações de phishing e a participação nos treinamentos.",
    },
    "3.1.2": {
        "text": "Os indicadores são utilizados para identificar pessoas ou grupos que precisam de apoio adicional?",
        "description": "Verifica se os indicadores ajudam a direcionar ações educativas aos públicos que precisam de apoio adicional.",
    },
    "3.1.3": {
        "text": "A organização acompanha a evolução dos indicadores de risco humano ao longo do tempo?",
        "description": "Verifica se os indicadores de risco humano são acompanhados ao longo do tempo para identificar melhorias ou pontos que precisam de atenção.",
    },
    "3.2.6": {
        "text": "A organização utiliza automação para manter a recorrência das campanhas de phishing simulado?",
        "description": "Avalia se os recursos de automação disponíveis são utilizados para executar campanhas de phishing simulado de forma recorrente e consistente.",
    },
    "3.4": {
        "text": "A organização gerencia os participantes e grupos do programa de conscientização de forma estruturada?",
        "description": "Avalia se o cadastro de participantes e a organização dos grupos são mantidos de forma estruturada e alinhada às necessidades do programa, independentemente da ferramenta utilizada.",
    },
    "3.4.1": {
        "text": "Os cadastros dos participantes são mantidos atualizados, incluindo entradas, saídas e movimentações internas?",
        "description": "Verifica se existe um processo para manter os cadastros atualizados durante o ciclo de vida dos participantes, com sincronização de diretórios quando aplicável.",
    },
    "3.4.3": {
        "text": "A organização segmenta os colaboradores conforme critérios como perfil, função, integração e necessidade de treinamento?",
        "description": "Verifica se a segmentação dos colaboradores permite direcionar ações aos diferentes públicos do programa, sem depender de recursos de uma plataforma específica.",
    },
}


def question_wording(question, framework_version):
    original = {"text": question.text, "description": question.description}
    return WORDING.get(question.code, original) if framework_version == "source-v1" else original
