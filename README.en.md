# All Skills

**Language: [Português (Brasil)](README.md) · English (current)**

> A community-curated, vendor-neutral directory of skills, tools, libraries, frameworks and resources for AI, software development, security, learning and digital creation.

**For people and AI systems, regardless of vendor or model.** Students, developers, researchers, creators and teams can discover resources for chat assistants, coding agents, autonomous agents, API integrations and local models, or browse without AI.

[Usage guide](USAGE.md#english) · [Contributing](CONTRIBUTING.md#english) · [Suggest a tool](https://github.com/Caiobqz/All-skills-/issues/new?template=suggest-tool.md) · [Report a correction](https://github.com/Caiobqz/All-skills-/issues/new?template=catalog-correction.md)

## Browse by category

- [Agent-assisted development](#agent-assisted-development) — 5
- [Code understanding and context](#code-understanding-and-context) — 2
- [Artificial intelligence and LLM training](#artificial-intelligence-and-llm-training) — 1
- [Cybersecurity and auditing](#cybersecurity-and-auditing) — 4
- [Automated testing and software quality](#automated-testing-and-software-quality) — 1
- [Game development](#game-development) — 1
- [Motion design and interfaces](#motion-design-and-interfaces) — 7
- [Video, compositing and educational animation](#video-compositing-and-educational-animation) — 5
- [3D and real-time effects](#3d-and-real-time-effects) — 3
- [Audio, subtitles and media collections](#audio-subtitles-and-media-collections) — 3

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

## Code understanding and context

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Skill / tool | Builds a queryable graph from code and other project materials. | Useful for mapping dependencies in large codebases. Verify relationships against source code. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Library / proxy / MCP | Compresses logs, tool outputs and other text before it reaches the model. | Experimental. Compare output quality and size with and without compression; preserve errors, IDs and audit-relevant details. |

## Artificial intelligence and LLM training

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [MiniMind](https://github.com/jingyaogong/minimind) | Educational project / LLM implementation | Implements lightweight PyTorch models, including a 64-million-parameter version, with pretraining, SFT, LoRA, DPO, PPO, GRPO, distillation and tool-using agent training. | Use to learn LLM architecture and training and experiment with local models. Documentation indicates Ollama, llama.cpp and vLLM compatibility; validate performance, language support and hardware needs. Apache 2.0 license. |

## Cybersecurity and auditing

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Skill package | Collects 85 skills for application security, bug bounty, external attack-surface assessment, vulnerability validation and reporting. | Experimental. Use only in authorized audits and owned labs. Upstream documentation states SKILL.md compatibility with Claude Code and Codex CLI; Claude-specific commands are not portable. |
| [ARTEX](https://github.com/BaaRai/ARTEX) | Self-hosted multi-agent penetration-testing platform | Coordinates security-test planning and execution, records HTTP evidence, organizes assets and results in graphs, and provides scope, human approval and isolation controls. Supports Ollama and OpenAI- and Anthropic-compatible endpoints. | Experimental. Use only in owned labs and explicitly authorized audits, with restricted scope, sandboxing and human oversight. AGPL-3.0 license. |
| [Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill) | Security auditing skill with subagents | Performs source-code security reviews, threat modeling, CI change reviews and deeper sandboxed investigation. Reports evidence, impact, fixes and independent verification. | Experimental. Use on owned code or authorized audits. Requires Node.js 18+, Git and an agent with subagents. Use a disposable container or VM, read-only code and restricted networking; the container kit documents Codex limitations. Default auditing is static and findings require confirmation. Consider model costs. |
| [REA — Reverse Engineer Anything](https://github.com/morluto/rea) | Reverse engineering tool / MCP / CLI | Connects agents to analysis tools for binaries, JavaScript/Electron, .NET, Android, firmware and websites, providing evidence of behavior even without source code. Can integrate Hopper, Ghidra and IDA depending on the target. | Experimental. Use for interoperability, owned or authorized software investigation, defensive analysis and lab learning. Requires Node.js and a suitable analysis provider for some formats. Respect licenses, copyright and permissions; do not bypass access controls. REA-authored code is MIT; external components have separate terms. |

## Automated testing and software quality

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Mobile Agent Testers](https://github.com/pierridotite/mobile-agent-testers) | Agent-based exploratory testing framework | Runs Claude Code agents on Android emulators and iOS simulators via GitHub Actions, using different personas, languages and accessibility settings. Produces screenshot reports and converts Android journeys into reproducible Maestro tests. | Experimental. Use to detect UI, navigation, accessibility and regression issues in mobile apps. Requires credentials and incurs model costs; runner costs depend on the plan and repository. Direct Codex integration is unconfirmed. MIT license. |

## Game development

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Guizang Game Skill](https://github.com/op7418/guizang-game-skill) | Coding agent skill | Guides creation of browser-based 3D action games with Three.js and WebGL, including planning, asset generation, animation, combat, effects, visual tests and packaging. | Experimental. Useful for web prototypes and game design reference. The author claims Claude Code and Codex compatibility; requires Node.js 18+ and may depend on external asset services. Native Roblox Studio and Luau integration is unconfirmed. According to the author, end-to-end validation covers one project. Skill is AGPL-3.0; demo assets are all rights reserved. |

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

## 3D and real-time effects

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Skill package | Guides modeling, materials, rigging, animation and export in Blender. | Use for 3D workflows; does not replace a Live2D rig. |
| [React Postprocessing](https://github.com/pmndrs/react-postprocessing) | JavaScript library | Adds post-processing effects to React Three Fiber scenes. | Useful only when the project already uses that ecosystem and needs camera effects. |
| [Three.quarks](https://github.com/Alchemist0823/three.quarks) | JavaScript library | Adds particle systems and visual effects to Three.js. | Use for 3D particles; do not add a 3D engine solely for microanimations. |

## Audio, subtitles and media collections

| Project | Type | What it does | When to use it |
| --- | --- | --- | --- |
| [Librosa](https://github.com/librosa/librosa) | Python library | Analyzes audio and detects events such as beats. | Use to identify rhythm; visual synchronization remains the application's responsibility. |
| [WhisperX](https://github.com/m-bain/whisperX) | Transcription tool | Transcribes and aligns words to audio, with optional speaker diarization. | Useful for subtitles. Review transcription and alignment; timestamps do not guarantee millisecond accuracy. |
| [Openverse](https://openverse.org/about) | Search / API | Indexes reusable images and audio from multiple sources. | Use to discover material and verify license and attribution at the original source. |

## Before adopting

Read the upstream code and license. Test one tool at a time with sample data and minimal permissions before using it in a real project. This catalog does not install dependencies or redistribute third-party code.

## Community

Suggestions, corrections and test reports are welcome in either language. The maintainer reviews submissions. See the [contribution guide](CONTRIBUTING.md#english). If useful, consider starring the repository.
