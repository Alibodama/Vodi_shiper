# Security policy

## Credentials and runtime data

- Never commit `SECRET_KEY`, administrator passwords, Telegram bot tokens, database URLs or private keys.
- Store production values in the deployment platform's secret/environment-variable manager.
- The application reads `SECRET_KEY` from the environment first. Set a stable, randomly generated value before deploying.
- Files in `data/` are runtime state. Keep them on a persistent volume or configure PostgreSQL persistence; do not store them in Git.
- If any credential was committed, rotate it even after the file has been deleted from the latest branch. Earlier commits may still contain the old value.

## Reporting

Do not publish live credentials, access URLs containing credentials, user data or session material in public issues. Share a redacted reproduction and the affected commit instead.
