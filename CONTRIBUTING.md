# Como contribuir / Contributing

[Português](#português) · [English](#english)

## Português

O All Skills é um catálogo comunitário de skills, ferramentas, bibliotecas e frameworks para desenvolvimento, IA, segurança e criação digital. Sugestões, correções e relatos de testes são bem-vindos, inclusive de iniciantes. O catálogo é independente de fornecedor: contribuições para assistentes de chat, agentes de programação, modelos locais, sistemas multimodais, APIs, automações e ferramentas de uso humano são bem-vindas.

### Enviar uma contribuição

1. Confira se o projeto já está no [README](README.md) e procure Issues abertas.
2. [Sugira uma ferramenta](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md) ou [relate uma correção](https://github.com/Caiobqz/All-skills-/issues/new?template=catalog-correction.md). Não é necessário saber programar.
3. Para editar diretamente, faça um fork, crie uma branch, altere `catalog/catalog.json` e abra um pull request para `main`. Uma contribuição por projeto facilita a revisão.
4. Aguarde a revisão do mantenedor. A inclusão não é automática.

### Critérios de curadoria

- Link oficial e documentação acessível; evite duplicatas, links de afiliados e publicidade sem contexto técnico.
- Descreva o problema resolvido, tipo da ferramenta e quando ela é útil.
- Informe os ambientes, modelos, clientes ou runtimes compatíveis quando relevantes, distinguindo suporte oficial, integração comunitária e testes próprios. Não presuma compatibilidade universal.
- Informe requisitos, integrações, licença (ou indique que não foi confirmada), limitações, custos e riscos relevantes.
- Diferencie documentação do autor de experiência própria. Use **Experimental** quando a compatibilidade ou eficácia não estiver demonstrada.
- Não envie credenciais, dados privados, código de terceiros sem autorização nem instruções de exploração de sistemas sem permissão.
- Ferramentas de segurança devem ser descritas no contexto defensivo, de laboratórios e auditorias autorizadas.
- Edite apenas a fonte `catalog/catalog.json`; preserve IDs estáveis, preencha os campos PT/EN e use null para licença não confirmada. Proponha nova categoria apenas quando nenhuma servir. Execute `python -m scripts.generate`, `python -m scripts.validate_catalog` e `python -m unittest discover -s tests -v` antes do PR. READMEs, llms.txt e docs/catalog.json são gerados. Se não puder traduzir, indique no PR para revisão.

Formato: consulte [schema.json](catalog/schema.json) e uma entrada existente. A licença MIT cobre apenas código e documentação originais do All Skills; projetos, modelos e assets externos mantêm seus termos.

Ao relatar testes, informe versão/commit, sistema, agente, configuração relevante, resultado e limitações. Não é obrigatório instalar uma ferramenta para sugeri-la; deixe claro quando a avaliação foi apenas documental.

Mantenha as conversas respeitosas e técnicas. O mantenedor pode solicitar ajustes ou recusar entradas que não atendam aos critérios.

## English

All Skills is a community catalog of skills, tools, libraries and frameworks. Suggestions, corrections and test reports are welcome, regardless of AI vendor, model or platform. Chat assistants, coding agents, local models, multimodal systems, APIs, automations and manual-use tools are all within scope.

1. Check the [catalog](README.md) and existing issues for duplicates.
2. [Suggest a tool](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md) or [report a correction](https://github.com/Caiobqz/All-skills-/issues/new?template=catalog-correction.md). English submissions are welcome.
3. Alternatively, fork the repository, create a branch, edit `catalog/catalog.json` with both languages, keep stable IDs and regenerate the outputs with `python -m scripts.generate`, and open a pull request to `main`. If you cannot translate an entry, flag it in the PR for review.
4. Include an official link, purpose, practical use case, requirements, license status, limitations, costs and relevant risks. Identify supported environments, clients or runtimes where applicable; distinguish official support, community integrations and actual testing. Distinguish documented claims from actual tests. Keep unverified candidates marked Experimental.
5. Do not share secrets, personal information, unauthorized third-party code or instructions for attacking systems without permission. Be respectful.

Run `python -m scripts.validate_catalog`, `python -m scripts.generate --check` and `python -m unittest discover -s tests -v`. The MIT license covers only original repository code and documentation; upstream projects, models and assets retain their own terms.

Entries are reviewed by the maintainer. Listing is not a security audit, endorsement or guarantee of compatibility. The catalog does not redistribute the listed projects or grant rights to their code.
