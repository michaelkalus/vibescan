{% load dependency_tags %}# Kontrola závislostí — Vibescan.cz

Nalezeno **{{ vuln_count }} zranitelností** v **{{ affected_count }} balíčcích** z celkem {{ total_deps }} zkontrolovaných.

| Balíček | Verze | CVE | Závažnost | Popis | Opravená verze |
|---------|-------|-----|-----------|-------|----------------|
{% for v in vulnerabilities %}| {{ v.package_name|md_cell }} | {{ v.package_version|md_cell }} | [{{ v.id|md_cell }}]({{ v.osv_url }}) | {{ v.severity_label }} | {{ v.summary|truncatechars:80|md_cell }} | {{ v.fixed_version|default:"—"|md_cell }} |
{% endfor %}
Oprav zranitelné balíčky aktualizací na opravenou verzi. Pokud opravená verze neexistuje, zvažte alternativní balíček.
