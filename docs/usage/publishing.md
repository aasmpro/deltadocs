---
icon: lucide/upload
---

# Publishing

Start with a working site and a GitHub repository. The exported workflow builds with `deltadocs build --strict` and deploys to GitHub Pages.

## Set the site URL

Set the public address in `deltadocs.toml`, including a repository subpath when needed:

```toml
[project]
url = "https://example.github.io/my-project/"
```

This URL also supplies the links in generated `llms.txt` and `llms-full.txt` output. Check these files after building.

## Install the workflow

During setup, accept workflow installation, or export it separately:

```sh
uv run deltadocs export workflow
```

This creates `.github/workflows/deltadocs.yml` and refuses to replace an existing file. If your repository already has a workflow, review it before adding another deployment job. Exporting the file alone does not publish the site.

Commit the workflow, documentation, and `deltadocs.toml`. In the repository's **Settings → Pages**, select **GitHub Actions** as the source. Push to the default branch and inspect the Actions run for the deployment URL.

## How the workflow runs

GitHub Actions sets up Python 3.14 and installs `deltadocs==2.4.1` directly with
pip. It runs one strict documentation build without a Python version matrix.
The workflow works with projects in any language, including Rust: it does not
require `pyproject.toml`, `uv.lock`, or the project's build tools.

Pull requests run the strict build for validation. Pushes to the default branch
build the site, upload `site/`, and deploy it to GitHub Pages. Manual runs also
build the site and deploy when run on the default branch. Pushes to other
branches skip the build.

Runs are grouped by Git reference. A newer pull request run cancels an older
run for the same pull request; default-branch runs finish without cancellation.
To upgrade DeltaDocs, update the version in the workflow's pip install step.

## Validate before deployment

```sh
uv run deltadocs build --strict
```

Follow the [review checklist](validation.md#review-before-publishing). Confirm drafts are absent from production output and generated URLs use the published address. Workflow failures appear in the GitHub Actions log; fix the reported source or configuration and push again.

The exported workflow publishes documentation. Package releases use the separate [contributor release workflow](../contributing/development-and-releases.md).
