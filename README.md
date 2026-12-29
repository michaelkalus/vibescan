<h1 align="center">
  <img src="static/favicon.svg" alt="" width="72"><br>
  Vibescan
</h1>

<p align="center"><strong>English</strong> · <a href="README.cs.md">Čeština</a></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/michaelkalus/vibescan?color=blue" alt="License: MIT"></a>
  <a href="https://github.com/michaelkalus/vibescan/releases/latest"><img src="https://img.shields.io/github/v/release/michaelkalus/vibescan" alt="Latest release"></a>
  <a href="#project-status"><img src="https://img.shields.io/badge/status-community%20project-orange" alt="Status: community project"></a>
  <a href="#what-vibescan-is-not"><img src="https://img.shields.io/badge/scope-not%20a%20penetration%20test-lightgrey" alt="Scope: not a penetration test"></a>
  <img src="https://img.shields.io/badge/python-3.12-3776ab?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/django-6.0-0c4b33?logo=django" alt="Django 6.0">
  <img src="https://img.shields.io/badge/deploy-Docker%20Compose-2496ed?logo=docker&logoColor=white" alt="Deploy: Docker Compose">
  <img src="https://img.shields.io/badge/UI-Czech-11457e" alt="User interface: Czech">
</p>

<p align="center"><strong>A quick website check for projects built with AI.</strong></p>

<p align="center">
Security headers, cookies, consent, DNS, accessibility, SEO and performance<br>
in one scan, with a score and suggestions you can hand back to your AI tool.
</p>

<p align="center">
  <a href="https://vibescan.cz">Website</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-it-checks">Checks</a> ·
  <a href="#vibe-score">Scoring</a> ·
  <a href="#production-deployment">Deployment</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

---

Vibescan is an open-source web scanner for sites built with AI tools such as
Cursor, Lovable, Bolt, Claude Code or Windsurf, and for any other site. Enter a
URL and it checks 14 areas, runs a deeper scan in a real browser and returns a
"vibe score" from 0 to 100 with concrete suggestions on what to fix.

