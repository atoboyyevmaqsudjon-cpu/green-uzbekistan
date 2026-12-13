# Security Policy

## Supported versions

Security reports are currently accepted for the latest version on the default branch.

## Reporting a vulnerability

Please do not publish exploitable security details in a public issue. Use GitHub's private vulnerability reporting feature if it is enabled for this repository. Otherwise, contact the repository maintainer privately through GitHub.

Include:
- A concise description of the issue.
- Steps to reproduce, where safe.
- Potential impact.
- Any suggested mitigation.

Do not include real credentials, API keys, personal data, or information belonging to others.

## Secrets

Never commit tokens, passwords, private keys, or Streamlit secrets. If a secret is exposed, revoke or rotate it immediately and remove it from active use. Removing it from a later commit does not invalidate a leaked credential.
