# twinge-demo

A demonstration repository for [Twinge](https://github.com/RaYYeR220/twinge).

`main` is a snapshot of [python-poetry/tomlkit](https://github.com/python-poetry/tomlkit) (MIT) at the base commit of pull request #726. The pull requests here mirror real merged tomlkit pull requests, plus a small synthetic pull request with a deliberately hollow test. Twinge's GitHub Action (`.github/workflows/twinge.yml`) runs in `remote` mode on every pull request: the workflow never checks out pull request code, it asks the Twinge server to analyse the pull request in a sandbox, and posts the verdict as a review.

Upstream repositories are never touched.
