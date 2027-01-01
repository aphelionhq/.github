# Contributing

Thank you for helping. This guide covers every Aphelion HQ project. If a repository has its own `CONTRIBUTING.md`, follow that one.

## Before you write code

- **Small fix** (bug, typo, docs): open a pull request directly.
- **New feature, new dependency or a changed API:** send a feature request first. It becomes a proposal in Discussions, and a pull request can follow once it is accepted.
- **Looking for work:** take an issue with `accepting-prs` or `good first issue` and say so in a comment.
- **Security problem:** do not open an issue. Follow [SECURITY.md](SECURITY.md).

How issues, labels and releases work: [GOVERNANCE.md](GOVERNANCE.md).

Many projects are rewrites of an existing product. When behaviour is unclear, the original decides. Link the original source or docs in your issue.

## Set up

1. Fork the repository and clone your fork.
2. Create a branch from the default branch (`develop` in most projects).
3. Follow "Quick Start" in the README. You need stable Rust, and PostgreSQL where the README says so.

Any branch name is fine from a fork. Maintainers use `<PREFIX>-<number>/<type>-<description>`.

## Make the change

- Keep one topic per pull request, and change only what it needs.
- Fix the cause, not the symptom. A bug fix comes with a test that fails without it.
- Keep validation, access checks and data compatibility with the original.
- Never commit secrets, customer data or real phone numbers, also not in tests or screenshots.

Run the checks before you push:

```bash
cargo fmt --check
cargo clippy --all-targets -- -D warnings
cargo test
```

Projects with a web interface list their extra checks in the README.

## Open the pull request

- Title in [Conventional Commits](https://www.conventionalcommits.org) form: `fix: keep the queue after a restart`.
- Fill in the template: what changed, why, and how you tested it.
- Add a screenshot or a short recording for anything visible.
- You may use AI tools. Say so in the pull request, and only send code you understand and have run.

A maintainer reviews it, may ask for changes, and merges it with a squash. If you hear nothing for a week, leave a comment.

## Licence

Your contribution is published under the licence of the repository you send it to.
