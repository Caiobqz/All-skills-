# Maintenance / Manutenção

- Canonical data: catalog/catalog.json. Run the generator, validator and tests before merging. Documentary review is distinct from execution; experimental is an independent caution flag. Environment tags are documented discovery hints, not compatibility certificates.
- A null license is explicitly unconfirmed. License summaries and repository links are informational; inspect upstream license files and component terms. All Skills uses MIT for its original code and documentation, not third-party content.
- Scheduled link checks query GitHub metadata and approved external hosts without following redirects. Archived or redirected repositories merit manual review; transient HTTP/network failures are inconclusive. New external hosts require a deliberate allowlist change in the validator and site.
- Review metadata periodically; verify releases, license changes, maintenance status, requirements, costs and actual testing evidence. Never execute an upstream repository as part of the catalog check.

## GitHub settings requiring maintainer access

- About: "Community-curated, vendor-neutral catalog of AI skills, tools and resources for people and agents."
- Suggested topics: ai, agent-skills, llm, mcp, awesome-list, ai-agents, developer-tools, catalog.
- Pages: Settings → Pages → Deploy from a branch → main → /docs. Verify successful deployment before advertising the Pages URL.
- Enable Discussions if desired and private vulnerability reporting when available.
- Require passing Catalog integrity checks on pull requests to main when branch rules are available.
- Review the GitHub Actions schedule and results periodically.

Essas configurações dependem de acesso administrativo ao GitHub; sua presença neste arquivo não significa que foram habilitadas.
