# Liftoff

**Open-source orchestration, configuration, and interoperability across computer-use projects and implementations.**

Liftoff is an open-source project for understanding how the pieces of computer-use systems might fit together: models that perceive and decide, runtimes that capture screens and execute actions, voice interfaces, desktop clients, and evaluation tools.

## Getting started

For a sequential setup checklist, direct your agent to the [Agent README](agent-readme/README.md). See [ARCHITECTURE.md](ARCHITECTURE.md) for components, interfaces and current status. The [Modal desktop test](gpu-providers/modal/desktop_test.py) is an experimental starting point, not a complete voice runtime.


## Planned building blocks

Liftoff aims to make the local computer's microphone available to a remote computer. Planned building blocks include configurable motor and GPU inference backends, a replaceable planner and coordination layer, desktop capture and action execution with full desktop control as a goal, speech input and audio transport, and local and browser use across clients such as Claude Desktop and Codex. OpenSkydive 9B is one candidate among multiple projects. Repeatable configuration, authentication, and orchestration for environments including Modal should keep credentials out of the repository. Setup and validation should account for model, GPU, driver, CUDA, and OS versions. Audio setup configuration should enable voice commands from the local microphone on the remote machine.

One current trial uses an RTX PRO 6000 with about 96 GiB VRAM and a 32 GiB RAM cap. This is a test configuration, not a proven minimum. The motor and end-to-end voice path have not yet been verified; tiny.en has loaded on CPU. The documented Affordance planner is much larger and may need a separate compatible endpoint.

