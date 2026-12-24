# Page Review

Review whether a website or application page serves the right purpose and how well its UX and UI support that purpose. The skill produces a plain-language report with numbered recommendations and separate research notes. It works with any project’s available design guidance and public sources; no Project Start standard, private document, or particular browser integration is required. It is a read-only design review, with functional testing outside its scope.

This public repository contains the same skill for **Codex** and **Claude Code**. Anyone can install it without an invitation. Recipients do not need access to the private Engineering Standards repository.

## Install in Codex

Run these commands in a terminal with a current Codex CLI:

```bash
codex plugin marketplace add btilus/page-review
```

```bash
codex plugin add page-review@projectstart-page-review
```

Start a new task and ask Codex to use Page Review on a URL or screen. The marketplace is also available to supported desktop clients.

To receive a published update:

```bash
codex plugin marketplace upgrade projectstart-page-review
```

```bash
codex plugin add page-review@projectstart-page-review
```

Start a new task. Refreshing the marketplace and reinstalling selects its current package. No scheduled updater is installed.

## Install in Claude Code

In a Claude Code session:

```text
/plugin marketplace add btilus/page-review
```

```text
/plugin install page-review@projectstart-page-review
```

Invoke `/page-review:page-review` with the page URL or ask Claude to use Page Review. In `/plugin`, open **Marketplaces**, select **projectstart-page-review**, and enable **auto-update**. Third-party marketplace auto-update is off by default. The repository is public; private Git credentials are not required.

To update immediately from a terminal:

```bash
claude plugin marketplace update projectstart-page-review
```

```bash
claude plugin update page-review@projectstart-page-review
```

Run `/reload-plugins` or start a new Claude Code session.

## One skill, two clients

`skills/page-review/` contains SKILL.md, VERSION and all seven reference guides. Both catalogs point at this same tree. The plugin manifests carry the distribution version. UPSTREAM.json records the reviewed source and digest. This package installs no hooks, servers, credentials, or background jobs.

A file or ZIP copied into a skills directory is a snapshot and does not receive plugin updates. Use the marketplace installation above when you want updates. Avoid installing a second standalone copy with the same skill name.

## Publish an update

1. Review and merge the skill change in Engineering Standards, updating its VERSION and catalog digest together.
2. Import only `skills/page-review/` from the full reviewed merge commit. Preserve its VERSION. Update UPSTREAM.json with that commit, its catalog package digest and the review URL; set both plugin manifest versions to the distribution version.
3. Run `python3 scripts/validate-package.py`, verify both clients, inspect `git diff`, commit and push this repository. The manifests must use a new version for changed published contents.

Claude Code users with auto-update enabled receive the new version through its native update mechanism. Codex users refresh their marketplace and plugin as above. Editing or merging only the upstream Standards copy does not publish a distribution update.

## Documentation

- [Codex plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [Claude Code plugin installation and updates](https://code.claude.com/docs/en/plugins/install)