> [!IMPORTANT]
> Vibescan is a community project, created for the AI community. It is **not a
> penetration test**, a security audit or legal advice, and a high score does
> not mean that a site is secure. See [What Vibescan is not](#what-vibescan-is-not).

The web interface, findings and guides are currently in Czech only.

## Contents

- [Features](#features)
- [What it checks](#what-it-checks)
- [What Vibescan is not](#what-vibescan-is-not)
- [Quick start](#quick-start)
- [Configuration](#configuration)
- [Production deployment](#production-deployment)
- [Vibe score](#vibe-score)
- [Development](#development)
- [Project status](#project-status)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Fast scan.** 14 modules analyze the HTTP response, HTML and DNS records.
- **Deep scan.** [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview)
  and a cookie consent check run in Chromium in the background.
- **Export for AI.** Copy or download the report as Markdown and paste it into
  your AI tool, or export it to PDF.
- **Dismissing findings.** Mark a finding as irrelevant with a reason, and the
  score is recalculated.
- **Dependency check.** Paste `requirements.txt`, `package.json` or
  `composer.json` to look up known vulnerabilities in [OSV.dev](https://osv.dev).
- **Security guide.** [Copy-paste prompts](https://vibescan.cz/guide/prompts/)
  and explanations for securing AI-built projects.

## What it checks

### Fast scan

| Area | Examples |
|---|---|
| HTTP security headers | CSP, HSTS, X-Frame-Options, Referrer-Policy, Permissions-Policy |
| HTTPS | HTTPS in use, redirect from HTTP |
| DNS and email | SPF, DMARC, DKIM, CAA, DNSSEC, `security.txt`, sensitive paths in `robots.txt` |
| HTML | Sensitive information in comments |
| Subresource Integrity | SRI on external scripts and stylesheets |
| Secrets | API keys, passwords and tokens in the page source |
| Forms | CSRF tokens, password autocomplete |
| Cookies | HttpOnly, Secure and SameSite attributes |
| Meta tags | Generator and version disclosure |
| CORS | Wildcard origin, missing `Vary` header |
| Tracking | Tracking scripts without a consent mechanism |
| Legal basics | Cookie banner, privacy policy link |
| Accessibility | Alt texts, page language, form labels, heading hierarchy, skip link, accessibility statement |
| SEO basics | Title, meta description, canonical URL, Open Graph, `h1` |

### Deep scan

- **Lighthouse:** a selected set of audits for performance, accessibility, SEO
  and best practices. When Lighthouse covers the same issue as the fast scan,
  its finding replaces the original one, so nothing is counted twice.
- **Cookie consent check:** opens the site in Chromium, looks for the cookie
  banner and tries both rejecting and accepting. It reports tracking before
  consent, a reject button that does not work, a banner without a reject option
  and tracking without any banner. It recognizes common analytics and marketing
  services; other forms of tracking, such as localStorage or fingerprinting, are
  not checked.

If the target returns a bot challenge (Cloudflare, Akamai, Imperva and similar),
the scan fails with an explanation instead of scoring the challenge page. If the
response looks like an error page, the result carries a warning.

## What Vibescan is not

- **Not a penetration test.** Vibescan looks at publicly available information.
  It does not exploit vulnerabilities, attempt to log in or test your
  application logic, permissions or server.
- **Not a complete audit.** Automated checks produce false positives and miss
  real problems. For anything handling sensitive data, have a professional
  review it.
- **Not legal advice.** The legal and accessibility findings are indicative and
  based on Czech and EU rules.

Only scan sites you own or are authorized to test. The software is provided
without any warranty, as stated in the [license](LICENSE).

## Quick start

You need Docker with Docker Compose.

```bash
git clone https://github.com/michaelkalus/vibescan.git
cd vibescan
cp .env.example .env
# edit .env, see Configuration below
docker compose up --build
```

The application runs at `http://localhost:9003`. On startup, the `web` service
applies database migrations and creates the administrator account from `.env`.

| Service | Image | Purpose |
|---|---|---|
| `db` | `postgres:16-alpine` | PostgreSQL database |
| `redis` | `redis:7-alpine` | Message broker for Celery |
| `web` | own build | Django and Gunicorn |
| `celery` | own build | Runs the scans, including Chromium (2 GB memory limit) |
| `caddy` | `caddy:2-alpine` | Reverse proxy and static files on port 9003 |

## Configuration

Settings are read from `.env`. Change at least these before the first start:

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key, a long random string |
| `DEBUG` | Set to `False` in production |
| `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` | Your domain |
| `DB_PASSWORD` | Database password |
| `REDIS_PASSWORD`, `REDIS_URL` | Redis password; it must be the same in both |
| `DJANGO_SUPERUSER_*` | Administrator account created on startup |
| `GA_ID`, `GTM_ID` | Optional Google Analytics or Tag Manager; leave empty to disable |

See [`.env.example`](.env.example) for the full list.

## Production deployment

If the server already runs Caddy for several applications, use the
`docker-compose.prod.yml` override. It turns off the bundled Caddy, tunes the
database and connects `web` to an external Docker network shared with the host's
Caddy.

```bash
# once
docker network create web

# on every deployment
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

Then point your domain to the container:

```caddyfile
example.com {
    handle_path /static/* {
        root * /path/to/static_volume
        file_server
    }
    reverse_proxy vibescan-web-1:8000
}
```

Check the container name with `docker ps`.

## Vibe score

The score is a weighted average of three categories:

| Category | Weight | Includes |
|---|---:|---|
| **Security** | 50% | Headers, HTTPS, DNS, cookies, forms, CORS, SRI, secrets, tracking, HTML, Lighthouse best practices |
| **Legal** | 30% | Cookie banner, privacy policy, accessibility for sectors covered by law |
| **SEO and performance** | 20% | SEO, meta tags, Lighthouse performance, accessibility for other sites |

Each category starts at 100 and loses points for its findings:

| Severity | Penalty |
|---|---:|
| Critical | 12 |
| Warning | 5 |
| Info | 1 |
| OK | 0 |

- Accessibility and performance can each cost at most 25 points, because one
  root cause often produces several findings.
- No category drops below 30.
- Dismissed findings are not counted.

**Accessibility** counts towards the legal category by default. It moves to SEO
when the scan finds no accessibility statement and no sign that the site belongs
to a sector covered by the European Accessibility Act (in Czechia, Act No.
424/2023 Coll.), such as e-shops, banks or transport. You can change the
classification of a scan manually.

## Development

| Part | Technology |
|---|---|
| Backend | Python 3.12, Django 6.0, Celery 5.4, PostgreSQL 16, Redis 7 |
| Frontend | HTMX, Alpine.js, Tailwind CSS |
| Deep scan | Chromium, Lighthouse 12, Node.js 22, puppeteer-core |
| Export | WeasyPrint (PDF), Markdown |

Run the tests in the container:

```bash
docker compose run --rm web pytest
```

Scanner modules live in [`scanner/modules/`](scanner/modules). Each one extends
`BaseScanModule` and returns a list of findings.

Because the scanner fetches URLs entered by users, it refuses private and
internal addresses, including after redirects, and limits the response size and
the number of scans.

## Project status

Vibescan is a community project maintained in the author's spare time, and it is
provided as is. Support is on a best-effort basis through
[GitHub issues](https://github.com/michaelkalus/vibescan/issues). Planned work is
on the [roadmap](https://vibescan.cz/roadmap/) (in Czech).

## Contributing

Bug reports, false positives and pull requests are welcome. For a wrong finding,
please include the finding's name and, if you can, the URL.

Report security issues in Vibescan itself privately, using the contact in
[`security.txt`](https://vibescan.cz/.well-known/security.txt), not in public
issues.

## License

Vibescan is released under the [MIT License](LICENSE).
