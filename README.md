# All Skills

**Idioma: Português (Brasil) (atual) · [English — full catalog](README.en.md)**

[Guia de uso](USAGE.md) · [Como contribuir](CONTRIBUTING.md) · [Sugerir ferramenta](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md)

Catálogo comunitário de skills, ferramentas, bibliotecas, frameworks e recursos para inteligência artificial, desenvolvimento de software, segurança, aprendizado e criação digital.

**Para pessoas e IAs, independentemente de fornecedor ou modelo.** O All Skills ajuda estudantes, desenvolvedores, pesquisadores, criadores e equipes a descobrir recursos para suas tarefas, seja com assistentes de chat, agentes de programação, agentes autônomos, integrações via API ou modelos locais. Também pode ser consultado sem usar IA.

**Como ler:** a coluna **Tipo** separa instruções para agentes de ferramentas que executam trabalho. “Experimental” indica um candidato para teste isolado, não uma recomendação de instalação. Os links apontam para as fontes originais. Esta é uma curadoria documental, não um atestado de segurança, qualidade ou compatibilidade com todo ambiente.

## Explore por categoria

- [Desenvolvimento com agentes](#desenvolvimento-com-agentes) — 5
- [Leitura de código e contexto](#leitura-de-código-e-contexto) — 2
- [Inteligência artificial e treinamento de LLMs](#inteligência-artificial-e-treinamento-de-llms) — 1
- [Cibersegurança e auditoria](#cibersegurança-e-auditoria) — 4
- [Testes automatizados e qualidade de software](#testes-automatizados-e-qualidade-de-software) — 1
- [Desenvolvimento de jogos](#desenvolvimento-de-jogos) — 1
- [Motion design e interfaces](#motion-design-e-interfaces) — 7
- [Vídeo, composição e animação didática](#vídeo-composição-e-animação-didática) — 5
- [3D e efeitos em tempo real](#3d-e-efeitos-em-tempo-real) — 3
- [Áudio, legendas e acervo](#áudio-legendas-e-acervo) — 3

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

- **Desenvolvimento e qualidade de código:** Superpowers para depuração e verificação; Graphify quando o desafio é entender uma base grande.
- **Interface e avatar 2D:** Motion Design Skill para refinar uma microinteração; Reanimate se for preciso comparar com uma referência própria. Nenhum substitui um rig Live2D.
- **Vídeo de demonstração:** Remotion Skills para produzir um clipe; FFmpeg quando for preciso converter ou finalizar a mídia.

## Desenvolvimento com agentes

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Pacote de skills | Organiza planejamento, depuração, testes e revisão de código. | Prioridade para bugs difíceis e mudanças com risco de regressão; pode pesar em tarefas curtas. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Skill | Orienta o agente a reaproveitar o que já existe e reduzir a complexidade da solução. | Experimental. Útil para contrariar o excesso de abstrações; não é motivo para cortar testes necessários. |
| [Ruflo](https://github.com/ruvnet/ruflo) | Framework de agentes | Coordena múltiplos agentes e oferece recursos de memória e recuperação de contexto. | Experimental. Só vale avaliar quando houver tarefas realmente independentes e um fluxo simples não der conta. |
| [T3 Code](https://github.com/pingdotgg/t3code) | Plataforma de gerenciamento de agentes | Centraliza Codex, Claude Code, OpenCode e outros agentes locais em interfaces desktop, web e móvel; permite transferência de tarefas, aprovação remota, Git worktrees, revisão de diffs, commits e pull requests. | Prioridade para quem usa vários agentes e precisa acompanhar tarefas remotamente. Requer agentes instalados e autenticados; valide permissões e acesso remoto antes de adotar. Código sob licença MIT, com restrições próprias de marca. |
| [Spec Kit](https://github.com/github/spec-kit) | Toolkit de desenvolvimento orientado por especificações (SDD) | Estrutura o trabalho de agentes de programação em princípios do projeto, requisitos, planejamento, tarefas, implementação e verificação de convergência. Oferece extensões para correção de bugs e avaliação de ideias. | Use em funcionalidades complexas e projetos que exigem rastreabilidade e critérios de aceite. Requer Python 3.11+, uv e um agente compatível. Revise as especificações e os resultados de cada etapa; pode ser excessivo para mudanças pequenas. Licença MIT. |

## Leitura de código e contexto

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Skill / ferramenta | Cria um grafo consultável a partir de código e outros materiais do projeto. | Prioridade para mapear dependências em bases grandes. Confira as relações no código-fonte antes de decidir. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Biblioteca / proxy / MCP | Comprime logs, saídas de ferramentas e outros textos antes de chegarem ao modelo. | Experimental. Compare qualidade e tamanho com e sem compressão; preserve erros, IDs e informações necessárias à auditoria. |

## Inteligência artificial e treinamento de LLMs

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [MiniMind](https://github.com/jingyaogong/minimind) | Projeto educacional / implementação de LLMs | Implementa modelos leves em PyTorch, incluindo uma versão de 64 milhões de parâmetros, com pré-treinamento, SFT, LoRA, DPO, PPO, GRPO, destilação e treinamento de agentes com ferramentas. | Use para estudar a arquitetura e o treinamento de LLMs e experimentar modelos locais. A documentação indica compatibilidade com Ollama, llama.cpp e vLLM; valide desempenho, idioma e requisitos de hardware antes de adotar. Licença Apache 2.0. |

## Cibersegurança e auditoria

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Pacote de skills | Reúne 85 skills de segurança de aplicações, bug bounty, avaliação de superfície externa, validação de vulnerabilidades e elaboração de relatórios. | Experimental. Use em auditorias autorizadas e laboratórios próprios. O formato SKILL.md é compatível com Claude Code e Codex CLI segundo a documentação original; os comandos específicos do Claude não são portáveis. |
| [ARTEX](https://github.com/BaaRai/ARTEX) | Plataforma multiagente de pentest self-hosted | Coordena agentes de planejamento e execução de testes de segurança, registra evidências HTTP, organiza ativos e resultados em grafos e oferece controles de escopo, aprovação humana e isolamento. Suporta Ollama e endpoints compatíveis com OpenAI e Anthropic. | Experimental. Use em laboratórios próprios e auditorias explicitamente autorizadas, com escopo restrito, sandbox e supervisão humana. Licença AGPL-3.0. |
| [Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill) | Skill de auditoria de segurança com subagentes | Realiza revisão de segurança de código, modelagem de ameaças, revisão de mudanças em CI e investigação aprofundada de achados em sandbox. Produz relatórios com evidências, impacto, correções e verificação independente. | Experimental. Use em código próprio ou auditorias autorizadas. Requer Node.js 18+, Git e agente com subagentes. Execute em contêiner descartável ou VM, com código somente leitura e rede restrita; o kit de contêiner documenta limitações do Codex. A auditoria padrão é estática e os achados precisam ser confirmados. Considere o custo de modelos. |
| [REA — Reverse Engineer Anything](https://github.com/morluto/rea) | Ferramenta de engenharia reversa / MCP / CLI | Conecta agentes a ferramentas de análise de binários, aplicações JavaScript/Electron, .NET, Android, firmware e sites, produzindo evidências para explicar comportamentos mesmo sem código-fonte. Pode integrar Hopper, Ghidra e IDA conforme o alvo. | Experimental. Use para interoperabilidade, investigação de software próprio ou autorizado, análise defensiva e aprendizado em laboratório. Requer Node.js e, conforme o formato, um provedor de análise compatível. Respeite licenças, direitos autorais e permissões; não use para contornar controles de acesso. Código próprio do REA sob MIT, componentes externos com termos próprios. |

## Testes automatizados e qualidade de software

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Mobile Agent Testers](https://github.com/pierridotite/mobile-agent-testers) | Framework de testes exploratórios com agentes | Executa agentes Claude Code em emuladores Android e simuladores iOS via GitHub Actions, com personas, idiomas e configurações de acessibilidade diferentes; gera relatórios com capturas de tela e permite converter trajetórias Android em testes reproduzíveis com Maestro. | Experimental. Use para detectar falhas de interface, navegação, acessibilidade e regressões em aplicativos móveis. Requer configuração de credenciais e custos de modelo; runners podem ter custos conforme o plano e o repositório. Integração direta com Codex não confirmada. Licença MIT. |

## Desenvolvimento de jogos

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Guizang Game Skill](https://github.com/op7418/guizang-game-skill) | Skill para agentes de programação | Orienta a criação de jogos de ação 3D para navegador com Three.js e WebGL, incluindo planejamento, geração de assets, animação, combate, efeitos, testes visuais e empacotamento. | Experimental. Útil para protótipos web e como referência de game design. Compatibilidade com Claude Code e Codex declarada pelo autor; requer Node.js 18+ e pode depender de serviços externos de assets. Integração nativa com Roblox Studio e Luau não confirmada. Validada integralmente em um único projeto segundo o autor. Skill AGPL-3.0; assets da demonstração têm direitos reservados. |

## Motion design e interfaces

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | Skill | Orienta ritmo, transições e movimento na interface. | Primeira escolha para melhorar microinterações e expressões; não exige trocar o motor de animação. |
| [Reanimate](https://github.com/NiazMorshed2007/reanimate) | Skill | Captura e compara movimento de referências web para apoiar a recriação quadro a quadro. | Use em animações próprias ou autorizadas, quando timing e alinhamento precisam bater. |
| [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Skill | Orienta o acabamento visual de vídeos e motion graphics feitos com agentes. | Experimental. Use para revisar hierarquia visual, composição e ritmo. |
| [MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15) | Catálogo de estilos e demos | Reúne 15 abordagens de motion design com exemplos e código. | Use como referência de estilo, não como motor de animação. |
| [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) | Skill | Propõe estilos e técnicas para animar ilustrações por código. | Experimental. Bom para explorar linguagem visual de clipes. |
| [Anidoodle](https://github.com/alexgreensh/anidoodle) | Skill / ferramenta | Cria ilustrações, loops e arte interativa escritos em código. | Experimente com pequenos loops e elementos visuais independentes. |
| [Tweakpane](https://github.com/cocopon/tweakpane) | Biblioteca JavaScript | Cria painéis para ajustar parâmetros e observar valores em tempo real. | Útil para calibrar escala, duração e intensidade sem reeditar valores a cada teste. |

## Vídeo, composição e animação didática

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Remotion Skills](https://github.com/remotion-dev/skills) | Pacote de skills | Orienta a criação de vídeos programáticos com React e Remotion. | Primeira escolha para demos curtas, vídeos repetíveis e variações de conteúdo. |
| [Cinetic](https://github.com/Leonxlnx/cinetic) | Skill / fluxo de vídeo | Usa código para criar vídeos de lançamento e peças de motion design. | Alternativa para experimentar em um vídeo curto, fora da aplicação. |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Ferramenta de mídia | Converte, codifica, combina e exporta áudio e vídeo. | Ferramenta base para finalizar ou automatizar mídias. |
| [EffectCraft](https://github.com/storytold/effectcraft) | Aplicativo de composição | Ferramenta em Rust para composição visual e motion graphics. | Avalie quando precisar de uma etapa de composição separada. |
| [Manim](https://github.com/ManimCommunity/manim) | Framework Python | Cria animações matemáticas e visualizações programáticas. | Use para aulas, fórmulas e explicações, não para animar um avatar. |

## 3D e efeitos em tempo real

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Pacote de skills | Orienta modelagem, materiais, rig, animação e exportação no Blender. | Use em uma frente 3D; não substitui um rig Live2D. |
| [React Postprocessing](https://github.com/pmndrs/react-postprocessing) | Biblioteca JavaScript | Adiciona efeitos de pós-processamento em cenas React Three Fiber. | Só vale se o projeto já usa esse ecossistema e precisa de efeitos de câmera. |
| [Three.quarks](https://github.com/Alchemist0823/three.quarks) | Biblioteca JavaScript | Adiciona sistemas de partículas e efeitos visuais ao Three.js. | Use para partículas em 3D; não adicione um motor 3D só para microanimações. |

## Áudio, legendas e acervo

| Projeto | Tipo | O que faz | Quando vale usar |
| --- | --- | --- | --- |
| [Librosa](https://github.com/librosa/librosa) | Biblioteca Python | Analisa áudio e detecta eventos como batidas. | Use para marcar o ritmo; a sincronização visual fica a cargo da aplicação. |
| [WhisperX](https://github.com/m-bain/whisperX) | Ferramenta de transcrição | Transcreve e alinha palavras ao áudio, com opção de separar falantes. | Bom para legendas. Revise a transcrição e o alinhamento; timestamps não garantem precisão de milissegundos. |
| [Openverse](https://openverse.org/about) | Busca / API | Indexa imagens e áudios reutilizáveis de diversas fontes. | Use para buscar material e confirme licença e atribuição na fonte original. |

## Antes de adotar

Leia o código e a licença no projeto de origem. Teste uma ferramenta por vez, com dados de exemplo e permissões mínimas, antes de usar em um projeto real. Este catálogo não instala dependências nem redistribui código de terceiros.
