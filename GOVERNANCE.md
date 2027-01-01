# How we work

How an idea or a bug becomes a release, in every Aphelion HQ project. The flow follows [React Router's](https://github.com/remix-run/react-router/blob/main/GOVERNANCE.md). Commits, branches and versions follow our own rules in `docs/github/` of each repository.

```mermaid
flowchart LR
    B[Bug report] --> R{Can we repeat it?}
    R -- no --> C[no-reproduction, closed]
    R -- yes --> A[accepting-prs]
    F[Feature request] --> D[Proposal in Discussions]
    D -- accepted --> A
    A --> P[Pull request into develop]
    P --> W[awaiting release]
    W --> T["Tag vX.Y.Z and GitHub Release"]
```

## Bugs

A bug report needs steps that someone else can repeat, starting from a fresh install. A failing test is the best report. Without such steps the issue gets `no-reproduction` and is closed. It opens again when the steps are there.

## New features

1. A feature request becomes a **proposal** in the Discussions tab of the project.
2. A maintainer accepts or declines it there and says why. For a rewrite, the behaviour of the original product counts most.
3. An accepted proposal gets an issue with the label `accepting-prs`. From then on a pull request is welcome.

A pull request for a feature without an accepted proposal is closed with a link to this page. Small fixes and docs need no proposal.

## Labels

| Label | Meaning | What happens |
| --- | --- | --- |
| `bug` | Something is broken | We try to repeat it |
| `docs` | The documentation is wrong or missing | A pull request can come right away |
| `feature-request` | A new idea | Moves to a proposal, the issue is closed |
| `support` | A question about use | Moves to Q&A, the issue is closed |
| `no-reproduction` | We cannot repeat the bug | Closed until there are steps |
| `needs-response` | We wait for the author | Closed after 10 days without an answer |
| `accepting-prs` | Agreed, and free to take | Comment that you take it |
| `good first issue` | Small, and a good start | Same |
| `awaiting release` | Fixed on `develop` | A comment names the release when it is out |

Maintainers remove `needs-response` when the answer is there.

## Pull requests and commits

- The title is a Conventional Commit, such as `fix: keep the queue after a restart`. It becomes the commit on `develop`.
- Maintainers use branches named `<PREFIX>-<number>/<type>-<description>`. From a fork any name is fine.
- Write `Fixes #12` in the description, so the issue follows the fix up to the release.

## Releases

`develop` collects the work. A `release/X.Y.Z` branch goes to `master`, which gets the tag `vX.Y.Z` and a GitHub Release. Then `master` is merged back into `develop`.

## Who decides

The maintainers of Aphelion HQ decide, in public, in the issue or proposal itself. Disagree? Say so there, with an example.
