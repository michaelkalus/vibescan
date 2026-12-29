<h1 align="center">
  <img src="static/favicon.svg" alt="" width="72"><br>
  Vibescan
</h1>

<p align="center"><a href="README.md">English</a> · <strong>Čeština</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/michaelkalus/vibescan?color=blue&label=licence" alt="Licence: MIT"></a>
  <a href="https://github.com/michaelkalus/vibescan/releases/latest"><img src="https://img.shields.io/github/v/release/michaelkalus/vibescan?label=verze" alt="Poslední verze"></a>
  <a href="#stav-projektu"><img src="https://img.shields.io/badge/stav-komunitn%C3%AD%20projekt-orange" alt="Stav: komunitní projekt"></a>
  <a href="#co-vibescan-není"><img src="https://img.shields.io/badge/rozsah-nen%C3%AD%20penetra%C4%8Dn%C3%AD%20test-lightgrey" alt="Rozsah: není penetrační test"></a>
  <img src="https://img.shields.io/badge/python-3.12-3776ab?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/django-6.0-0c4b33?logo=django" alt="Django 6.0">
  <img src="https://img.shields.io/badge/nasazen%C3%AD-Docker%20Compose-2496ed?logo=docker&logoColor=white" alt="Nasazení: Docker Compose">
  <img src="https://img.shields.io/badge/rozhran%C3%AD-%C4%8De%C5%A1tina-11457e" alt="Rozhraní: čeština">
</p>

<p align="center"><strong>Rychlá kontrola webu pro projekty postavené s AI.</strong></p>

<p align="center">
Bezpečnostní hlavičky, cookies, souhlas, DNS, přístupnost, SEO a výkon<br>
v jednom skenu, se skóre a návrhy, které můžete předat zpátky svému AI nástroji.
</p>

<p align="center">
  <a href="https://vibescan.cz">Web</a> ·
  <a href="#rychlý-start">Rychlý start</a> ·
  <a href="#co-kontroluje">Kontroly</a> ·
  <a href="#vibe-score">Skóre</a> ·
  <a href="#produkční-nasazení">Nasazení</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

---

Vibescan je open-source skener webů postavených s AI nástroji, jako jsou Cursor,
Lovable, Bolt, Claude Code nebo Windsurf, i všech ostatních. Zadáte URL, Vibescan
zkontroluje 14 oblastí, spustí hlubší sken ve skutečném prohlížeči a vrátí „vibe
score“ od 0 do 100 s konkrétními návrhy, co opravit.

