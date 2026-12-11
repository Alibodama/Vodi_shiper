<!-- ALIBODAMA_PROJECT_PREVIEW -->
<div align="center">
  <img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/projects/vodi-shiper.svg" width="100%" alt="Vodi shiper — ALIBODAMA project preview" />
</div>

# VodiWalker

<div align="center">

**Web-based service, subscription and configuration management**

[🇮🇷 فارسی](README.md)　|　[🇬🇧 English](README.en.md)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=flat-square&logo=fastapi)
![Version](https://img.shields.io/badge/app-27.3.0-informational?style=flat-square)

</div>

VodiWalker is a Python/FastAPI application that combines a web panel, link and subscription management, administration tools, and an optional Telegram bot. The hosting entry point is `app.py`; the web application is loaded from `main.py`.

## Features

- Web panel for links, users and subscriptions
- Service settings and usage statistics
- Optional Telegram bot integration
- TLS and public-host port configuration
- Persistent disk storage or PostgreSQL-backed file persistence
- Docker image build support

## Requirements

- Python 3.11+
- A public application port
- PostgreSQL and `DATABASE_URL` when deploying on an ephemeral filesystem

## Local setup

```bash
git clone https://github.com/Alibodama/Vodi_shiper.git
cd Vodi_shiper
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

On Windows PowerShell, activate the virtual environment with `.\.venv\Scripts\Activate.ps1`. The default local port is 8000; hosted platforms should provide their own `PORT` value.

## Environment variables

See [`env.example`](env.example) for placeholder names. Set actual values in your host's environment-variable settings or secret manager.

| Variable | Purpose |
| --- | --- |
| `PORT` | Public HTTP port; defaults to 8000 |
| `ADMIN_USERNAME` | Administrator username |
| `ADMIN_PASSWORD` | Unique administrator password |
| `SECRET_KEY` | Stable random key for password hashing and sessions |
| `PUBLIC_BASE_URL` | Public HTTPS application URL |
| `DATABASE_URL` | PostgreSQL persistence for runtime data files |
| `RAILWAY_VOLUME_MOUNT_PATH` | Persistent Railway volume path |
| `DATA_DIR` | Alternative data directory |
| `TELEGRAM_BOT_TOKEN` | Bot token, only when enabling Telegram integration |
| `TELEGRAM_ADMIN_IDS` | Telegram administrator IDs |
| `VW_TLS` / `VW_FORCE_PORT` | TLS and generated-config port options |

### Security

1. Before deployment, replace `ADMIN_PASSWORD` with a unique strong password and set a newly generated `SECRET_KEY`. Generate one with:

   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(48))"
   ```

2. Never commit real credentials to Git, README files, issues or logs.
3. Files under `data/` are runtime data and must not be committed.
4. On an ephemeral host, configure and verify `DATABASE_URL`; otherwise the persistence adapter remains disabled.
5. Previously committed runtime state and a secret file have been removed from the current branch. Older Git history may still contain them, so treat previous passwords, server tokens and keys as compromised and rotate them. If you need previous server settings, restore them only from a secure backup or persistent volume; do not recommit runtime state.

## Docker

The current Docker file is named `Dockerfile.txt`:

```bash
docker build -f Dockerfile.txt -t vodiwalker .
docker run --rm -p 8000:8000 \
  -e PORT=8000 \
  -e ADMIN_USERNAME=your-admin \
  -e ADMIN_PASSWORD=replace-this-password \
  -e SECRET_KEY=replace-with-a-long-random-value \
  vodiwalker
```

For production, inject secrets through a secret manager and keep runtime data on a persistent volume or PostgreSQL.

## Project layout

```text
.
├── app.py                 # launcher
├── main.py                # FastAPI application
├── pages.py               # panel pages
├── telegram_bot.py        # Telegram bot
├── persist_db.py          # PostgreSQL file persistence
├── requirements.txt
├── Dockerfile.txt
├── env.example            # placeholders only
└── data/                  # runtime data; ignored by Git
```

## Support

[Telegram channel](https://t.me/vodiwalkervpn03) · [Support account](https://t.me/vodiwalker02)

---

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://img.shields.io/badge/ALIBODAMA-Developer%20Portfolio-15243B?style=for-the-badge&logo=github&logoColor=white" alt="ALIBODAMA Developer Portfolio" /></a>
  <br/><br/>
  <a href="https://github.com/Alibodama">GitHub Profile</a> · <a href="https://www.youtube.com/@alibodama">YouTube</a> · <a href="https://t.me/alibodama">Telegram</a>
  <br/>
  <sub>Part of the ALIBODAMA GitHub workspace. Existing project credits, upstream notices, and license terms remain applicable.</sub>
</div>
