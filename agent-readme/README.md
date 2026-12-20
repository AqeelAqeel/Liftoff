# Agent README

This is the starting point for a person and their agent. Liftoff is not yet a one-command voice runtime. The only provider setup currently in this repository is the experimental Modal desktop test; the planner, motor, speech and harness integrations still need to be selected and verified.

## Instructions for the agent

Start by reading [ARCHITECTURE.md](../ARCHITECTURE.md) and the [Modal desktop test](../gpu-providers/modal/desktop_test.py). Work through the checklist below in order, recording choices, versions, costs, commands and results. Ask the user for missing account access, budget and approvals before creating billable resources or installing software. Keep credentials and private desktop URLs out of the repository and logs. Validate each stage before proceeding; if a stage is missing or fails, say so and propose the next concrete step rather than claiming it works.

## Sequential checklist

1. Define the goal and environment: laptop OS, local microphone, monitor, chosen project/model, intended remote desktop and provider. Read ../ARCHITECTURE.md for the component boundaries and current status.
2. Set up the provider account: make sure it is active, access and billing are enabled, and the requested GPU is available. Agree on a spending limit, duration and teardown plan. Do not put tokens in this repository.
3. For the Modal experiment on macOS, install the official Modal Python client in a local environment (`python -m pip install modal`) and authenticate with `modal setup`, following Modal's current instructions. Review ../gpu-providers/modal/desktop_test.py, including its RTX-PRO-6000 request, 30-minute timeout and macOS pbcopy dependency. From the repository root, run `modal run gpu-providers/modal/desktop_test.py` only after checking cost and access.
4. The script copies a private noVNC link to the clipboard. Open it privately in a browser on the laptop or attached monitor; verify the desktop appears and accepts input. Treat the link as a credential. Press Enter in the running terminal to terminate the sandbox, and verify the resource stopped. This test is ephemeral and is not an installer for the full agent.
5. Select and configure a compatible motor/inference service and model, planner and desktop harness. Consult their own documentation for GPU, dependencies, model access and licenses. Keep service access protected. Check each service's health before connecting components; do not assume other providers or engines are compatible.
6. Configure speech capture from the laptop microphone to the selected speech backend. Verify permission, capture and transcription separately. Remote viewing does not by itself provide microphone passthrough. Evaluate noVNC, Parsec or TeamViewer for the chosen host/client pair; verify video, input and audio independently.
7. Connect the planner, motor and harness, test a harmless dry run under supervision, then confirm a complete voice-to-action round trip. Record what passed and what remains blocked. Shut down billable resources when finished and preserve only needed files securely.

Steps 5-7 are targets, not verified implementations in this repository. A running desktop alone does not establish that the full Liftoff voice stack works.
