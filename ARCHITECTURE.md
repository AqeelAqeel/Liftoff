# Liftoff architecture

Liftoff aims to make computer-use systems easier to configure and reuse across providers and projects. OpenSkydive is one source, not the whole scope. This document separates the intended design from what is implemented today.

## Current status

The repository contains an experimental Modal GPU desktop prototype at [gpu-providers/modal/desktop_test.py](gpu-providers/modal/desktop_test.py). It is not a complete or verified voice runtime. The other components and interfaces below are a design, not shipped adapters.

## Intended flow

Laptop microphone -> speech capture and transcription -> planner -> motor/inference service -> desktop harness -> controlled desktop. Screenshots and action results return through the harness to the motor and planner. The laptop microphone is a first-class input; remote desktop viewing alone does not establish microphone passthrough.

## Components and boundaries

### GPU providers

Provider-specific setup belongs in a subfolder of gpu-providers/. Each provider should document prerequisites, cost and limits, launch and teardown, access, persistence, and validation. The current Modal script is a time-limited desktop experiment, not a provider-neutral API. Its private desktop link contains a credential and must not be shared or committed.

### Desktop and transport

A controlled desktop supplies a display and accepts supervised input. The current Modal experiment uses Linux/X11 and noVNC for viewing and input. Audio transport is a separate unresolved component. Parsec microphone passthrough is not verified on this Linux host.

### Speech

Capture should use the user's laptop microphone and send only the intended audio to a configured speech backend. A faster-whisper tiny.en CPU model has been loaded in a separate test environment, but live microphone capture and end-to-end transcription have not been demonstrated.

### Planner

The planner turns a request into steps and chooses what to do next. OpenSkydive Affordance documents a separate DeepSeek planner endpoint. That large model is not a straightforward local fit on the current sandbox; alternative planners and bindings are untested. Keep this boundary replaceable.

### Motor and harness

The motor interprets frames and proposes or emits low-level actions; the harness captures the desktop and applies permitted input. In the OpenSkydive example, the motor and harness can be separate. Its motor service has no authentication: bind it to localhost or use a protected tunnel, not a public port. Test with a dry run and a supervised, harmless target first.

### Configuration and persistence

Record provider, GPU, OS, driver, runtime, model, versions, endpoints, and validation results for each configuration. Do not commit tokens, private URLs, screenshots, model weights, or logs containing private data. Snapshots preserve files, not running processes, and are not proof of portability.

## Repository map

[README.md](README.md) describes the project and its building blocks. [CONTRIBUTING.md](CONTRIBUTING.md) describes contribution practices. [LICENSE](LICENSE) contains the project license. [gpu-providers/modal/desktop_test.py](gpu-providers/modal/desktop_test.py) is the existing Modal experiment.

[agent-readme/README.md](agent-readme/README.md) provides a sequential checklist for an agent. Provider setup beyond the Modal desktop test and the full end-to-end voice runtime remain to be built and verified.

## Sequential setup target

First choose a provider and compatible GPU, check availability, budget, and access. Then provision an isolated desktop, install pinned dependencies and weights, start the motor on a protected endpoint, and check health. Configure the planner and laptop microphone path separately. Finally connect the harness, verify a round trip, run a dry run, and only then test supervised actions. Record what was actually validated and tear down resources when done.

Requirements vary by implementation. The OpenSkydive motor README describes SM120 or SM90 GPUs and roughly 18 GB free VRAM; other GPUs and alternative inference engines are not guaranteed. The full voice stack, microphone path, and provider interchangeability remain to be validated.

## Laptop remote-viewing flow

The user can view and interact with a remote desktop from the laptop or an attached monitor through a remote-viewing provider. The viewing choice is separate from the GPU provider: for example, noVNC is used in the current Modal test, while Parsec and TeamViewer are possible options to evaluate for compatible hosts. Termius provides SSH access rather than a graphical remote-desktop view. Verify each host/client combination, input, security, and audio path; do not assume audio travels with the video stream.
