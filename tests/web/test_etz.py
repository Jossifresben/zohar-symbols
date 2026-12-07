"""Links out to the companion Tree of Life site (etzhachaim.netlify.app)."""
from web import etz
from web.queries import NODE_ORDER
from web.views.tree import PATHS, SEFIROT


def test_every_sefirah_and_path_has_a_target_in_both_languages():
    ten = [n for n, *_ in SEFIROT]
    for nid in ten:
        assert etz.sefirah_url(nid, "en").startswith(f"{etz.BASE}/en/tree/")
        assert etz.sefirah_url(nid, "es").startswith(f"{etz.BASE}/es/arbol/")
    assert etz.sefirah_url("sitra_ahra", "en") is None and etz.sefirah_url("ein_sof", "es") is None
    letters = {etz.path_letter(ten[a - 1], ten[b - 1], "en")["he"] for a, b in PATHS}
    assert len(letters) == 22 == len(etz.PATH_LETTER)          # one distinct letter per drawn path
    assert set(etz.SEFIRAH) == set(NODE_ORDER) - {"sitra_ahra", "ein_sof"}


def test_slugs_differ_by_language():
    assert etz.sefirah_url("hokhmah", "en") == "https://etzhachaim.netlify.app/en/tree/chokhmah/"
    assert etz.sefirah_url("hokhmah", "es") == "https://etzhachaim.netlify.app/es/arbol/jojma/"
    assert etz.path_letter("binah", "keter", "es")["url"] == "https://etzhachaim.netlify.app/es/arbol/bet/"


def test_tree_page_links_letters_and_says_they_are_kircher(client):
    html = client.get("/tree").get_data(as_text=True)
    assert html.count('class="tree-letter"') == 22
    assert "/en/tree/aleph/" in html and "(1652), not the Zohar" in html
    es = client.get("/es/tree").get_data(as_text=True)
    assert "/es/arbol/alef/" in es and "Árbol de la Vida" in es


def test_sefirah_page_links_out(client):
    html = client.get("/sefirah/hesed").get_data(as_text=True)
    assert 'href="https://etzhachaim.netlify.app/en/tree/chesed/"' in html and 'rel="noopener"' in html
    assert "etzhachaim" not in client.get("/sefirah/sitra_ahra").get_data(as_text=True)
