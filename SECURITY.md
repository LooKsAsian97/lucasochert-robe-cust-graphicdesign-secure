# Security Policy

## Project scope

NOVA AI is an educational project for defensive cybersecurity, Windows support and recovery education, secure software development, AI safety, and privacy. Practice must remain within systems the project owner owns or has explicit permission to assess.

This repository is not an offensive security toolkit. Do not use it to access, disrupt, monitor, or modify systems without authorization.

## Supported versions

The project is in an early learning and development stage. No versioned software release support schedule has been published. Training materials distinguish Windows 10 from Windows 11 and explain their different support lifecycles.

## Reporting a security concern

Please do not post passwords, API keys, access tokens, personal information, private customer data, or unredacted system logs in public issues.

For a concern about this repository, use GitHub's private vulnerability reporting feature if it is enabled. Otherwise, contact the repository owner through an appropriate private channel. Include:
- A brief description of the concern.
- The affected file or feature.
- Safe steps to reproduce using a local copy or fictional data, if possible.
- The potential impact.

Do not test the concern against systems you do not own or have permission to assess.

## Secrets accidentally committed

If a real credential is committed, treat it as exposed: revoke or rotate it with the provider promptly. Removing it from the latest file alone does not make a previously committed secret safe. Follow GitHub's documented secret-removal process and review affected services.

## Response

Reports will be reviewed by the repository owner. Please allow time for assessment and remediation. Do not publicly disclose an unresolved issue containing sensitive details.
