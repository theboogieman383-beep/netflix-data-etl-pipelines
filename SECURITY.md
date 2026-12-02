# Security and repository hygiene

This repository excludes local credentials, cloud key files, private connection profiles, database dumps, and Python virtual environments.

- Configure AWS credentials outside this repository using the AWS SDK default credential chain.
- Never commit passwords, API tokens, AWS keys, private keys, or service-account files.
- Recreate Python environments locally from `requirements.txt`; `.venv/` is ignored.
- Review staged files before committing. `.gitignore` cannot remove a secret already committed to Git history.
- If a real secret was previously pushed, rotate/revoke it and purge it from Git history using an approved history-rewrite procedure.
