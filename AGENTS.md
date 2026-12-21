# Page Review distribution

This private repository distributes the reviewed Page Review skill to invited users of Codex and Claude Code. Keep exactly one skill tree under `skills/page-review/`; both plugin catalogs load it.

Canonical skill authoring and review remain in `btilus/projectstart-engineering-standards`. Import only the exact `skills/page-review/` bytes from a merged, reviewed source; preserve its VERSION and record the full source commit in UPSTREAM.json. Never add customer data, personal records, credentials, or unrelated Standards files here.

When publishing an update, verify both plugin manifests match VERSION, run the package validator and both client catalog checks, then commit and push the reviewed package. Bump the distribution plugin version for packaging-only updates too; do not claim that an installed client has updated until its readback proves it. Keep failed validation evidence.
