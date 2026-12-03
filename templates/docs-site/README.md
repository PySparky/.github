# Astro and Starlight documentation site template

This is a starting point for repositories that own a public documentation
site. It assumes the Astro site lives at the repository root and publishes to
GitHub Pages. Adapt the site title, package name, import path, Pydocs package
configuration, base path, expected routes, and source-file filters to the
target repository.

## Files

- `package.json` pins Astro, Starlight, and starlight-pydocs. Generate and
  commit `pnpm-lock.yaml` with the pinned pnpm version after adapting it.
- `mise.toml` provides `docs:install`, `docs:dev`, `docs:build`, `docs:check`,
  and `docs:preview` tasks.
- `workflow.yml` validates pull requests and deploys the production build from
  the default branch. Copy it to `.github/workflows/docs.yml` and edit the
  watched paths to include the package's Python source and documentation.

## Required project configuration

Use Markdown and MDX in `src/content/docs/`. Preserve old route paths when
migrating content. Set Astro `site` to the published origin, use an empty
`base` for the organization homepage or `/<repository-name>` for a project
site, and keep `trailingSlash: 'always'` for Starlight routes.

Configure starlight-pydocs against the package's public Python import. Keep
signatures and parameter descriptions in docstrings and source annotations,
not in hand-maintained API tables. Pin its runner to Griffe 2.4.1, for example:

```js
runner: {
  command: ['uvx', '--python', '3.11', '--from', 'griffe==2.4.1', 'griffe'],
},
```

Use exact source commit SHAs for GitHub source links. A central portal should
check out every API source at the same SHA recorded in its manifest and used
to generate those links.

Starlight's Pagefind search and Pydocs symbol search run in the generated
static site. Do not add hosted search, a runtime server, or a database.

## Local workflow

With mise:

```sh
mise install
mise run docs:install
mise run docs:dev
mise run docs:check
mise run docs:preview
```

Without mise, install the exact tools from `mise.toml` and run the native
commands directly:

```sh
pnpm install --frozen-lockfile
pnpm dev
pnpm build
python scripts/validate_docs.py
pnpm preview
```

The target repository should provide `scripts/validate_docs.py` to check its
production routes, generated API artifacts, internal links, base-prefixed
assets, and search indexes. Add any migration-specific URL and license checks
that are needed. Do not claim a browser check or runnable example passed unless
it was actually performed.

## Pages deployment

Set the repository's Pages source to **GitHub Actions** before turning on
push-based deployment. Pull requests build and validate without publishing.
Pushes to the default branch and manual dispatches from it publish the built
`dist/` directory. The build job receives read-only contents and Pages access;
only the deploy job receives Pages write access and an OIDC token. Keep the
`github-pages` environment and concurrency group.

During a migration, keep the legacy source active until the new build passes.
Then configure Actions, dispatch one deployment, and verify production routes
and both search experiences before deleting the old site configuration.
