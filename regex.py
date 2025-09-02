import re
from typing import Optional, Dict, List

# Tokens que podem compor o "autor" (suporta iniciais e partículas como "von", "de", etc.)
AUTHOR_TOKEN = r'(?:[A-Z][a-z]+|[A-Z](?:\.)?|[Vv]on|[Dd]e|[Dd]a|[Dd]o|[Dd]os|[Dd]as|[Dd]el|[Ll]a|[Ll]as|[Ll]os|[Ll]e)'
AUTHOR_RE = rf'{AUTHOR_TOKEN}(?:\s+{AUTHOR_TOKEN})*'
YEAR_RE = r'\d{4}[a-z]?'                     # 1985 ou 1985b
PAGES_RE = r'\d+(?:[-–]\d+)?'                # 3, 351, 538-86, 236-237

# Conjunto de padrões (da forma mais específica para a mais genérica)
PATTERNS: List[re.Pattern] = [
    # 1) "Autor (1966: 493)" ou "Autor (1949, p. 3)"
    re.compile(
        rf'(?P<autor>{AUTHOR_RE})\s*\(\s*(?P<ano>{YEAR_RE})\s*(?:[,;]\s*)?'
        rf'(?:p{{1,2}}\.?\s*(?P<pag>{PAGES_RE})|:\s*(?P<pag2>{PAGES_RE})|[,;]\s*(?P<pag3>{PAGES_RE}))?\s*\)',
        re.IGNORECASE
    ),
    # 2) "(Autor, 1963, p.254)" ou "(Autor 1966: 493)"
    re.compile(
        rf'\(\s*(?P<autor>{AUTHOR_RE})\s*(?:,|\s)\s*(?P<ano>{YEAR_RE})\s*(?:[,;]\s*)?'
        rf'(?:p{{1,2}}\.?\s*(?P<pag>{PAGES_RE})|:\s*(?P<pag2>{PAGES_RE})|[,;]\s*(?P<pag3>{PAGES_RE}))?\s*\)',
        re.IGNORECASE
    ),
    # 3) "Autor 1957b, 372" / "Autor 1949: 3" / "Autor 1985b, p. 236" (página OBRIGATÓRIA)
    re.compile(
        rf'(?P<autor>{AUTHOR_RE})\s+(?P<ano>{YEAR_RE})\s*(?:[,;]\s*)'
        rf'(?:p{{1,2}}\.?\s*(?P<pag>{PAGES_RE})|:\s*(?P<pag2>{PAGES_RE})|(?P<pag3>{PAGES_RE}))',
        re.IGNORECASE
    ),
    # 4) "Autor 1949, p. 3" (página OPCIONAL)
    re.compile(
        rf'(?P<autor>{AUTHOR_RE})\s+(?P<ano>{YEAR_RE})\s*(?:[,;]\s*)?'
        rf'(?:p{{1,2}}\.?\s*(?P<pag>{PAGES_RE})|:\s*(?P<pag2>{PAGES_RE})|[,;]\s*(?P<pag3>{PAGES_RE}))?',
        re.IGNORECASE
    ),
    # 5) "Autor, pp. 105-6" (sem ano)
    re.compile(
        rf'\(?\s*(?P<autor>{AUTHOR_RE})\s*,?\s*p{{1,2}}\.?\s*(?P<pag>{PAGES_RE})',
        re.IGNORECASE
    ),
    # 6) "(Autor 2022)" (sem página)
    re.compile(
        rf'\(\s*(?P<autor>{AUTHOR_RE})\s+(?P<ano>{YEAR_RE})\s*\)',
        re.IGNORECASE
    ),
]

def extrai_autor_ano_pagina(citacao: str) -> Dict[str, Optional[str]]:
    """
    Extrai autor, ano e página de citações acadêmicas em diferentes formatos.
    Retorna um dicionário: {"autor": str|None, "ano": str|None, "pagina": str|None}.
    """
    if citacao is None:
        return {"autor": None, "ano": None, "pagina": None}

    s = citacao.strip().replace("–", "-")
    s = re.sub(r'\s+', ' ', s)

    best = None
    best_score = -1  # preferir matches com mais campos preenchidos
    for pat in PATTERNS:
        for m in pat.finditer(s):
            autor = m.group("autor").strip() if m.group("autor") else None
            ano = m.group("ano").strip() if m.groupdict().get("ano") else None
            pagina = None
            for key in ("pag", "pag2", "pag3"):
                if m.groupdict().get(key):
                    pagina = m.group(key).strip()
                    break
            score = (1 if autor else 0) + (1 if ano else 0) + (1 if pagina else 0)
            if score > best_score:
                best_score = score
                best = {"autor": autor, "ano": ano, "pagina": pagina}

    return best or {"autor": None, "ano": None, "pagina": None}

citacoes = [
    "Mises (1949, p.258)",
    "(Mises, 1996, pp. 538-86)",
    "(von Mises, 1963, p.254)",
    "(Mises, 1920, 121-122)",
    "(Mises 1949, 236-237)",
    "(Mises 1920, 109)",
    "(Mises 1920, p.162)",
    "(von Mises, 1949: 351)",
    "(Mises 1966: 493)",
    "Hayek (1976:71)",
    "(von Mises 1998, p. 270)",
    "Mises 1949, p. 3)",
    "Mises 1985b, p. 236",
    "Mises 1957b, 372",
    "Mises, pp. 105-6;",
    "(Mises, 1949, p. 3)",
    "(L Von Mises 1949, pp. 393)",
    "(L Von Mises 1949 , pp. 393)",
    "(C Berg 2022)"
]

for c in citacoes:
    print(c, "->", extrai_autor_ano_pagina(c))
