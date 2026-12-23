# All Skills

<!-- Arquivo gerado por scripts/generate.py. Edite catalog/catalog.json. -->

**Dados:** [JSON](catalog/catalog.json) · [Guia para IAs](llms.txt) · [Como executar a busca local](USAGE.md#consulta-local--local-search). Todos os registros começam como revisão documental; inclusão não equivale a teste. Licenças resumidas são indicativas; consulte os termos originais.

**Idioma: Português (Brasil) (atual) · [English — full catalog](README.en.md)**

[Guia de uso](USAGE.md) · [Como contribuir](CONTRIBUTING.md) · [Sugerir ferramenta](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md)

Catálogo comunitário de skills, ferramentas, bibliotecas, frameworks e recursos para inteligência artificial, desenvolvimento de software, segurança, aprendizado e criação digital.

**Para pessoas e IAs, independentemente de fornecedor ou modelo.** O All Skills ajuda estudantes, desenvolvedores, pesquisadores, criadores e equipes a descobrir recursos para suas tarefas, seja com assistentes de chat, agentes de programação, agentes autônomos, integrações via API ou modelos locais. Também pode ser consultado sem usar IA.

**Como ler:** a coluna **Tipo** separa instruções para agentes de ferramentas que executam trabalho. “Experimental” indica um candidato para teste isolado, não uma recomendação de instalação. Os links apontam para as fontes originais. Esta é uma curadoria documental, não um atestado de segurança, qualidade ou compatibilidade com todo ambiente.

## Explore por categoria

- [Desenvolvimento com agentes](#desenvolvimento-com-agentes) — 14
- [Skills, protocolos e interoperabilidade](#skills-protocolos-e-interoperabilidade) — 10
- [Leitura de código e contexto](#leitura-de-código-e-contexto) — 3
- [Inteligência artificial e treinamento de LLMs](#inteligência-artificial-e-treinamento-de-llms) — 4
- [Memória, busca e processamento de documentos](#memória-busca-e-processamento-de-documentos) — 8
- [Avaliação e observabilidade de IA](#avaliação-e-observabilidade-de-ia) — 5
- [Execução local e interfaces de IA](#execução-local-e-interfaces-de-ia) — 5
- [Cibersegurança e auditoria](#cibersegurança-e-auditoria) — 9
- [Testes automatizados e qualidade de software](#testes-automatizados-e-qualidade-de-software) — 6
- [Ciência, pesquisa e análise de dados](#ciência-pesquisa-e-análise-de-dados) — 3
- [Desenvolvimento de jogos](#desenvolvimento-de-jogos) — 2
- [Motion design e interfaces](#motion-design-e-interfaces) — 7
- [Vídeo, composição e animação didática](#vídeo-composição-e-animação-didática) — 6
- [3D e efeitos em tempo real](#3d-e-efeitos-em-tempo-real) — 3
- [Criação generativa com IA](#criação-generativa-com-ia) — 2
- [Áudio, legendas e acervo](#áudio-legendas-e-acervo) — 4
- [Conhecimento e documentação para IA](#conhecimento-e-documentação-para-ia) — 2


## Use e participe / Use and contribute

O catálogo é aberto à consulta pública e recebe sugestões da comunidade. Não é necessário instalar nada para começar.

| Quero... | Acesso |
| --- | --- |
| Escolher e testar uma ferramenta | [Guia de uso / Usage guide](USAGE.md) |
| Usar o catálogo com qualquer assistente ou agente de IA | [Prompt reutilizável e formas de uso](USAGE.md#usar-com-inteligência-artificial) |
| Sugerir uma nova skill ou ferramenta | [Abrir sugestão / Suggest a tool](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md) |
| Corrigir uma informação | [Reportar correção / Report a correction](https://github.com/Caiobqz/All-skills-/issues/new?template=catalog-correction.md) |
| Contribuir via pull request | [Guia de contribuição / Contributing](CONTRIBUTING.md) |

Relatos de testes, requisitos de compatibilidade e limitações são especialmente úteis. As sugestões passam por revisão do mantenedor. Se o catálogo for útil, considere dar uma estrela para acompanhá-lo.

**English:** All Skills is a community-curated, vendor-neutral directory of AI skills, tools, libraries, frameworks and resources for learners, developers, researchers, creators and teams. Use it with chat assistants, coding agents, autonomous agents, APIs or local models, or browse it yourself. Direct execution and integration depend on each environment; listing does not imply universal compatibility. Browse the categories below, read the upstream documentation and test candidates safely. English contributions are welcome. See the [usage guide](USAGE.md#english) and [contribution guide](CONTRIBUTING.md#english). Read the [complete English catalog](README.en.md).

## Para diferentes ambientes de IA

| Ambiente | Como aproveitar o catálogo |
| --- | --- |
| Assistentes de chat (ChatGPT, Claude, Gemini, entre outros) | Consultar o catálogo, comparar opções, estudar conceitos e planejar tarefas; fornecer trechos quando não houver acesso ao GitHub. |
| Agentes de programação (Codex, Claude Code, GitHub Copilot, Cursor, OpenCode, entre outros) | Avaliar skills, bibliotecas e ferramentas para implementar, revisar e testar código. |
| Modelos locais e agentes personalizados (por exemplo, runtimes Ollama e llama.cpp) | Selecionar recursos para integração, execução local, treinamento e experimentação conforme o suporte do ambiente. |
| Agentes multimodais, sistemas multiagente e automações via API | Identificar componentes para fluxos de trabalho de texto, imagem, áudio, vídeo e ferramentas externas. |
| Pessoas sem assistente de IA | Consultar diretamente os links, aprender e escolher ferramentas para seus projetos. |

Os nomes acima são exemplos de ambientes de uso, não uma lista de integrações homologadas. Uma skill pode exigir um formato específico; MCP exige cliente e servidor compatíveis; bibliotecas e aplicativos podem funcionar sem IA. Não é necessário instalar o catálogo inteiro nem adotar uma plataforma específica.

## Por onde começar

- **Engenharia de software:** Superpowers para depuração, Graphify ou ast-grep para entender código, Ruff e pytest para verificar alterações Python.
- **Interoperabilidade:** Agent Skills e ACP como padrões; FastMCP e MCP Inspector para construir e testar integrações.
- **Avaliação e segurança:** Promptfoo, DeepEval ou Inspect AI para testes de comportamento; Gitleaks e Bandit para revisão de código. Nenhuma ferramenta substitui validação humana.
- **Dados e pesquisa:** marimo para experimentos reproduzíveis, Polars para tabelas e pgvector para busca vetorial no PostgreSQL.
- **Criação digital:** Motion Design Skill para microinterações e FFmpeg para finalizar mídias; confira licenças e requisitos antes de usar.

## Desenvolvimento com agentes

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Pacote de skills | Organiza planejamento, depuração, testes e revisão de código. | Prioridade para bugs difíceis e mudanças com risco de regressão; pode pesar em tarefas curtas. | MIT |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Skill | Orienta o agente a reaproveitar o que já existe e reduzir a complexidade da solução. | Experimental. Útil para contrariar o excesso de abstrações; não é motivo para cortar testes necessários. | MIT |
| [Ruflo](https://github.com/ruvnet/ruflo) | Framework de agentes | Coordena múltiplos agentes e oferece recursos de memória e recuperação de contexto. | Experimental. Só vale avaliar quando houver tarefas realmente independentes e um fluxo simples não der conta. | MIT |
| [T3 Code](https://github.com/pingdotgg/t3code) | Plataforma de gerenciamento de agentes | Centraliza Codex, Claude Code, OpenCode e outros agentes locais em interfaces desktop, web e móvel; permite transferência de tarefas, aprovação remota, Git worktrees, revisão de diffs, commits e pull requests. | Prioridade para quem usa vários agentes e precisa acompanhar tarefas remotamente. Requer agentes instalados e autenticados; valide permissões e acesso remoto antes de adotar. Código sob licença MIT, com restrições próprias de marca. | MIT (separate trademark terms) |
| [Spec Kit](https://github.com/github/spec-kit) | Toolkit de desenvolvimento orientado por especificações (SDD) | Estrutura o trabalho de agentes de programação em princípios do projeto, requisitos, planejamento, tarefas, implementação e verificação de convergência. Oferece extensões para correção de bugs e avaliação de ideias. | Use em funcionalidades complexas e projetos que exigem rastreabilidade e critérios de aceite. Requer Python 3.11+, uv e um agente compatível. Revise as especificações e os resultados de cada etapa; pode ser excessivo para mudanças pequenas. Licença MIT. | MIT |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Framework Python para agentes | Cria agentes com saídas tipadas, ferramentas e integrações com diferentes modelos. | Use em aplicações Python que precisam de contratos de dados e integração com múltiplos provedores. Requer ambiente Python e acesso ao modelo escolhido; valide chamadas de ferramentas. MIT. | MIT |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Framework de orquestração | Organiza agentes em grafos de execução com estado, persistência e retomada. | Use em fluxos longos com etapas, aprovação humana e recuperação de falhas. Avalie complexidade e persistência antes de produção. MIT. | MIT |
| [Smolagents](https://github.com/huggingface/smolagents) | Biblioteca Python de agentes | Permite criar agentes leves que utilizam ferramentas e podem executar código. | Experimental. Útil para prototipagem e aprendizado; isole execução de código, restrinja ferramentas e valide o modelo. Apache 2.0. | Apache-2.0 |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Agente de IA | Integra ferramentas, memória persistente, skills e automações. | Experimental. Avalie para assistentes personalizados; restrinja ferramentas, rede, dados e credenciais. Consulte os termos e requisitos de modelos e integrações. | MIT (core); component and third-party terms vary |
| [OpenClaw](https://github.com/openclaw/openclaw) | Assistente self-hosted | Conecta agentes a canais de comunicação e ferramentas externas. | Experimental. Use para assistentes pessoais em ambiente controlado; configure autenticação, permissões e isolamento. MIT. | MIT |
| [Multica](https://github.com/multica-ai/multica) | Workspace para agentes | Centraliza tarefas e colaboração entre pessoas e agentes de programação em um quadro compartilhado. | Experimental. Use para coordenar equipes e agentes compatíveis; revise acesso remoto, credenciais e licença da versão. | Multica License (Apache-2.0 plus additional conditions; separate enterprise terms) |
| [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) | Agente de programação | Usa uma arquitetura de modelo de linguagem recursivo e ambiente de execução persistente para tarefas longas. | Experimental. Avalie tarefas isoladas com orçamento e aprovação humana. O agente pode executar Python e comandos com permissões do usuário; revise scripts, credenciais e limites do sandbox. | MIT |
| [Cloudflare OS](https://github.com/cloudflare/cloudflare-os) | Workspace de produtividade com IA | Plataforma baseada em Cloudflare Workers para documentos, aplicativos e agentes com contexto organizacional. | Experimental. Avalie para fluxos de equipe; requer infraestrutura e configuração de acesso, custos e privacidade. Apache 2.0. | Apache-2.0 |
| [Orca](https://github.com/stablyai/orca) | IDE e plataforma de orquestração de agentes | Gerencia agentes de programação em chat ou terminal, com worktrees Git paralelas, coordenação de agentes, revisão de diffs, automações, bots e execução local ou remota. Oferece aplicativo móvel de acompanhamento e integrações com GitHub, Linear e Slack. | Experimental. Use para coordenar tarefas em múltiplos agentes e máquinas, com revisão humana. Disponível para Windows, macOS e Linux, com aplicativo iOS e Android. Requer agentes CLI instalados e autenticados conforme o fluxo; bots documentados usam Claude Code ou Codex. Revise permissões, telemetria, credenciais, custos e acesso remoto. Worktrees não substituem sandbox. | MIT |

## Skills, protocolos e interoperabilidade

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Agent Skills](https://github.com/agentskills/agentskills) | Especificação de skills | Define formato e documentação para skills reutilizáveis, incluindo instruções e recursos associados. | Use como referência para criar skills portáveis; cada cliente precisa implementar o padrão e pode oferecer capacidades diferentes. Apache 2.0. | Apache-2.0 |
| [Anthropic Skills](https://github.com/anthropics/skills) | Coleção de skills | Reúne exemplos de fluxos para documentos, design, desenvolvimento e outras atividades no sistema de skills do Claude. | Use como referência ou em clientes compatíveis após revisão de scripts e requisitos. Nem todas as skills são portáveis; licenças variam por pasta, incluindo exemplos Apache 2.0 e skills com termos próprios. | Mixed; check individual skill license |
| [MCP Servers](https://github.com/modelcontextprotocol/servers) | Implementações de referência MCP | Demonstra como servidores MCP disponibilizam ferramentas e recursos a clientes compatíveis. | Use para aprender e desenvolver integrações. São exemplos educacionais, não soluções prontas para produção; restrinja permissões e verifique cada servidor. Apache 2.0 para novas contribuições e MIT para código anterior. | Apache-2.0 (new contributions), MIT (existing code) |
| [LiteLLM](https://github.com/BerriAI/litellm) | Gateway e SDK de IA | Unifica acesso a diferentes APIs de modelos, com roteamento, acompanhamento de custos e controles de uso. | Use quando precisar alternar provedores ou centralizar chamadas. Requer configuração de credenciais e políticas de dados; funcionalidades comerciais têm termos próprios. Confira a licença da versão. | Mixed; check version and commercial terms |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | Coleção de skills | Reúne instruções de engenharia de software para planejamento, testes e qualidade de código. | Use como referência em agentes compatíveis com o formato; revise instruções, dependências e adequação ao projeto. MIT. | MIT |
| [Vercel Skills CLI](https://github.com/vercel-labs/skills) | CLI de gerenciamento de skills | Descobre, instala, lista e atualiza skills de agentes, com arquivo de bloqueio de versões e hashes. | Experimental. Use para organizar skills em projetos e clientes compatíveis. Revise cada fonte, scripts, escopo de instalação e versão antes de instalar. | MIT |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | Coleção de skills | Reúne orientações para React, Next.js, React Native, acessibilidade e revisão de interfaces web. | Experimental. Use para revisar interface e desempenho. Skills de deploy podem requerer credenciais e autorização separada. | MIT declared in README; license file unconfirmed |
| [FastMCP](https://github.com/PrefectHQ/fastmcp) | Framework MCP | Cria servidores e clientes MCP em Python, expondo ferramentas, recursos e prompts com contratos estruturados. | Use para desenvolver integrações com clientes MCP. Restrinja funções, credenciais e rede; valide transporte e autorização. | Apache-2.0 |
| [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | Ferramenta de teste MCP | Inspeciona servidores, recursos, ferramentas e chamadas do protocolo MCP por interface e CLI. | Use para depurar servidores próprios em ambiente isolado; confira autenticação, parâmetros e versões de transporte. | Apache-2.0 (new code); MIT (some prior code); CC-BY-4.0 (docs) |
| [Agent Client Protocol (ACP)](https://github.com/agentclientprotocol/agent-client-protocol) | Especificação de protocolo | Padroniza a comunicação entre editores de código e agentes de programação, separando interface e runtime. | Use ao desenvolver integrações entre IDEs e agentes. Verifique a versão implementada, permissões de arquivos e aprovação de ações. | Apache-2.0 |

## Leitura de código e contexto

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Skill / ferramenta | Cria um grafo consultável a partir de código e outros materiais do projeto. | Prioridade para mapear dependências em bases grandes. Confira as relações no código-fonte antes de decidir. | Apache-2.0 |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Biblioteca / proxy / MCP | Comprime logs, saídas de ferramentas e outros textos antes de chegarem ao modelo. | Experimental. Compare qualidade e tamanho com e sem compressão; preserve erros, IDs e informações necessárias à auditoria. | Apache-2.0 |
| [ast-grep](https://github.com/ast-grep/ast-grep) | Busca estrutural / CLI | Localiza, verifica e reescreve padrões de código pela árvore sintática, em vez de apenas texto. | Use para refatorações e regras repetíveis; confira correspondências e diffs antes de aplicar mudanças em massa. | MIT |

## Inteligência artificial e treinamento de LLMs

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [MiniMind](https://github.com/jingyaogong/minimind) | Projeto educacional / implementação de LLMs | Implementa modelos leves em PyTorch, incluindo uma versão de 64 milhões de parâmetros, com pré-treinamento, SFT, LoRA, DPO, PPO, GRPO, destilação e treinamento de agentes com ferramentas. | Use para estudar a arquitetura e o treinamento de LLMs e experimentar modelos locais. A documentação indica compatibilidade com Ollama, llama.cpp e vLLM; valide desempenho, idioma e requisitos de hardware antes de adotar. Licença Apache 2.0. | Apache-2.0 |
| [Unsloth](https://github.com/unslothai/unsloth) | Ferramentas de treinamento e execução | Facilita fine-tuning e experimentação com modelos, incluindo LLMs. | Use para treinamento com dados autorizados; confira GPU, backend, memória e métodos disponíveis. Apache 2.0; modelos e serviços podem ter termos próprios. | Apache-2.0 |
| [Transformers](https://github.com/huggingface/transformers) | Biblioteca de aprendizado de máquina | Oferece arquiteturas e interfaces para treinamento e inferência de modelos de texto, visão, áudio e multimodais. | Use para pesquisa e integração de modelos; verifique dependências, hardware, licença dos pesos e segurança de código remoto. Apache 2.0. | Apache-2.0 |
| [DSPy](https://github.com/stanfordnlp/dspy) | Framework Python de programação de LMs | Compõe módulos de IA e otimiza instruções e exemplos com métricas definidas para a tarefa. | Experimental. Use quando há dados de avaliação e métricas confiáveis. Separe dados de otimização e teste, limite custos de inferência. | MIT |

## Memória, busca e processamento de documentos

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Mem0](https://github.com/mem0ai/mem0) | Camada de memória para IA | Extrai, organiza e recupera informações persistentes para agentes e aplicações. | Experimental. Use para personalização e continuidade; teste precisão, exclusão, isolamento por usuário e privacidade. Requer configuração de modelo e armazenamento. Apache 2.0. | Apache-2.0 |
| [Qdrant](https://github.com/qdrant/qdrant) | Banco de dados vetorial | Armazena vetores e metadados e realiza buscas por similaridade com filtros. | Use em RAG e recuperação semântica; requer embeddings compatíveis e configuração de armazenamento e acesso. Apache 2.0. | Apache-2.0 |
| [Docling](https://github.com/docling-project/docling) | Biblioteca de processamento de documentos | Converte documentos, incluindo PDFs, em estruturas úteis para aplicações de IA, preservando elementos de layout conforme o formato. | Use em pipelines RAG e extração de tabelas e texto. Valide OCR, ordem de leitura, tabelas e requisitos de modelos. MIT. | MIT |
| [MarkItDown](https://github.com/microsoft/markitdown) | Conversor de documentos Python | Converte arquivos e documentos de escritório em Markdown para leitura e processamento. | Use para preparar conteúdo textual para assistentes; formatos e dependências variam, e conversão pode perder layout. MIT. | MIT |
| [GBrain](https://github.com/garrytan/gbrain) | Base de conhecimento para agentes | Organiza conhecimento persistente e recuperação de contexto, com foco em OpenClaw e Hermes. | Experimental. Compare recuperação, atualização e exclusão de dados; confirme requisitos de integração e armazenamento. MIT. | MIT |
| [OpenViking](https://github.com/volcengine/OpenViking) | Banco de contexto para agentes | Unifica memória, conhecimento para RAG e skills em uma estrutura de contexto. | Experimental. Avalie relevância da recuperação, isolamento, retenção e dependências de modelos. AGPL-3.0. | AGPL-3.0 |
| [Hindsight](https://github.com/hindsightai/hindsight) | Sistema de memória de agentes | Armazena e recupera conhecimento e experiências para apoiar continuidade de agentes. | Experimental. Teste atribuição de fontes, memória incorreta, exclusão, privacidade e custos de inferência. MIT. | MIT |
| [pgvector](https://github.com/pgvector/pgvector) | Extensão PostgreSQL | Adiciona tipos vetoriais, distâncias e índices para buscas por similaridade dentro do PostgreSQL. | Use em recuperação semântica junto a dados relacionais. Meça relevância, latência e custo de índices; proteja dados e migrações. | PostgreSQL License |

## Avaliação e observabilidade de IA

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Ferramenta de avaliação de IA | Compara prompts, modelos, agentes e pipelines RAG; integra testes de regressão e avaliações de segurança ao CI. | Use para estabelecer critérios mensuráveis de qualidade e segurança em ambientes autorizados. Controle custos e dados enviados aos provedores. MIT. | MIT |
| [Langfuse](https://github.com/langfuse/langfuse) | Plataforma de observabilidade de IA | Registra traces, métricas, avaliações e versões de prompts para acompanhar aplicações e agentes. | Use para investigar latência, custos e qualidade. Configure retenção, mascaramento de dados e controle de acesso; hospedagem própria ou cloud. MIT exceto diretórios ee, com termos próprios. | MIT (except ee directories) |
| [DeepEval](https://github.com/confident-ai/deepeval) | Framework de avaliação de LLMs | Mede saídas, agentes, chamadas de ferramentas e fluxos RAG com métricas e testes em Python. | Experimental. Use para regressões de comportamento. Valide rubricas, juízes, falsos positivos, privacidade e custos de modelos. | Apache-2.0 |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Framework de avaliação de IA | Organiza tarefas, conjuntos de dados, solvers, ferramentas e critérios de pontuação para avaliações de modelos e agentes. | Experimental. Use para avaliações reproduzíveis e diálogos de múltiplos turnos. Use sandbox e dados autorizados. | MIT |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | Observabilidade e avaliação de IA | Registra traces de aplicações e agentes com instrumentação OpenTelemetry, anotações e experimentos de avaliação. | Experimental. Use para investigar falhas de execução e qualidade. Configure retenção, mascaramento, acesso e telemetria. | Elastic License 2.0 (server); Apache-2.0 (documented client/instrumentation components) |

## Execução local e interfaces de IA

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | Runtime de modelos de IA | Facilita obter e executar modelos de linguagem localmente e disponibilizá-los por API. | Use para protótipos locais; confira memória, aceleração, contexto e suporte a ferramentas de cada modelo. Runtime MIT; pesos têm licenças próprias. | MIT |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Motor de inferência C/C++ | Executa modelos de linguagem, incluindo versões quantizadas, em diferentes plataformas e backends. | Use para controle fino de inferência local. Verifique formato GGUF, suporte a hardware e recursos do modelo. MIT; licenças dos pesos variam. | MIT |
| [Open WebUI](https://github.com/open-webui/open-webui) | Interface de IA self-hosted | Oferece interface de conversa e integrações com Ollama e APIs compatíveis com OpenAI. | Use para acesso a modelos locais ou remotos; configure autenticação, privacidade e rede. Licença Open WebUI exige preservar a marca, com contribuições anteriores sob termos originais. | Open WebUI License (branding conditions; prior code under original terms) |
| [vLLM](https://github.com/vllm-project/vllm) | Motor de inferência e serving | Executa e serve LLMs com foco em throughput e eficiência de memória. | Use para servir modelos em ambientes compatíveis; confira GPU, drivers, quantização e requisitos de memória. Apache 2.0; pesos têm termos próprios. | Apache-2.0 |
| [SGLang](https://github.com/sgl-project/sglang) | Framework de serving | Oferece infraestrutura de inferência para modelos de linguagem e multimodais. | Use para avaliar desempenho e concorrência de serving; confirme suporte de hardware, modelos e dependências. Apache 2.0. | Apache-2.0 |

## Cibersegurança e auditoria

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Pacote de skills | Reúne 85 skills de segurança de aplicações, bug bounty, avaliação de superfície externa, validação de vulnerabilidades e elaboração de relatórios. | Experimental. Use em auditorias autorizadas e laboratórios próprios. O formato SKILL.md é compatível com Claude Code e Codex CLI segundo a documentação original; os comandos específicos do Claude não são portáveis. | MIT |
| [ARTEX](https://github.com/BaaRai/ARTEX) | Plataforma multiagente de pentest self-hosted | Coordena agentes de planejamento e execução de testes de segurança, registra evidências HTTP, organiza ativos e resultados em grafos e oferece controles de escopo, aprovação humana e isolamento. Suporta Ollama e endpoints compatíveis com OpenAI e Anthropic. | Experimental. Use em laboratórios próprios e auditorias explicitamente autorizadas, com escopo restrito, sandbox e supervisão humana. Licença AGPL-3.0. | AGPL-3.0 |
| [Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill) | Skill de auditoria de segurança com subagentes | Realiza revisão de segurança de código, modelagem de ameaças, revisão de mudanças em CI e investigação aprofundada de achados em sandbox. Produz relatórios com evidências, impacto, correções e verificação independente. | Experimental. Use em código próprio ou auditorias autorizadas. Requer Node.js 18+, Git e agente com subagentes. Execute em contêiner descartável ou VM, com código somente leitura e rede restrita; o kit de contêiner documenta limitações do Codex. A auditoria padrão é estática e os achados precisam ser confirmados. Considere o custo de modelos. | MIT |
| [REA — Reverse Engineer Anything](https://github.com/morluto/rea) | Ferramenta de engenharia reversa / MCP / CLI | Conecta agentes a ferramentas de análise de binários, aplicações JavaScript/Electron, .NET, Android, firmware e sites, produzindo evidências para explicar comportamentos mesmo sem código-fonte. Pode integrar Hopper, Ghidra e IDA conforme o alvo. | Experimental. Use para interoperabilidade, investigação de software próprio ou autorizado, análise defensiva e aprendizado em laboratório. Requer Node.js e, conforme o formato, um provedor de análise compatível. Respeite licenças, direitos autorais e permissões; não use para contornar controles de acesso. Código próprio do REA sob MIT, componentes externos com termos próprios. | MIT (REA-authored code; third-party terms vary) |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Scanner de segredos | Detecta possíveis credenciais, tokens e outros segredos em arquivos e histórico Git. | Use em pre-commit e CI de projetos próprios. Revise falsos positivos e revogue segredos realmente expostos; não publique achados sensíveis. MIT. | MIT |
| [Trivy](https://github.com/aquasecurity/trivy) | Scanner de segurança | Identifica vulnerabilidades, configurações inseguras, segredos e componentes de software em ambientes como containers e repositórios. | Use em CI e auditorias defensivas; mantenha bases de vulnerabilidades atualizadas e valide resultados e impacto. Apache 2.0. | Apache-2.0 |
| [Bandit](https://github.com/PyCQA/bandit) | Analisador estático de segurança Python | Analisa a árvore sintática do código Python para sinalizar padrões de risco conhecidos. | Use na revisão de código próprio e CI. Confirme cada achado manualmente e não trate ausência de alertas como prova de segurança. | Apache-2.0 |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Biblioteca de controles para agentes | Configura verificações de entradas, respostas e chamadas de ferramentas em aplicações com modelos de linguagem. | Experimental. Use como defesa complementar; valide evasões, falsos bloqueios, latência e políticas. Não substitui autorização no backend. | Apache-2.0 |
| [Monty](https://github.com/pydantic/monty) | Sandbox Python limitado | Executa um subconjunto de Python em um interpretador Rust, com funções externas disponibilizadas explicitamente pelo host. | Experimental. Avalie em ambiente descartável, com limites de recursos e interfaces de host mínimas. Não execute código não confiável diretamente em produção. | MIT (OSS interpreter); separate hosted-service terms |

## Testes automatizados e qualidade de software

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Mobile Agent Testers](https://github.com/pierridotite/mobile-agent-testers) | Framework de testes exploratórios com agentes | Executa agentes Claude Code em emuladores Android e simuladores iOS via GitHub Actions, com personas, idiomas e configurações de acessibilidade diferentes; gera relatórios com capturas de tela e permite converter trajetórias Android em testes reproduzíveis com Maestro. | Experimental. Use para detectar falhas de interface, navegação, acessibilidade e regressões em aplicativos móveis. Requer configuração de credenciais e custos de modelo; runners podem ter custos conforme o plano e o repositório. Integração direta com Codex não confirmada. Licença MIT. | MIT |
| [Browser Use](https://github.com/browser-use/browser-use) | Agente e biblioteca de automação web | Permite que modelos orientem ações em navegadores reais por meio de ferramentas e código. | Experimental. Use em testes próprios e automações autorizadas; limite domínios, credenciais e ações com efeitos externos. Biblioteca MIT; modelos e serviços cloud podem cobrar. | MIT |
| [Playwright](https://github.com/microsoft/playwright) | Framework de testes web | Automatiza Chromium, Firefox e WebKit com uma API comum. | Use para testes ponta a ponta reproduzíveis, inclusive sem IA. Requer instalação de navegadores e dependências do ambiente. Apache 2.0. | Apache-2.0 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Servidor MCP de automação web | Expõe funções de navegador do Playwright a clientes MCP compatíveis. | Experimental. Use em testes autorizados com agentes; restrinja navegação, dados e permissões. Não substitui testes determinísticos nem isolamento. Apache 2.0. | Apache-2.0 |
| [Ruff](https://github.com/astral-sh/ruff) | Linter e formatador Python | Identifica problemas de qualidade e padroniza código Python através de uma ferramenta rápida escrita em Rust. | Use antes de commits e em CI; revise correções automáticas e execute testes funcionais após mudanças. | MIT |
| [pytest](https://github.com/pytest-dev/pytest) | Framework de testes Python | Permite testes unitários, parametrização, fixtures e extensões para cenários de integração e regressão. | Use para reproduzir falhas e preservar comportamento em mudanças. Isole bancos, rede e credenciais nos testes. | MIT |

## Ciência, pesquisa e análise de dados

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Coleção de skills científicas | Reúne fluxos de pesquisa, análise e acesso a recursos científicos para agentes, incluindo biologia, química e medicina. | Experimental. Use para estudo e pesquisa com revisão humana; verifique fontes, dependências, credenciais, licenças de dados e reprodutibilidade. Não substitui avaliação especializada. MIT. | MIT |
| [marimo](https://github.com/marimo-team/marimo) | Notebook Python reativo | Cria notebooks armazenados como arquivos Python, com células dependentes, interação e execução como scripts. | Use em pesquisa, estudos de dados e demonstrações reproduzíveis. Revise código e dependências antes de executar notebooks. | Apache-2.0 |
| [Polars](https://github.com/pola-rs/polars) | Motor de análise de dados | Manipula tabelas e arquivos estruturados com DataFrames, consultas preguiçosas, SQL e processamento paralelo. | Use em pipelines de dados e análise exploratória. Valide tipos, resultados, memória e requisitos da versão. | MIT |

## Desenvolvimento de jogos

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Guizang Game Skill](https://github.com/op7418/guizang-game-skill) | Skill para agentes de programação | Orienta a criação de jogos de ação 3D para navegador com Three.js e WebGL, incluindo planejamento, geração de assets, animação, combate, efeitos, testes visuais e empacotamento. | Experimental. Útil para protótipos web e como referência de game design. Compatibilidade com Claude Code e Codex declarada pelo autor; requer Node.js 18+ e pode depender de serviços externos de assets. Integração nativa com Roblox Studio e Luau não confirmada. Validada integralmente em um único projeto segundo o autor. Skill AGPL-3.0; assets da demonstração têm direitos reservados. | AGPL-3.0 (skill only; demo assets reserved) |
| [Godot](https://github.com/godotengine/godot) | Motor de jogos 2D e 3D | Oferece editor, engine e ferramentas para desenvolver jogos multiplataforma. | Use para jogos independentes e protótipos; confirme requisitos das plataformas de exportação e licenças de assets. Não substitui Roblox Studio. MIT. | MIT |

## Motion design e interfaces

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | Skill | Orienta ritmo, transições e movimento na interface. | Primeira escolha para melhorar microinterações e expressões; não exige trocar o motor de animação. | MIT |
| [Reanimate](https://github.com/NiazMorshed2007/reanimate) | Skill | Captura e compara movimento de referências web para apoiar a recriação quadro a quadro. | Use em animações próprias ou autorizadas, quando timing e alinhamento precisam bater. | MIT |
| [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Skill | Orienta o acabamento visual de vídeos e motion graphics feitos com agentes. | Experimental. Use para revisar hierarquia visual, composição e ritmo. | Apache-2.0 |
| [MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15) | Catálogo de estilos e demos | Reúne 15 abordagens de motion design com exemplos e código. | Use como referência de estilo, não como motor de animação. | MIT |
| [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) | Skill | Propõe estilos e técnicas para animar ilustrações por código. | Experimental. Bom para explorar linguagem visual de clipes. | MIT |
| [Anidoodle](https://github.com/alexgreensh/anidoodle) | Skill / ferramenta | Cria ilustrações, loops e arte interativa escritos em código. | Experimente com pequenos loops e elementos visuais independentes. | Apache-2.0 |
| [Tweakpane](https://github.com/cocopon/tweakpane) | Biblioteca JavaScript | Cria painéis para ajustar parâmetros e observar valores em tempo real. | Útil para calibrar escala, duração e intensidade sem reeditar valores a cada teste. | MIT |

## Vídeo, composição e animação didática

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Remotion Skills](https://github.com/remotion-dev/skills) | Pacote de skills | Orienta a criação de vídeos programáticos com React e Remotion. | Primeira escolha para demos curtas, vídeos repetíveis e variações de conteúdo. | Não confirmada |
| [Cinetic](https://github.com/Leonxlnx/cinetic) | Skill / fluxo de vídeo | Usa código para criar vídeos de lançamento e peças de motion design. | Alternativa para experimentar em um vídeo curto, fora da aplicação. | MIT |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Ferramenta de mídia | Converte, codifica, combina e exporta áudio e vídeo. | Ferramenta base para finalizar ou automatizar mídias. | Mainly LGPL; optional GPL components; check build |
| [EffectCraft](https://github.com/storytold/effectcraft) | Aplicativo de composição | Ferramenta em Rust para composição visual e motion graphics. | Avalie quando precisar de uma etapa de composição separada. | Apache-2.0 |
| [Manim](https://github.com/ManimCommunity/manim) | Framework Python | Cria animações matemáticas e visualizações programáticas. | Use para aulas, fórmulas e explicações, não para animar um avatar. | MIT |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Editor e framework de vídeo | Cria e edita vídeos programáticos usando HTML e renderização para MP4. | Use em vídeos reproduzíveis e protótipos; confira dependências de renderização, compatibilidade do agente e direitos dos assets. Apache 2.0. | Apache-2.0 |

## 3D e efeitos em tempo real

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Pacote de skills | Orienta modelagem, materiais, rig, animação e exportação no Blender. | Use em uma frente 3D; não substitui um rig Live2D. | MIT |
| [React Postprocessing](https://github.com/pmndrs/react-postprocessing) | Biblioteca JavaScript | Adiciona efeitos de pós-processamento em cenas React Three Fiber. | Só vale se o projeto já usa esse ecossistema e precisa de efeitos de câmera. | MIT |
| [Three.quarks](https://github.com/Alchemist0823/three.quarks) | Biblioteca JavaScript | Adiciona sistemas de partículas e efeitos visuais ao Three.js. | Use para partículas em 3D; não adicione um motor 3D só para microanimações. | MIT |

## Criação generativa com IA

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Interface e backend de IA generativa | Monta fluxos de geração visual por nós, com modelos e extensões configuráveis. | Use em criação e experimentação visual; avalie GPU, memória, licenças dos modelos e segurança de nós externos. GPL-3.0; pesos e extensões têm termos próprios. | GPL-3.0 |
| [Diffusers](https://github.com/huggingface/diffusers) | Biblioteca de modelos de difusão | Disponibiliza pipelines PyTorch para geração de imagens, vídeo e áudio. | Use para integrar e experimentar modelos generativos; confira hardware, licenças dos pesos, dados e requisitos de cada pipeline. Apache 2.0. | Apache-2.0 |

## Áudio, legendas e acervo

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Librosa](https://github.com/librosa/librosa) | Biblioteca Python | Analisa áudio e detecta eventos como batidas. | Use para marcar o ritmo; a sincronização visual fica a cargo da aplicação. | ISC |
| [WhisperX](https://github.com/m-bain/whisperX) | Ferramenta de transcrição | Transcreve e alinha palavras ao áudio, com opção de separar falantes. | Bom para legendas. Revise a transcrição e o alinhamento; timestamps não garantem precisão de milissegundos. | BSD-2-Clause |
| [Openverse](https://github.com/WordPress/openverse) | Busca / API | Indexa imagens e áudios reutilizáveis de diversas fontes. | Use o buscador público em openverse.org ou a API; confirme licença e atribuição de cada item na fonte original. | MIT (repository code); separate asset licenses |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Motor de transcrição local | Executa modelos Whisper para reconhecimento de fala em C/C++, incluindo modelos quantizados e interface CLI. | Use para transcrição offline e assistentes de voz; valide idioma, precisão, requisitos de hardware e consentimento para áudio. | MIT (runtime); model terms separate |

## Conhecimento e documentação para IA

| Projeto | Tipo | O que faz | Quando vale usar | Licença (resumo) |
| --- | --- | --- | --- | --- |
| [Agent Wikis](https://agentwikis.com) | Serviço de conhecimento técnico | Organiza documentação e referências técnicas em wikis com Markdown, índice JSON, llms.txt e MCP. | Use para descoberta e consulta de referências; confirme informações nas fontes primárias. Serviço externo com conteúdo gratuito e Pro; não envie dados confidenciais. Consulte termos de uso. | External service; terms of use apply |
| [AI Garage Plugin](https://github.com/tonbistudio/aigarage-plugin) | Plugin e integração MCP | Conecta agentes aos servidores de conhecimento Agent Wikis e AI Garage, com skills de consulta. | Experimental. Use para pesquisa de referências; as consultas vão a serviços MCP hospedados. Não envie dados privados e verifique as fontes citadas e termos do conteúdo. | MIT (plugin files only); content and service terms separate |


## Antes de adotar

Leia o código e a licença no projeto de origem. Teste uma ferramenta por vez, com dados de exemplo e permissões mínimas, antes de usar em um projeto real. Este catálogo não instala dependências nem redistribui código de terceiros.
