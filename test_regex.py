import pytest
from regex import extrai_autor_ano_pagina  # ajuste o nome do arquivo se necessário


@pytest.mark.parametrize("citacao, esperado", [
    ("Mises (1949, p.258)", {"autor": "Mises", "ano": "1949", "pagina": "258"}),
    ("(Mises, 1996, pp. 538-86)", {"autor": "Mises", "ano": "1996", "pagina": "538-86"}),
    ("(von Mises, 1963, p.254)", {"autor": "von Mises", "ano": "1963", "pagina": "254"}),
    ("(Mises, 1920, 121-122)", {"autor": "Mises", "ano": "1920", "pagina": "121-122"}),
    ("(Mises 1949, 236-237)", {"autor": "Mises", "ano": "1949", "pagina": "236-237"}),
    ("(Mises 1920, 109)", {"autor": "Mises", "ano": "1920", "pagina": "109"}),
    ("(Mises 1920, p.162)", {"autor": "Mises", "ano": "1920", "pagina": "162"}),
    ("(von Mises, 1949: 351)", {"autor": "von Mises", "ano": "1949", "pagina": "351"}),
    ("(Mises 1966: 493)", {"autor": "Mises", "ano": "1966", "pagina": "493"}),
    ("Hayek (1976:71)", {"autor": "Hayek", "ano": "1976", "pagina": "71"}),
    ("(von Mises 1998, p. 270)", {"autor": "von Mises", "ano": "1998", "pagina": "270"}),
    ("Mises 1949, p. 3)", {"autor": "Mises", "ano": "1949", "pagina": "3"}),
    ("Mises 1985b, p. 236", {"autor": "Mises", "ano": "1985b", "pagina": "236"}),
    ("Mises 1957b, 372", {"autor": "Mises", "ano": "1957b", "pagina": "372"}),
    ("Mises, pp. 105-6;", {"autor": "Mises", "ano": None, "pagina": "105-6"}),
    ("(Mises, 1949, p. 3)", {"autor": "Mises", "ano": "1949", "pagina": "3"}),
    ("(L Von Mises 1949, pp. 393)", {"autor": "L Von Mises", "ano": "1949", "pagina": "393"}),
    ("(L Von Mises 1949 , pp. 393)", {"autor": "L Von Mises", "ano": "1949", "pagina": "393"}),
    ("(C Berg 2022)", {"autor": "C Berg", "ano": "2022", "pagina": None}),
    # Casos extras
    ("Smith 2001", {"autor": "Smith", "ano": "2001", "pagina": None}),
    ("(Johnson, 2010)", {"autor": "Johnson", "ano": "2010", "pagina": None}),
    ("Weber (1905, pp. 45-47)", {"autor": "Weber", "ano": "1905", "pagina": "45-47"}),
    ("(F. Hayek 1944: 123)", {"autor": "F. Hayek", "ano": "1944", "pagina": "123"}),
    ("Keynes (1936)", {"autor": "Keynes", "ano": "1936", "pagina": None}),
])
def test_extrai_autor_ano_pagina(citacao, esperado):
    assert extrai_autor_ano_pagina(citacao) == esperado