> [!IMPORTANT]
> Vibescan je komunitní projekt vytvořený pro komunitu kolem AI. **Není to
> penetrační test**, bezpečnostní audit ani právní poradenství a vysoké skóre
> neznamená, že je web bezpečný. Viz [Co Vibescan není](#co-vibescan-není).

Webové rozhraní, nálezy i průvodce jsou zatím jen v češtině.

## Obsah

- [Funkce](#funkce)
- [Co kontroluje](#co-kontroluje)
- [Co Vibescan není](#co-vibescan-není)
- [Rychlý start](#rychlý-start)
- [Konfigurace](#konfigurace)
- [Produkční nasazení](#produkční-nasazení)
- [Vibe score](#vibe-score)
- [Vývoj](#vývoj)
- [Stav projektu](#stav-projektu)
- [Jak přispět](#jak-přispět)
- [Licence](#licence)

## Funkce

- **Rychlý sken.** 14 modulů projde HTTP odpověď, HTML a DNS záznamy.
- **Hluboký sken.** [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview)
  a kontrola cookie lišty běží na pozadí v Chromiu.
- **Export pro AI.** Report zkopírujete nebo stáhnete jako Markdown a vložíte do
  svého AI nástroje, případně ho vyexportujete do PDF.
- **Zamítnutí nálezů.** Nález můžete s uvedením důvodu označit za nerelevantní
  a skóre se přepočítá.
- **Kontrola závislostí.** Vložte `requirements.txt`, `package.json` nebo
  `composer.json` a Vibescan vyhledá známé zranitelnosti v [OSV.dev](https://osv.dev).
- **Průvodce zabezpečením.** [Prompty ke zkopírování](https://vibescan.cz/guide/prompts/)
  a vysvětlení, jak zabezpečit projekty postavené s AI.

## Co kontroluje

### Rychlý sken

| Oblast | Příklady |
|---|---|
| Bezpečnostní HTTP hlavičky | CSP, HSTS, X-Frame-Options, Referrer-Policy, Permissions-Policy |
| HTTPS | Použití HTTPS, přesměrování z HTTP |
| DNS a e-mail | SPF, DMARC, DKIM, CAA, DNSSEC, `security.txt`, citlivé cesty v `robots.txt` |
| HTML | Citlivé informace v komentářích |
| Subresource Integrity | SRI u externích skriptů a stylů |
| Tajné údaje | API klíče, hesla a tokeny ve zdrojovém kódu stránky |
| Formuláře | CSRF tokeny, automatické vyplňování hesel |
| Cookies | Atributy HttpOnly, Secure a SameSite |
| Meta tagy | Prozrazení generátoru a jeho verze |
| CORS | Wildcard origin, chybějící hlavička `Vary` |
| Sledování | Sledovací skripty bez mechanismu souhlasu |
| Právní základy | Cookie lišta, odkaz na ochranu osobních údajů |
| Přístupnost | Alternativní texty, jazyk stránky, popisky formulářů, hierarchie nadpisů, skip link, prohlášení o přístupnosti |
| Základy SEO | Title, meta description, kanonická URL, Open Graph, `h1` |

### Hluboký sken

- **Lighthouse:** vybrané audity výkonu, přístupnosti, SEO a osvědčených postupů.
  Pokud Lighthouse najde stejný problém jako rychlý sken, jeho nález nahradí
  původní, takže se nic nepočítá dvakrát.
- **Kontrola cookie lišty:** otevře web v Chromiu, najde cookie lištu a vyzkouší
  odmítnutí i přijetí. Hlásí sledování před udělením souhlasu, nefunkční
  odmítnutí, lištu bez možnosti odmítnout a sledování zcela bez lišty. Rozpoznává
  běžné analytické a marketingové služby, jiné formy sledování (localStorage,
  fingerprinting) nekontroluje.

Pokud cílový web vrátí ochranu proti botům (Cloudflare, Akamai, Imperva a další),
sken skončí s vysvětlením a skóre se z ní nepočítá. Když odpověď vypadá jako
chybová stránka, výsledek obsahuje upozornění.

## Co Vibescan není

- **Není to penetrační test.** Vibescan pracuje s veřejně dostupnými informacemi.
  Nezneužívá zranitelnosti, nezkouší se přihlásit a netestuje logiku aplikace,
  oprávnění ani server.
- **Není to kompletní audit.** Automatické kontroly hlásí i plané poplachy
  a skutečné problémy mohou přehlédnout. Pokud pracujete s citlivými daty, svěřte
  kontrolu odborníkovi.
- **Není to právní poradenství.** Nálezy k právním náležitostem a přístupnosti
  jsou orientační a vycházejí z českých a evropských pravidel.

Skenujte jen weby, které vlastníte nebo k jejichž testování máte oprávnění.
Software je poskytován bez jakékoli záruky, viz [licence](LICENSE).

## Rychlý start

Potřebujete Docker s Docker Compose.

```bash
git clone https://github.com/michaelkalus/vibescan.git
cd vibescan
cp .env.example .env
# upravte .env, viz Konfigurace níže
docker compose up --build
```

Aplikace běží na `http://localhost:9003`. Služba `web` při startu provede migrace
databáze a vytvoří účet správce podle `.env`.

| Služba | Image | Účel |
|---|---|---|
| `db` | `postgres:16-alpine` | Databáze PostgreSQL |
| `redis` | `redis:7-alpine` | Message broker pro Celery |
| `web` | vlastní build | Django a Gunicorn |
| `celery` | vlastní build | Spouští skeny včetně Chromia (limit paměti 2 GB) |
| `caddy` | `caddy:2-alpine` | Reverzní proxy a statické soubory na portu 9003 |

## Konfigurace

Nastavení se čte z `.env`. Před prvním spuštěním změňte alespoň tyto hodnoty:

| Proměnná | Účel |
|---|---|
| `SECRET_KEY` | Tajný klíč Djanga, dlouhý náhodný řetězec |
| `DEBUG` | V produkci nastavte `False` |
| `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` | Vaše doména |
| `DB_PASSWORD` | Heslo k databázi |
| `REDIS_PASSWORD`, `REDIS_URL` | Heslo k Redisu, v obou musí být stejné |
| `DJANGO_SUPERUSER_*` | Účet správce vytvořený při startu |
| `GA_ID`, `GTM_ID` | Volitelně Google Analytics nebo Tag Manager, prázdná hodnota je vypne |

Úplný seznam je v [`.env.example`](.env.example).

## Produkční nasazení

Pokud na serveru už běží Caddy pro více aplikací, použijte override
`docker-compose.prod.yml`. Vypne přibalenou Caddy, vyladí databázi a připojí `web`
k externí Docker síti, kterou sdílí s Caddy na hostiteli.

```bash
# jednorázově
docker network create web

# při každém nasazení
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

Doménu pak nasměrujte na kontejner:

```caddyfile
example.com {
    handle_path /static/* {
        root * /path/to/static_volume
        file_server
    }
    reverse_proxy vibescan-web-1:8000
}
```

Název kontejneru si ověřte přes `docker ps`.

## Vibe score

Skóre je vážený průměr tří kategorií:

| Kategorie | Váha | Co zahrnuje |
|---|---:|---|
| **Bezpečnost** | 50 % | Hlavičky, HTTPS, DNS, cookies, formuláře, CORS, SRI, tajné údaje, sledování, HTML, osvědčené postupy z Lighthouse |
| **Právní** | 30 % | Cookie lišta, ochrana osobních údajů, přístupnost u odvětví, na která se vztahuje zákon |
| **SEO a výkon** | 20 % | SEO, meta tagy, výkon z Lighthouse, přístupnost u ostatních webů |

Každá kategorie začíná na 100 bodech a za nálezy se odečítá:

| Závažnost | Penalizace |
|---|---:|
| Kritické | 12 |
| Varování | 5 |
| Info | 1 |
| V pořádku | 0 |

- Přístupnost a výkon mohou ubrat každá nejvýš 25 bodů, protože jedna příčina
  často vyvolá několik nálezů.
- Žádná kategorie neklesne pod 30 bodů.
- Zamítnuté nálezy se nepočítají.

**Přístupnost** se ve výchozím stavu počítá do právní kategorie. Do SEO se přesune,
pokud sken nenajde prohlášení o přístupnosti ani známky toho, že web patří do
odvětví, na které se vztahuje zákon č. 424/2023 Sb. (Evropský akt o přístupnosti),
například e-shopy, banky nebo doprava. Zařazení můžete u skenu změnit ručně.

## Vývoj

| Část | Technologie |
|---|---|
| Backend | Python 3.12, Django 6.0, Celery 5.4, PostgreSQL 16, Redis 7 |
| Frontend | HTMX, Alpine.js, Tailwind CSS |
| Hluboký sken | Chromium, Lighthouse 12, Node.js 22, puppeteer-core |
| Export | WeasyPrint (PDF), Markdown |

Testy spustíte v kontejneru:

```bash
docker compose run --rm web pytest
```

Moduly skeneru jsou v [`scanner/modules/`](scanner/modules). Každý rozšiřuje
`BaseScanModule` a vrací seznam nálezů.

Skener načítá URL zadané uživateli, a proto odmítá privátní a interní adresy, a to
i po přesměrování, a omezuje velikost odpovědi a počet skenů.

## Stav projektu

Vibescan je komunitní projekt, který autor udržuje ve volném čase a poskytuje ho
tak, jak je. Podpora probíhá podle možností přes
[GitHub issues](https://github.com/michaelkalus/vibescan/issues). Plánované změny
najdete v [roadmapě](https://vibescan.cz/roadmap/).

## Jak přispět

Uvítáme hlášení chyb, planých poplachů i pull requesty. U chybného nálezu prosím
uveďte jeho název a pokud možno i URL.

Bezpečnostní problémy samotného Vibescanu hlaste soukromě přes kontakt
v [`security.txt`](https://vibescan.cz/.well-known/security.txt), ne ve veřejných
issues.

## Licence

Vibescan je vydán pod [licencí MIT](LICENSE).
