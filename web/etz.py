"""Links out to Tree of Life · Árbol de la Vida (etzhachaim.netlify.app), the companion site.

Its slugs differ from ours (hokhmah/chokhmah/jojma), so the map is explicit. The letters on the
paths are Kircher's (1652), as that site gives them for "Kircher's tree" — not the Zohar's.
"""
BASE = "https://etzhachaim.netlify.app"
_DIR = {"en": "en/tree", "es": "es/arbol"}

# our node id -> (en slug, es slug). Sitra Aḥra and Ein Sof have no page there.
SEFIRAH = {"keter": ("keter", "keter"), "hokhmah": ("chokhmah", "jojma"), "binah": ("binah", "bina"),
           "hesed": ("chesed", "jesed"), "gevurah": ("gevurah", "guevura"), "tiferet": ("tiferet", "tiferet"),
           "netzah": ("netzach", "netsaj"), "hod": ("hod", "hod"), "yesod": ("yesod", "yesod"),
           "malkhut": ("malkhut", "maljut")}

# Kircher's path letters, keyed by the pair of sefirot the path joins:
# (en slug, es slug, Hebrew, English name, Spanish name)
_L = lambda en, es, he, n_en, n_es: (en, es, he, n_en, n_es)  # noqa: E731
PATH_LETTER = {
    ("keter", "hokhmah"): _L("aleph", "alef", "א", "Aleph", "Álef"),
    ("keter", "binah"): _L("bet", "bet", "ב", "Bet", "Bet"),
    ("keter", "tiferet"): _L("gimel", "guimel", "ג", "Gimel", "Guímel"),
    ("hokhmah", "binah"): _L("dalet", "dalet", "ד", "Dalet", "Dálet"),
    ("hokhmah", "tiferet"): _L("he", "he", "ה", "He", "He"),
    ("hokhmah", "hesed"): _L("vav", "vav", "ו", "Vav", "Vav"),
    ("binah", "tiferet"): _L("zayin", "zain", "ז", "Zayin", "Zain"),
    ("binah", "gevurah"): _L("chet", "jet", "ח", "Chet", "Jet"),
    ("hesed", "gevurah"): _L("tet", "tet", "ט", "Tet", "Tet"),
    ("hesed", "tiferet"): _L("yod", "yod", "י", "Yod", "Yod"),
    ("hesed", "netzah"): _L("kaf", "kaf", "כ", "Kaf", "Kaf"),
    ("gevurah", "tiferet"): _L("lamed", "lamed", "ל", "Lamed", "Lámed"),
    ("gevurah", "hod"): _L("mem", "mem", "מ", "Mem", "Mem"),
    ("tiferet", "netzah"): _L("nun", "nun", "נ", "Nun", "Nun"),
    ("tiferet", "yesod"): _L("samekh", "samej", "ס", "Samekh", "Sámej"),
    ("tiferet", "hod"): _L("ayin", "ayin", "ע", "Ayin", "Ayin"),
    ("netzah", "hod"): _L("pe", "pe", "פ", "Pe", "Pe"),
    ("netzah", "yesod"): _L("tsadi", "tsadi", "צ", "Tsadi", "Tsadi"),
    ("netzah", "malkhut"): _L("qof", "kof", "ק", "Qof", "Kof"),
    ("hod", "yesod"): _L("resh", "resh", "ר", "Resh", "Resh"),
    ("hod", "malkhut"): _L("shin", "shin", "ש", "Shin", "Shin"),
    ("yesod", "malkhut"): _L("tav", "tav", "ת", "Tav", "Tav"),
}


def _url(slug: str, lang: str) -> str:
    return f"{BASE}/{_DIR.get(lang, _DIR['en'])}/{slug}/"


def sefirah_url(nid: str, lang: str) -> str | None:
    s = SEFIRAH.get(nid)
    return _url(s[1] if lang == "es" else s[0], lang) if s else None


def path_letter(a: str, b: str, lang: str) -> dict | None:
    """The Kircher letter on the path between sefirot a and b (either order), with its link."""
    x = PATH_LETTER.get((a, b)) or PATH_LETTER.get((b, a))
    if not x:
        return None
    en, es, he, n_en, n_es = x
    return dict(he=he, name=n_es if lang == "es" else n_en, url=_url(es if lang == "es" else en, lang))
