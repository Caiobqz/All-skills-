# Changelog

## Catalog review and expansion - 2026-12-23

- Added 19 resources after documentary review of official GitHub documentation, license declarations, and repository status; 93 entries total with stable existing IDs.
- Checked 74 existing public links: 73 responded successfully; the automated Openverse web check was inconclusive, so its official active GitHub repository is now the primary reference. Individual media retain their own licenses.
- Added accent-insensitive discovery to CLI, read-only MCP and web search; added regression tests.
- Fixed generated-artifact line endings on Windows and extended offline CI checks to Windows. Hardened malformed-URL and compatibility-evidence validation.
- Sampled 31 higher-risk existing repository license metadata records and inspected ambiguous upstream license declarations; preserved uncertainty for Remotion Skills. Updated selected access and licensing caveats.
- No listed third-party project was installed during documentary curation; catalog integration tests use only the project's own declared test dependencies. No universal compatibility or security certification is claimed.

## Catalog foundation — 2026-12-15

- Migrated 73 existing resources into a single bilingual JSON catalog, retaining all descriptions and links.
- Added explicit license summaries, unknown values, documentary evidence status and review dates.
- Added deterministic README, JSON and llms.txt generation, offline validation, unit tests and scheduled upstream checks.
- Added a static bilingual search interface and a local read-only MCP server implementation.
- Added community conduct, security guidance and MIT license for original repository code and documentation.
- Upstream installations, individual execution, live MCP interoperability and GitHub Pages activation are not certified by this release.
