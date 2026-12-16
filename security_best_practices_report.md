# Security review

The Python CLI, package configuration, and GitHub Actions workflows were reviewed for the 1.0.1 release. No general Python CLI reference was available in the security review skill; the review used the code and applicable general security practices. No network downloads of model files were performed.

## Medium

1. **Existing symlink redirection (fixed):** Repository paths could traverse an existing symlink beneath the destination and write outside it. `download_repository_file` now checks the resolved path before invoking the Hub client and has an offline regression test. This is a preflight check, not protection against a separate process changing symlinks concurrently; use a destination not writable by untrusted local users.

## Low

2. **Mutable dependencies and actions:** Runtime dependencies have minimum versions rather than locked versions, and GitHub Actions use version tags. A dependency or action update can change the code used on a future install or workflow run. Consider a separate dependency and action pinning policy if reproducible or hardened builds are required.

## Scope and limitations

The review covered input and path handling, terminal output, credentials, dependency declarations, packaging, and publishing configuration. It did not include a dependency vulnerability database scan, live downloads, exhaustive platform testing, or a formal penetration test. Hugging Face credentials are delegated to the Hub client and are not intentionally logged by the application.
