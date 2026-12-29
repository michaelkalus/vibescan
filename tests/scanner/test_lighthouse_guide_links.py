"""Deep scan findings must link to guide sections that really exist."""
import pytest
from bs4 import BeautifulSoup
from django.test import Client

from scanner.lighthouse_audits import LIGHTHOUSE_AUDIT_MAP

# Paths stored in scans created by v1.3.0 and the section each one stands for.
STORED_PATHS = {
    "seo-zaklady": "seo-zaklady",
    "pravni-dokumenty": "pravni-dokumenty",
    "vykon-webu": "rychlost-a-indexace",
    "https-a-ssl": "ssl-https",
    "csp-headers": "http-security-headers",
    "html-validace": "html-bezpecnost",
    "zastarale-knihovny": "zavislosti-cve",
}


@pytest.mark.parametrize("url", sorted({a.fix_url for a in LIGHTHOUSE_AUDIT_MAP.values()}))
def test_fix_url_points_to_existing_section(url):
    path, _, anchor = url.partition("#")
    response = Client().get(path)
    assert response.status_code == 200
    assert BeautifulSoup(response.content, "html.parser").find(id=anchor)


@pytest.mark.parametrize("slug,anchor", STORED_PATHS.items())
def test_stored_path_redirects_to_section(slug, anchor):
    response = Client().get(f"/guide/{slug}/")
    assert response.status_code == 301
    assert response["Location"] == f"/guide/prompts/#{anchor}"


def test_unknown_guide_path_is_404():
    assert Client().get("/guide/neexistuje/").status_code == 404
