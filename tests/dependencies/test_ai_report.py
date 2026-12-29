"""The copy-for-AI report must be plain page content, never part of a JS expression."""
import re
from unittest.mock import patch

import pytest
from bs4 import BeautifulSoup
from django.test import Client

from dependencies.osv_client import CheckResult, Vulnerability

HOSTILE = "it's'); window.pwned=1; ('"


def _vuln(**overrides):
    data = dict(
        id="CVE-2024-1234", summary="Remote code execution",
        package_name="django", package_version="4.2.0",
        severity_score=9.8, severity_label="Critical", fixed_version="4.2.1",
        osv_url="https://osv.dev/vulnerability/CVE-2024-1234",
    )
    return Vulnerability(**{**data, **overrides})


def _soup(vuln):
    with patch("dependencies.views.check_vulnerabilities") as check:
        check.return_value = CheckResult(vulnerabilities=[vuln], last_modified=None)
        response = Client().post("/dependencies/check/", {"content": "django==4.2.0"})
    return BeautifulSoup(response.content.decode(), "html.parser")


def _report(soup):
    return soup.find(attrs={"x-ref": "report"}).get_text()


@pytest.mark.django_db
class TestAiReport:
    def test_external_text_is_not_in_any_script_attribute(self):
        soup = _soup(_vuln(summary=HOSTILE, package_version=HOSTILE))
        for tag in soup.find_all(True):
            for name, value in tag.attrs.items():
                if re.match(r"(@|:|x-|on|hx-)", name):
                    assert "window.pwned" not in str(value), f"{tag.name} {name}"

    def test_external_html_stays_text(self):
        soup = _soup(_vuln(summary="<img src=x onerror=alert(1)>"))
        assert soup.find("img") is None
        assert "<img src=x onerror=alert(1)>" in _report(soup)

    def test_report_contains_vulnerability_row(self):
        assert (
            "| django | 4.2.0 | [CVE-2024-1234](https://osv.dev/vulnerability/CVE-2024-1234)"
            " | Critical | Remote code execution | 4.2.1 |"
        ) in _report(_soup(_vuln())).splitlines()

    def test_pipe_and_newline_do_not_break_the_table(self):
        lines = _report(_soup(_vuln(summary="first\nsecond | third"))).splitlines()
        row = next(line for line in lines if line.startswith("| django"))
        assert "| first second \\| third |" in row
