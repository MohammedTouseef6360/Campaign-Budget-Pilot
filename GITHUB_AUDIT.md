# GitHub Publish Audit

## Scope

This audit covers the project checkout before publishing to:

```text
https://github.com/MohammedTouseef6360/Campaign-Budget-Pilot.git
```

## Safe-mode rules applied

- Exclude local runtime caches: `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`.
- Exclude virtual environments: `.venv`, `venv`, `env`.
- Exclude secret files: `.env`, `.env.*`, `auth.json`, `config.toml`, `credentials.json`.
- Exclude private keys and certificates: `*.pem`, `*.key`, `id_rsa*`.
- Exclude editor/OS files: `.DS_Store`, `Thumbs.db`, `.idea`, `.vscode`.
- Keep project source, documentation, provided dataset, evaluation reports, UI templates, submission artifacts, and staged traces.

## Checks performed

- Secret-pattern scan across text files and ZIP members:
  - OpenAI project keys
  - OpenAI legacy API keys
  - GitHub personal access tokens
  - PEM/RSA/EC/OPENSSH private key headers
- Unsafe filename scan for secret/config files.
- Source validation:
  - `py code/selftest.py` passed 37/37 exact sample allocation matches.
  - Full evaluator summary remained clean before publication.
- UI template validation:
  - five templates verified,
  - no mojibake,
  - no compact label row,
  - all required backend concepts visible.

## Result

**AUDIT PASSED**: no secret-like strings or unsafe filenames were found in the publish tree.

## Notes

- GitHub CLI is not installed; Git and its configured credential helper were used.
- Repository visibility could not be verified locally without GitHub CLI/API access.
- The remote was reachable before publishing.
