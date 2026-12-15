# All Skills

**Language: [Português (Brasil)](README.md) · English (current)**

> A community-curated, vendor-neutral directory of skills, tools, libraries, frameworks and resources for AI, software development, security, learning and digital creation.

**For people and AI systems, regardless of vendor or model.** Students, developers, researchers, creators and teams can discover resources for chat assistants, coding agents, autonomous agents, API integrations and local models, or browse without AI.

[Usage guide](USAGE.md#english) · [Contributing](CONTRIBUTING.md#english) · [Suggest a tool](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md) · [Report a correction](https://github.com/Caiobqz/All-skills-/issues/new?template=catalog-correction.md)

## Browse by category

- [Agent-assisted development](#agent-assisted-development) — 13
- [Skills, protocols and interoperability](#skills-protocols-and-interoperability) — 5
- [Code understanding and context](#code-understanding-and-context) — 2
- [Artificial intelligence and LLM training](#artificial-intelligence-and-llm-training) — 3
- [Memory, retrieval and document processing](#memory-retrieval-and-document-processing) — 7
- [AI evaluation and observability](#ai-evaluation-and-observability) — 2
- [Local inference and AI interfaces](#local-inference-and-ai-interfaces) — 5
- [Cybersecurity and auditing](#cybersecurity-and-auditing) — 6
- [Automated testing and software quality](#automated-testing-and-software-quality) — 4
- [Science, research and data analysis](#science-research-and-data-analysis) — 1
- [Game development](#game-development) — 2
- [Motion design and interfaces](#motion-design-and-interfaces) — 7
- [Video, compositing and educational animation](#video-compositing-and-educational-animation) — 6
- [3D and real-time effects](#3d-and-real-time-effects) — 3
- [Generative AI creation](#generative-ai-creation) — 2
- [Audio, subtitles and media collections](#audio-subtitles-and-media-collections) — 3
- [AI knowledge and documentation](#ai-knowledge-and-documentation) — 2

## How to read the catalog

The **Type** column distinguishes agent instructions from executable tools. **Experimental** means a candidate for isolated testing, not an installation recommendation. Links point to original projects. This is documentation-based curation, not a security certification, quality guarantee or proof of universal compatibility.

## Using different AI environments

| Environment | How to use the catalog |
| --- | --- |
| Chat assistants (ChatGPT, Claude, Gemini and others) | Compare options, learn concepts and plan tasks; provide excerpts if GitHub access is unavailable. |
| Coding agents (Codex, Claude Code, GitHub Copilot, Cursor, OpenCode and others) | Evaluate skills, libraries and tools for implementing, reviewing and testing code. |
| Local models and custom agents (e.g. Ollama and llama.cpp runtimes) | Select resources for integration, local inference, training and experimentation as supported by the environment. |
| Multimodal agents, multi-agent systems and API automation | Identify components for text, image, audio, video and external-tool workflows. |
| People without AI assistants | Follow upstream links, learn and select tools manually. |

These are examples of environments, not verified integrations. Skills may require specific formats; MCP requires compatible clients and servers; libraries and applications may work without AI. No specific platform or installation of the entire catalog is required.

## Getting started

- **Development and code quality:** Superpowers for debugging and verification; Graphify for understanding large codebases.
- **Interfaces and 2D avatars:** Motion Design Skill for microinteractions; Reanimate for comparison against owned references. Neither replaces a Live2D rig.
- **Demo videos:** Remotion Skills for creating clips; FFmpeg for media conversion and finishing.

## Agent-assisted development

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Skill package | Organizes planning, debugging, testing and code review. | Useful for difficult bugs and changes with regression risk; may be excessive for small tasks. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Skill | Guides agents to reuse existing components and reduce solution complexity. | Experimental. Helps prevent unnecessary abstractions; not a reason to skip necessary tests. |
| [Ruflo](https://github.com/ruvnet/ruflo) | Agent framework | Coordinates multiple agents and provides memory and context retrieval. | Experimental. Evaluate when tasks are genuinely independent and a simpler workflow is insufficient. |
| [T3 Code](https://github.com/pingdotgg/t3code) | Agent management platform | Centralizes Codex, Claude Code, OpenCode and other local agents across desktop, web and mobile; supports task handoffs, remote approvals, Git worktrees, diff reviews, commits and pull requests. | Useful for managing multiple agents remotely. Requires installed, authenticated agents; verify permissions and remote access. MIT code license with separate trademark restrictions. |
| [Spec Kit](https://github.com/github/spec-kit) | Specification-driven development (SDD) toolkit | Structures agent work around project principles, requirements, plans, tasks, implementation and convergence verification. Offers extensions for bug fixing and idea assessment. | Use for complex features and projects requiring traceability and acceptance criteria. Requires Python 3.11+, uv and a compatible agent. Review every stage; may be excessive for small changes. MIT license. |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Python agent framework | Builds agents with typed outputs, tools and integrations with multiple models. | Use for Python applications requiring data contracts and multiple providers. Requires Python and access to the chosen model; verify tool calling. MIT. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Orchestration framework | Organizes agents into execution graphs with state, persistence and resumption. | Use for long workflows with multiple steps, human approval and recovery. Evaluate complexity and persistence before production. MIT. |
| [Smolagents](https://github.com/huggingface/smolagents) | Python agent library | Builds lightweight agents that use tools and can execute code. | Experimental. Useful for prototyping and learning; isolate code execution, restrict tools and validate the model. Apache 2.0. |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | AI agent | Integrates tools, persistent memory, skills and automation. | Experimental. Evaluate for custom assistants; restrict tools, networking and data access. Check model requirements and version-specific license. |
| [OpenClaw](https://github.com/openclaw/openclaw) | Self-hosted assistant | Connects agents to communication channels and external tools. | Experimental. Use for personal assistants in controlled environments; configure authentication, permissions and isolation. MIT. |
| [Multica](https://github.com/multica-ai/multica) | Agent workspace | Centralizes tasks and collaboration between people and coding agents on a shared board. | Experimental. Use to coordinate teams and compatible agents; review remote access, credentials and version-specific license. |
| [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) | Coding agent | Uses a recursive language model architecture and persistent execution environment for long-running tasks. | Experimental. Evaluate in isolated tasks with budgets, execution limits and human approval. Check license and provider support. |
| [Cloudflare OS](https://github.com/cloudflare/cloudflare-os) | AI productivity workspace | Cloudflare Workers-based platform for documents, apps and agents using organizational context. | Experimental. Evaluate for team workflows; requires infrastructure and access, cost and privacy configuration. Apache 2.0. |

## Skills, protocols and interoperability

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Agent Skills](https://github.com/agentskills/agentskills) | Skills specification | Defines a format and documentation for reusable skills, including instructions and associated resources. | Use as a reference for portable skills; each client must implement the standard and may offer different capabilities. Apache 2.0. |
| [Anthropic Skills](https://github.com/anthropics/skills) | Skill collection | Provides example workflows for documents, design, development and other tasks in Claude's skills system. | Use as a reference or with compatible clients after reviewing scripts and requirements. Not all skills are portable; licenses vary by folder, including Apache 2.0 examples and skills with separate terms. |
| [MCP Servers](https://github.com/modelcontextprotocol/servers) | MCP reference implementations | Demonstrates how MCP servers expose tools and resources to compatible clients. | Use to learn and develop integrations. Educational examples, not production-ready solutions; restrict permissions and verify each server. Apache 2.0 for new contributions and MIT for existing code. |
| [LiteLLM](https://github.com/BerriAI/litellm) | AI gateway and SDK | Unifies access to different model APIs with routing, cost tracking and usage controls. | Use when switching providers or centralizing calls. Requires credential and data-policy configuration; commercial features have separate terms. Check the version's license. |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | Skill collection | Collects software engineering instructions for planning, testing and code quality. | Use as a reference with agents supporting the format; review instructions, dependencies and project fit. MIT. |

## Code understanding and context

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Skill / tool | Builds a queryable graph from code and other project materials. | Useful for mapping dependencies in large codebases. Verify relationships against source code. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Library / proxy / MCP | Compresses logs, tool outputs and other text before it reaches the model. | Experimental. Compare output quality and size with and without compression; preserve errors, IDs and audit-relevant details. |

## Artificial intelligence and LLM training

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [MiniMind](https://github.com/jingyaogong/minimind) | Educational project / LLM implementation | Implements lightweight PyTorch models, including a 64-million-parameter version, with pretraining, SFT, LoRA, DPO, PPO, GRPO, distillation and tool-using agent training. | Use to learn LLM architecture and training and experiment with local models. Documentation indicates Ollama, llama.cpp and vLLM compatibility; validate performance, language support and hardware needs. Apache 2.0 license. |
| [Unsloth](https://github.com/unslothai/unsloth) | Training and inference tools | Simplifies fine-tuning and experimentation with models, including LLMs. | Use for training with authorized data; check GPU, backend, memory and available methods. Apache 2.0; models and services may have separate terms. |
| [Transformers](https://github.com/huggingface/transformers) | Machine learning library | Provides architectures and interfaces for training and inference of text, vision, audio and multimodal models. | Use for model research and integration; check dependencies, hardware, weight licenses and remote-code security. Apache 2.0. |

## Memory, retrieval and document processing

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Mem0](https://github.com/mem0ai/mem0) | AI memory layer | Extracts, organizes and retrieves persistent information for agents and applications. | Experimental. Use for personalization and continuity; test accuracy, deletion, user isolation and privacy. Requires model and storage configuration. Apache 2.0. |
| [Qdrant](https://github.com/qdrant/qdrant) | Vector database | Stores vectors and metadata and performs filtered similarity searches. | Use for RAG and semantic retrieval; requires compatible embeddings and storage/access configuration. Apache 2.0. |
| [Docling](https://github.com/docling-project/docling) | Document processing library | Converts documents, including PDFs, into AI-ready structures, preserving layout elements as supported by the format. | Use in RAG pipelines and table/text extraction. Validate OCR, reading order, tables and model requirements. MIT. |
| [MarkItDown](https://github.com/microsoft/markitdown) | Python document converter | Converts files and office documents into Markdown for reading and processing. | Use to prepare textual content for assistants; formats and dependencies vary, and conversion may lose layout. MIT. |
| [GBrain](https://github.com/garrytan/gbrain) | Agent knowledge base | Organizes persistent knowledge and context retrieval, with a focus on OpenClaw and Hermes. | Experimental. Compare retrieval, updates and deletion; verify integration and storage requirements. MIT. |
| [OpenViking](https://github.com/volcengine/OpenViking) | Agent context database | Unifies memory, RAG knowledge and skills in a context structure. | Experimental. Evaluate retrieval relevance, isolation, retention and model dependencies. AGPL-3.0. |
| [Hindsight](https://github.com/hindsightai/hindsight) | Agent memory system | Stores and retrieves knowledge and experiences to support agent continuity. | Experimental. Test source attribution, incorrect memories, deletion, privacy and inference costs. MIT. |

## AI evaluation and observability

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | AI evaluation tool | Compares prompts, models, agents and RAG pipelines; integrates regression and security evaluations into CI. | Use to establish measurable quality and security criteria in authorized environments. Control costs and data sent to providers. MIT. |
| [Langfuse](https://github.com/langfuse/langfuse) | AI observability platform | Records traces, metrics, evaluations and prompt versions to monitor applications and agents. | Use to investigate latency, costs and quality. Configure retention, data masking and access controls; self-hosted or cloud. MIT except ee directories, which have separate terms. |

## Local inference and AI interfaces

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | AI model runtime | Simplifies obtaining and running language models locally and exposing them via an API. | Use for local prototypes; check memory, acceleration, context and tool support per model. MIT runtime; model weights have separate licenses. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | C/C++ inference engine | Runs language models, including quantized versions, across platforms and backends. | Use for fine-grained local inference control. Check GGUF format, hardware support and model capabilities. MIT; weight licenses vary. |
| [Open WebUI](https://github.com/open-webui/open-webui) | Self-hosted AI interface | Provides a chat interface and integrations with Ollama and OpenAI-compatible APIs. | Use for access to local or remote models; configure authentication, privacy and networking. Open WebUI License requires preserving branding; earlier contributions retain original terms. |
| [vLLM](https://github.com/vllm-project/vllm) | Inference and serving engine | Runs and serves LLMs with a focus on throughput and memory efficiency. | Use to serve models in compatible environments; check GPU, drivers, quantization and memory requirements. Apache 2.0; weights have separate terms. |
| [SGLang](https://github.com/sgl-project/sglang) | Serving framework | Provides inference infrastructure for language and multimodal models. | Use to evaluate serving performance and concurrency; confirm hardware, model and dependency support. Apache 2.0. |

## Cybersecurity and auditing

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Skill package | Collects 85 skills for application security, bug bounty, external attack-surface assessment, vulnerability validation and reporting. | Experimental. Use only in authorized audits and owned labs. Upstream documentation states SKILL.md compatibility with Claude Code and Codex CLI; Claude-specific commands are not portable. |
| [ARTEX](https://github.com/BaaRai/ARTEX) | Self-hosted multi-agent penetration-testing platform | Coordinates security-test planning and execution, records HTTP evidence, organizes assets and results in graphs, and provides scope, human approval and isolation controls. Supports Ollama and OpenAI- and Anthropic-compatible endpoints. | Experimental. Use only in owned labs and explicitly authorized audits, with restricted scope, sandboxing and human oversight. AGPL-3.0 license. |
| [Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill) | Security auditing skill with subagents | Performs source-code security reviews, threat modeling, CI change reviews and deeper sandboxed investigation. Reports evidence, impact, fixes and independent verification. | Experimental. Use on owned code or authorized audits. Requires Node.js 18+, Git and an agent with subagents. Use a disposable container or VM, read-only code and restricted networking; the container kit documents Codex limitations. Default auditing is static and findings require confirmation. Consider model costs. |
| [REA — Reverse Engineer Anything](https://github.com/morluto/rea) | Reverse engineering tool / MCP / CLI | Connects agents to analysis tools for binaries, JavaScript/Electron, .NET, Android, firmware and websites, providing evidence of behavior even without source code. Can integrate Hopper, Ghidra and IDA depending on the target. | Experimental. Use for interoperability, owned or authorized software investigation, defensive analysis and lab learning. Requires Node.js and a suitable analysis provider for some formats. Respect licenses, copyright and permissions; do not bypass access controls. REA-authored code is MIT; external components have separate terms. |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Secret scanner | Detects potential credentials, tokens and other secrets in files and Git history. | Use in pre-commit and CI for owned projects. Review false positives and revoke exposed secrets; do not publish sensitive findings. MIT. |
| [Trivy](https://github.com/aquasecurity/trivy) | Security scanner | Identifies vulnerabilities, misconfigurations, secrets and software components in environments such as containers and repositories. | Use in CI and defensive audits; keep vulnerability databases current and validate findings and impact. Apache 2.0. |

## Automated testing and software quality

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Mobile Agent Testers](https://github.com/pierridotite/mobile-agent-testers) | Agent-based exploratory testing framework | Runs Claude Code agents on Android emulators and iOS simulators via GitHub Actions, using different personas, languages and accessibility settings. Produces screenshot reports and converts Android journeys into reproducible Maestro tests. | Experimental. Use to detect UI, navigation, accessibility and regression issues in mobile apps. Requires credentials and incurs model costs; runner costs depend on the plan and repository. Direct Codex integration is unconfirmed. MIT license. |
| [Browser Use](https://github.com/browser-use/browser-use) | Browser automation agent and library | Allows models to direct actions in real browsers through tools and code. | Experimental. Use for owned tests and authorized automation; restrict domains, credentials and external side effects. MIT library; model and cloud services may incur costs. |
| [Playwright](https://github.com/microsoft/playwright) | Web testing framework | Automates Chromium, Firefox and WebKit through a common API. | Use for reproducible end-to-end tests, including without AI. Requires browser installation and environment dependencies. Apache 2.0. |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Browser automation MCP server | Exposes Playwright browser functions to compatible MCP clients. | Experimental. Use in authorized agent-driven tests; restrict navigation, data and permissions. Does not replace deterministic tests or isolation. Apache 2.0. |

## Science, research and data analysis

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Scientific skill collection | Provides research, analysis and scientific-resource workflows for agents, including biology, chemistry and medicine. | Experimental. Use for learning and research with human review; verify sources, dependencies, credentials, data licenses and reproducibility. Not a substitute for expert assessment. MIT. |

## Game development

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Guizang Game Skill](https://github.com/op7418/guizang-game-skill) | Coding agent skill | Guides creation of browser-based 3D action games with Three.js and WebGL, including planning, asset generation, animation, combat, effects, visual tests and packaging. | Experimental. Useful for web prototypes and game design reference. The author claims Claude Code and Codex compatibility; requires Node.js 18+ and may depend on external asset services. Native Roblox Studio and Luau integration is unconfirmed. According to the author, end-to-end validation covers one project. Skill is AGPL-3.0; demo assets are all rights reserved. |
| [Godot](https://github.com/godotengine/godot) | 2D and 3D game engine | Provides an editor, engine and tools for cross-platform game development. | Use for independent games and prototypes; check export platform requirements and asset licenses. Not a Roblox Studio replacement. MIT. |

## Motion design and interfaces

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | Skill | Guides rhythm, transitions and interface motion. | Useful for improving microinteractions and expressions without replacing the animation engine. |
| [Reanimate](https://github.com/NiazMorshed2007/reanimate) | Skill | Captures and compares motion from web references to support frame-by-frame recreation. | Use owned or authorized animations when timing and alignment must match. |
| [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Skill | Guides visual refinement of agent-produced videos and motion graphics. | Experimental. Use to review visual hierarchy, composition and rhythm. |
| [MG Styles 15](https://github.com/Vincentwei1021/mg-styles-15) | Style and demo catalog | Collects 15 motion design approaches with examples and code. | Use as a style reference, not an animation engine. |
| [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) | Skill | Suggests styles and techniques for animating illustrations through code. | Experimental. Useful for exploring a clip's visual language. |
| [Anidoodle](https://github.com/alexgreensh/anidoodle) | Skill / tool | Creates code-based illustrations, loops and interactive art. | Experiment with small loops and independent visual elements. |
| [Tweakpane](https://github.com/cocopon/tweakpane) | JavaScript library | Creates panels for adjusting parameters and monitoring values in real time. | Useful for tuning scale, duration and intensity without editing values for each test. |

## Video, compositing and educational animation

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Remotion Skills](https://github.com/remotion-dev/skills) | Skill package | Guides programmatic video creation with React and Remotion. | Useful for short demos, repeatable videos and content variations. |
| [Cinetic](https://github.com/Leonxlnx/cinetic) | Skill / video workflow | Uses code to create launch videos and motion graphics. | Experiment with a short video outside the application. |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Media tool | Converts, encodes, combines and exports audio and video. | A foundational tool for media finishing and automation. |
| [EffectCraft](https://github.com/storytold/effectcraft) | Compositing application | Rust-based visual compositing and motion graphics tool. | Evaluate when a separate compositing stage is needed. |
| [Manim](https://github.com/ManimCommunity/manim) | Python framework | Creates mathematical animations and programmatic visualizations. | Use for lessons, formulas and explanations, not avatar animation. |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Video editor and framework | Creates and edits programmatic videos using HTML and MP4 rendering. | Use for reproducible videos and prototypes; check rendering dependencies, agent compatibility and asset rights. Apache 2.0. |

## 3D and real-time effects

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Skill package | Guides modeling, materials, rigging, animation and export in Blender. | Use for 3D workflows; does not replace a Live2D rig. |
| [React Postprocessing](https://github.com/pmndrs/react-postprocessing) | JavaScript library | Adds post-processing effects to React Three Fiber scenes. | Useful only when the project already uses that ecosystem and needs camera effects. |
| [Three.quarks](https://github.com/Alchemist0823/three.quarks) | JavaScript library | Adds particle systems and visual effects to Three.js. | Use for 3D particles; do not add a 3D engine solely for microanimations. |

## Generative AI creation

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Generative AI interface and backend | Builds visual generation workflows with nodes, configurable models and extensions. | Use for creative work and visual experimentation; evaluate GPU, memory, model licenses and external-node security. GPL-3.0; weights and extensions have separate terms. |
| [Diffusers](https://github.com/huggingface/diffusers) | Diffusion model library | Provides PyTorch pipelines for image, video and audio generation. | Use to integrate and experiment with generative models; check hardware, weight licenses, data and pipeline requirements. Apache 2.0. |

## Audio, subtitles and media collections

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Librosa](https://github.com/librosa/librosa) | Python library | Analyzes audio and detects events such as beats. | Use to identify rhythm; visual synchronization remains the application's responsibility. |
| [WhisperX](https://github.com/m-bain/whisperX) | Transcription tool | Transcribes and aligns words to audio, with optional speaker diarization. | Useful for subtitles. Review transcription and alignment; timestamps do not guarantee millisecond accuracy. |
| [Openverse](https://openverse.org/about) | Search / API | Indexes reusable images and audio from multiple sources. | Use to discover material and verify license and attribution at the original source. |

## AI knowledge and documentation

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Agent Wikis](https://agentwikis.com) | Technical knowledge service | Organizes technical documentation and references into wikis with Markdown, a JSON index, llms.txt and MCP. | Use for discovery and reference lookup; verify claims against primary sources. External service with free and Pro content; do not send confidential data. Review terms of use. |
| [AI Garage Plugin](https://github.com/tonbistudio/aigarage-plugin) | Plugin and MCP integration | Connects agents to Agent Wikis and AI Garage knowledge servers with lookup skills. | Experimental. Use with compatible clients and review configuration and transmitted data. MIT plugin according to service documentation; content and plans have separate terms. |

## Before adopting

Read the upstream code and license. Test one tool at a time with sample data and minimal permissions before using it in a real project. This catalog does not install dependencies or redistribute third-party code.

## Community

Suggestions, corrections and test reports are welcome in either language. The maintainer reviews submissions. See the [contribution guide](CONTRIBUTING.md#english). If useful, consider starring the repository.