The ecosystem is moving quickly. This README provides a readable snapshot of the projects in the [live OpenSkydive ecosystem directory](https://openskydive.ai/ecosystem/). Visit the directory and each project’s own sources for current releases, requirements, licenses, and limitations.

> **Status:** The tables describe projects listed by the directory. Listing a project does **not** mean Liftoff integrates with it, that it works with another listed project, or that any particular configuration has been tested. Liftoff’s own implemented features and integrations should be documented here as they are verified.

## How to read this directory

- **Live motors** process changing visual input and produce actions as a continuing stream.
- **Screenshot models and grounders** generally work from individual images, selecting actions or locating interface elements.
- **Apps and orchestrators** provide an interface or coordinate components; many require a separately supplied model.
- **Sandboxes and hardware** provide execution environments or input mechanisms.
- **Closed-service clients** connect to OpenAI’s proprietary Skydive service; their source code being open does not make the underlying service or model open.
- **Benchmarks** help evaluate specific abilities, but scores across different tasks and setups are not automatically comparable.

Descriptions below are concise paraphrases of the live directory. Similar names do not imply common ownership or affiliation.

## Models and open weights

### Live motors and multimodal projects

| Project | Linked source | Description |
| --- | --- | --- |
| OpenSkydive-9B — Approximate Labs | [Weights](https://huggingface.co/approximatelabs/OpenSkydive-9B-preview) · [GitHub](https://github.com/approximatelabs/OpenSkydive) | Research-preview visual motor for desktop mouse and keyboard control, with an accompanying agent stack. |
| Dexter-1 0.8B | [Weights](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B) · [GitHub](https://github.com/Steelman-Labs/dexter) | Compact visual mouse motor intended to work alongside a planner and an application runtime. |
| Swooplet-Omni-2B | [Weights](https://huggingface.co/kareemgameel/Swooplet-Omni-2B) · [GitHub](https://github.com/kareem-g/swooplet) | Small audio-and-vision model and Rust app for simple local voice-driven computer actions. |
| Lumine-2 9B | [Weights](https://huggingface.co/LumineResearch/Lumine2) · [GitHub](https://github.com/LumineResearch/Lumine2) | Real-time game-playing model used as a foundation for Approximate Labs’ desktop motor research. |
| OpenDive — Sahil Mahendrakar | [GitHub](https://github.com/sahilmahendrakar/opendive) · [Kinglet weights](https://huggingface.co/sahilmahendrakar/Kinglet-2B) · [Earlybird weights](https://huggingface.co/sahilmahendrakar/Earlybird-29M) | macOS voice-control project using speech prediction and Accessibility controls; distinct from other OpenDive projects below. |
| Skysurf 4B | [Teaser](https://x.com/jianxliao/status/2133736734785433688) · [Author site](https://jian-liao.com/) | Full-duplex model prototype shown in a teaser; the directory reports that code and weights are not yet public. |
| Vegaflow | [App](https://vegaflow.dev/) | Closed-binary macOS voice and desktop app associated with the open VegaML and Laya engines. |
| VegaML | [GitHub](https://github.com/NandhaKishorM/vegaml) | Open decision engine associated with Vegaflow. |
| Laya | [GitHub](https://github.com/NandhaKishorM/laya) | Open decision engine associated with Vegaflow. |
| Open-Skydive-Reflex-4B — zachreichert2000 | [Weights](https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0) · [Earlier GGUFs](https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v3-GGUF) | Local reflex and grounding model described as a DeskDive-oriented specialist; independent of Approximate Labs’ OpenSkydive. |

### Experimental multimodal and decision research

| Project | Linked source | Description |
| --- | --- | --- |
| OpenSkydive Omni-3B and Holo-4B LoRAs — wr-web / rui232 | [GitHub](https://github.com/wr-web/openskydive) · [Omni LoRA](https://huggingface.co/rui232/openskydive-omni-3b-v4-1080-full-clean-lora) · [Holo LoRA](https://huggingface.co/rui232/openskydive-holo-3.1-4b-lora-1080-full-clean) · [Grounding head](https://huggingface.co/rui232/openskydive-grounding-head-v5-524k) | Experimental adapters and grounding research for voice-and-screen computer use. |
| LFM3-VL-2B-ComputerUse | [Weights](https://huggingface.co/Uddipan242/LFM3-VL-2B-ComputerUse) | Compact computer-use fine-tune with tool-calling and GGUF support. |
| WSP Computer-Use 2B | [Weights](https://huggingface.co/preconquer/computer-use-2b-v1) · [GitHub](https://github.com/gogoymh/self-improving-computer-use) | Research decision model applying fine-tuning and weight-space programming to computer use. |
| MOSS-VL-Realtime | [Weights](https://huggingface.co/OpenMOSS-Team/MOSS-VL-Realtime) · [Model page](https://www.moss-ai.com/models/moss-vl-realtime) | Streaming vision-language research model for observing and responding to continuous video. |
| AmphionLive | [GitHub](https://github.com/AmphionTeam/AmphionLive) · [Weights](https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B) | Full-duplex speech and voice-control research stack with tool-calling support. |

### Screenshot, grounding, and GUI models

| Project | Linked source | Description |
| --- | --- | --- |
| OpenCUA | [7B weights](https://huggingface.co/xlangai/OpenCUA-7B) · [72B weights](https://huggingface.co/xlangai/OpenCUA-72B) | Family of screenshot-based general computer-use models trained on desktop trajectories. |
| Valen-Decision-1.5 | [Weights](https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B) · [Paper](https://arxiv.org/abs/2612.19976) | Model family that returns structured decisions and bounding boxes for GUI tasks. |
| NorthCUA | [Mini weights](https://huggingface.co/beipo-ai/NorthCUA-Mini) · [Harness](https://github.com/china-qijizhifeng/NorthCUA-Harness) | Computer-use model family with a companion screenshot-action harness. |
| Deixis | [4B weights](https://huggingface.co/eschatialabs/Deixis-4B) · [0.8B weights](https://huggingface.co/eschatialabs/Deixis-0.8B) · [GitHub](https://github.com/EschatiaLabs/Deixis) | Multilingual screenshot grounders for clicks, boxes, drags, and absent-target refusal. |
| Holo-3.1 0.8B | [Weights](https://huggingface.co/Hcompany/Holo-3.1-0.8B) | Small screenshot grounding model used as Dexter-1’s visual backbone. |
| UI-TARS | [GitHub](https://github.com/bytedance/UI-TARS) | GUI agent project that uses screenshots to identify controls and perform desktop tasks. |
| OmniParser v2.0 | [Weights](https://huggingface.co/microsoft/OmniParser-v2.0) | Screen-parsing pipeline for detecting interface elements in screenshots. |
| Sico-GUI | [9B weights](https://huggingface.co/microsoft/Sico-GUI-9B) · [4B weights](https://huggingface.co/microsoft/Sico-GUI-4B) · [0.8B weights](https://huggingface.co/microsoft/Sico-GUI-0.8B) · [GGUF build](https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF) | GUI model family focused on Android; the directory says desktop and web are outside its stated scope. |
| Self-Improving Computer Use | [Weights](https://huggingface.co/preconquer/computer-use-2b-v1) · [GitHub](https://github.com/gogoymh/self-improving-computer-use) | Research project for selecting among candidate interface actions; the directory also lists its checkpoint as WSP Computer-Use 2B. |

## Apps, harnesses, and orchestrators

These entries have different platform, model, and service requirements. A voice interface or streaming screen capture alone does not establish continuous visual-motor control.

| Project | Linked source | Description |
| --- | --- | --- |
| Freefall — walidboulanouar | [GitHub](https://github.com/walidboulanouar/freefall) | Desktop voice app for separately supplied cloud or local models; distinct from colonelpanic8/freefall. |
| Opensky — saadkamal | [GitHub](https://github.com/saadkamal/opensky) | Cross-platform voice and text desktop agent with multiple model-provider options. |
| iCode Dive | [GitHub](https://github.com/icodehq/icode-dive) · [Realtime evaluation](https://github.com/icodehq/icode-dive/blob/master/docs/evaluation.md) | Voice-first desktop harness that can also delegate work to coding agents. |
| localdive | [GitHub](https://github.com/EschatiaLabs/localdive) · [Project site](https://localdive.mertkayacs.com/) | Local voice desktop agent combining speech, vision-language models, and speech synthesis. |
| Gliderun | [GitHub](https://github.com/ml-rust/gliderun) | Cross-platform voice and text agent using screenshots, OCR, and accessibility data. |
| DeskDive | [GitHub](https://github.com/lymvista/DeskDive) | Rust runtime for screen capture, input, annotations, and an MCP interface. |
| NanoSkydive | [GitHub](https://github.com/TianyuCodings/NanoSkydive) | Minimal Python reference loop for connecting vision models to computer or simulated-robot actions. |
| SkyBridge | [GitHub](https://github.com/OpenGCUA/SkyBridge) | Protocol bridge and SDK for connecting the official macOS Skydive app to custom agent servers. |
| open-skydive — Steelman Labs | [GitHub](https://github.com/Steelman-Labs/open-skydive) | macOS voice client described as pairing planning and local speech with Dexter-1. |
| open-skydive — Valen Team | [GitHub](https://github.com/Valen-Team/open-skydive) | Cross-platform voice client associated with the Valen decision models. |
| MiniSkydive | [GitHub](https://github.com/MiG-NJU/MiniSkydive) · [Project site](https://miniskydive.github.io/) | macOS voice-and-screen harness with planning, on-screen guidance, and an MCP server. |
| SGLive | [Cookbook](https://sgl-project.github.io/sglang-omni/cookbook/sglive.html) · [GitHub PR](https://github.com/sgl-project/sglang-omni/pull/5338) | SGLang-based voice and computer-use cascade coordinating speech, intent, and screenshot execution. |
| Doppio | [GitHub](https://github.com/bigai-nlco/Doppio) | macOS voice-and-screen orchestrator coordinating external decision, planning, and speech services. |
| Qwen-Live-Harness | [GitHub](https://github.com/QwenLM/Qwen-Live-Harness) | macOS harness for a hosted Qwen realtime backend, with screen interaction and task delegation. |
| jevdrive | [GitHub](https://github.com/awesamarth/jevdrive) | MCP server and CLI for delegating background GUI work to a hosted decision service. |
| Linger-Skydive | [GitHub](https://github.com/simplexai-labs/linger-skydive) | macOS overlay and engine with shared-control, guidance, background, and dry-run modes. |
| Oxidive | [GitHub](https://github.com/nhtera/oxidive) | macOS voice-and-text app with Accessibility actions, overlays, background mode, and MCP. |
| PauliBot | [GitHub](https://github.com/cybopal/PauliBot) · [Project site](https://lab.cybopal.com/) | macOS voice assistant using Accessibility information and a hosted backend described as private beta. |

### Community voice and screen shells

| Project | Linked source | Description |
| --- | --- | --- |
| Airglide | [GitHub](https://github.com/castor639/airglide) | Community voice-and-screen shell listed among the directory’s bring-your-own-model apps. |
| divemakeup | [GitHub](https://github.com/web-casa/divemakeup) · [Project site](https://dive.makeup/) | Cross-platform Go visual desktop tutor and voice-and-screen shell. |
| open-skydive — Rikinshah787 | [GitHub](https://github.com/Rikinshah787/open-skydive) | Rust voice-and-screen agent with phone-based remote control. |
| opendive — zicojiao | [GitHub](https://github.com/zicojiao/opendive) | Native Swift macOS shell, separate from Sahil Mahendrakar’s OpenDive. |
| Wingmate | [GitHub](https://github.com/Aadhihub/wingmate) | Cross-platform voice and OCR shell with annotations and click approval. |
| SpaceDive — abuzar0013 | [GitHub](https://github.com/abuzar0013/spacedive) | macOS Swift voice shell using Gemini Live. |
| SpaceDive — terencela | [GitHub](https://github.com/terencela/spacedive) | Separate macOS voice-and-screen shell with model choice and approval gates. |
| FluidAct | [GitHub](https://github.com/BurdenOff/fluidAct) | macOS voice shell with sandboxed commands and coding-agent handoff. |
| SeedDive | [GitHub](https://github.com/starixs/SeedDive) | Freefall fork using Doubao Seed for Mandarin voice control. |
| Worky Live | [GitHub](https://github.com/JuzerSaify/worky) | Windows voice-and-text agent with screen guidance and pre-send pauses. |
| Altitude | [GitHub](https://github.com/carbongotfound/altitude) | Local-first macOS assistant with screen reading and pluggable models. |
| heydecent | [GitHub](https://github.com/nettanvirdev/heydecent) | Lightweight macOS top-bar voice assistant. |
| OpenSkydive — nafisfaysal | [GitHub](https://github.com/nafisfaysal/OpenSkydive) | Local macOS voice-and-screen shell, separate from Approximate Labs’ project. |
| openSkydive — ThinkFlowLab | [GitHub](https://github.com/ThinkFlowLab/openSkydive) | Cross-platform voice, text, and MCP shell with pluggable models. |
| Open-Skydive — AZERDSQ131 | [GitHub](https://github.com/AZERDSQ131/Open-Skydive) | Voice and computer-use backend built around Voxtral transcription and Mistral. |
| opendive — BOT-HARI-01 | [GitHub](https://github.com/BOT-HARI-01/opendive) | Cross-platform Electron voice-and-screen shell, distinct from other OpenDive projects. |
| OpenDive — KiranTejz20005 | [GitHub](https://github.com/KiranTejz20005/OpenDive) | Windows voice-and-screen shell distributed as a Rust executable. |
| Paraglide | [GitHub](https://github.com/priyanshusaini105/paraglide) | Linux and Windows Rust voice shell with local transcription and macro replay. |
| Benson | [GitHub](https://github.com/kenveroworks/benson) | Mac and Windows voice shell with local speech recognition and MCP support. |
| OpenSkydive — UllrAI | [GitHub](https://github.com/UllrAI/OpenSkydive) | Native macOS voice-and-text shell, separate from openskydive.ai. |
| Open Skydive — Anil-matcha | [GitHub](https://github.com/Anil-matcha/open-skydive) | Cross-platform turn-based voice-and-screen shell using separately supplied models. |
| OpenSkydive — Melinda-Mel | [GitHub](https://github.com/Melinda-Mel/OpenSkydive) | Opensky-based macOS shell focused on Mandarin voice. |
| opensky — Abhishek764 | [GitHub](https://github.com/Abhishek764/opensky) | Cross-platform Python voice-and-text shell, distinct from saadkamal/opensky. |
| opendive — elreco | [GitHub](https://github.com/elreco/opendive) | Cross-platform JavaScript voice-and-text shell, distinct from Sahil Mahendrakar’s OpenDive. |
| OpenSkyDrive | [GitHub](https://github.com/OpenSkyDrive/openskydrive) | Rust macOS voice-and-screen shell with pluggable models. |
| SkydiveKit | [GitHub](https://github.com/weishuyue/SkydiveKit) | Rust and Tauri desktop shell emphasizing interruption and stale-screen checks. |
| opendive — sourabhsinha396 | [GitHub](https://github.com/sourabhsinha396/opendive) | Cross-platform Rust desktop shell supporting local models and existing subscriptions. |
| open-skydive — Nexting-ai | [GitHub](https://github.com/Nexting-ai/open-skydive) | Native macOS voice shell with local OCR and agent-backend ambitions. |
| Skydrift | [GitHub](https://github.com/Heman10x-NGU/skydrift-openskydive) | macOS shell combining local speech recognition with foreground and background modes. |
| OpenSkyDive Mobile | [GitHub](https://github.com/StarLight1212/open-skydive-mobile) | Android voice assistant aimed at blind and low-vision users. |
| Parachute | [GitHub](https://github.com/andrewmlu/parachute) | Chrome automation CLI intended for use by models and coding agents. |
| SayDo | [GitHub](https://github.com/itcharge/SayDo) | Voice-driven macOS computer-use shell. |
| Skyfall | [GitHub](https://github.com/joshdeanski/skyfall) | macOS menu-bar agent with voice, screen overlays, and user takeover. |
| Line | [GitHub](https://github.com/PHANTOMTONYT/line) | Windows and Android voice agent for opening and operating apps. |
| open-skydive-alternative — Piyusinha | [GitHub](https://github.com/Piyusinha/open-skydive-alternative) | macOS voice shell with on-device speech and support for multiple model providers. |
| OpenSkydive — aninstein | [GitHub](https://github.com/aninstein/openskydive) | macOS voice assistant using local vision models and CLI/MCP connections. |
| Osmodive | [GitHub](https://github.com/shreyvaughn/osmodive) | Voice-controlled macOS desktop agent with an early Windows build. |
| Freefall Windows | [GitHub](https://github.com/huangciallo67-dotcom/freefall-windows) | Offline-first Windows fork combining Chinese voice commands and local OCR. |
| OpenPeeP | [GitHub](https://github.com/the-ternellius/OpenPeeP) | macOS voice shell described as pairing a planner with Dexter-1. |

## Background control, sandboxes, and hardware

| Project | Linked source | Description |
| --- | --- | --- |
| OpenSkydive — Mars-CRM-Agent | [GitHub](https://github.com/Mars-CRM-Agent/OpenSkydive) | MCP service for controlling background windows, independent of Approximate Labs’ OpenSkydive. |
| Cua | [GitHub](https://github.com/trycua/cua) | Computer-use SDK and sandbox tooling for agent-driven desktop environments. |
| jarvis-arc | [GitHub](https://github.com/TKasperczyk/jarvis-arc) | ESP32-S3 firmware and research tooling for hardware USB mouse and keyboard input. |

## Clients for OpenAI’s closed Skydive service

These are separate from open-weight models. Check each project’s requirements and applicable service terms.

| Project | Linked source | Description |
| --- | --- | --- |
| freefall — colonelpanic8 | [GitHub](https://github.com/colonelpanic8/freefall) | Cross-platform client for OpenAI’s service; unrelated to walidboulanouar/freefall. |
| opendyv | [GitHub](https://github.com/OttoOps/opendyv) · [Protocol notes](https://github.com/OttoOps/opendyv/blob/main/docs/protocol.md) | Native client for OpenAI’s service with published protocol documentation. |
| OpenDive Windows Client — MARYCOMPLEX | [GitHub](https://github.com/MARYCOMPLEX/OpenDive) | Windows client for OpenAI’s service, distinct from the other OpenDive projects. |
| Joyride | [GitHub](https://github.com/fundotinc/joyride) | Experimental Android client for OpenAI’s service. |
| Pocketdive | [GitHub](https://github.com/Samraaj/Pocketdive) · [Project site](https://pocketdive.ai/) | Phone-browser companion for viewing and speaking to Skydive on a Mac. |
| skydive-mac-cli | [GitHub](https://github.com/PallavAg/skydive-mac-cli) | macOS command-line bridge for sending tasks to the official Skydive app. |
| skydive-mcp | [GitHub](https://github.com/nullarch/skydive-mcp) | macOS MCP bridge for dispatching tasks to the official Skydive app. |

## Benchmarks and community lists

| Project | Linked source | Description |
| --- | --- | --- |
| OSWorld | [GitHub](https://github.com/xlang-ai/OSWorld) | Benchmark for end-to-end tasks in real computer environments. |
| ScreenSpot-Pro | [Dataset](https://huggingface.co/datasets/likaixin/ScreenSpot-Pro) | High-resolution GUI grounding benchmark for professional desktop interfaces. |
| ComponentBench | [Results](https://componentbench.com/results) | Evaluation of individual interface interactions such as operating controls. |
| DeixisBench | [Dataset](https://huggingface.co/datasets/eschatialabs/DeixisBench) · [Code](https://github.com/EschatiaLabs/Deixis) | Multilingual benchmark covering clicks, boxes, drags, and absent-target refusal. |
| Cua Driver Bench | [Leaderboard dataset](https://huggingface.co/datasets/earakely-scale/CuaDriverBench-AgentEnv) · [Tasks](https://huggingface.co/datasets/earakely-scale/cua-driver-bench) | Desktop benchmark covering foreground and human-shared background conditions. |
| PlayerBench / Game2Player | [Report](https://game2player.github.io/skydives.html) · [GitHub](https://github.com/game2player/Game2Player) · [Models](https://huggingface.co/game2player) | Browser-game benchmark and associated model research for real-time agents. |
| awesome-skydive | [GitHub](https://github.com/Wanli-Lee/awesome-skydive) | Community collection of Skydive demonstrations and firsthand use cases. |
| Awesome-skydive-robotics | [GitHub](https://github.com/LambdaHumanoid/Awesome-skydive-robotics) | Collection of experiments and resources exploring Skydive and robotics. |

## Contributing

Corrections, updated source links, and carefully documented interoperability experiments are welcome. When proposing an integration, include the exact versions, platform, setup, observed result, and known limitations so that readers can distinguish a tested connection from an idea.

## Directory and verification notes

- Source: [OpenSkydive ecosystem directory](https://openskydive.ai/ecosystem/), accessed December 19, 2026. The live directory may change after this snapshot.
- The directory was accessible, and linked source URLs were collected from it. Descriptions reflect the directory and linked project pages; they are not claims that Liftoff has tested the projects.
- Some linked material, including the Skysurf teaser and author site, could not be accessed through the browsing tool. Its description is therefore based on the directory, and the status of its code and weights was not independently verified.
- The retrieved directory itself contains an entry dated December 20, 2026 for Open-Skydive-Reflex-4B v5.0, later than this snapshot’s stated access date. That date and release status should be checked against the project before relying on them.
- Licenses and terms differ across projects and model weights. Consult the linked sources before use or redistribution.
