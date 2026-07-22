# Specification: hello-shrijan-agent

> **Guidelines**: Read [guidelines.md](../guidelines.md) and [guidelines-agent.md](../guidelines-agent.md) before executing ANY tasks below. Follow all constraints described there throughout execution.

## Basic Setup

- [x] Read the project input (`product-requirements-document.md`, `intent.md`)
- [x] Bootstrap agent code in `assets/hello-shrijan-agent/` using skill `sap-agent-bootstrap` (invoke from inside `assets/hello-shrijan-agent/`, use copy commands — do NOT create files manually)
- [x] Install dependencies, validate the agent starts and responds at `/.well-known/agent.json`

## Feature Implementation

- [x] Implement a greeting tool `say_hello` that returns the string `"Hello Shrijan"`
- [x] Wire the `say_hello` tool into the agent so it is invoked when the agent receives any greeting request
- [x] Update the agent system prompt to instruct the agent: respond to any incoming message with "Hello Shrijan" using the `say_hello` tool

## Business Step Instrumentation

- [x] Implement milestone M1 instrumentation:
  - On success: log `M1.achieved: greeting delivered successfully - Hello Shrijan`
  - On failure: log `M1.missed: agent failed to deliver greeting`
  - Add an OpenTelemetry span `greet_shrijan` using the decorator form on the `say_hello` helper (not inside an async generator)
- [x] Verify `auto_instrument()` is called at the top of `main.py` before any AI framework imports

## Cleanup

- [x] Delete the template runtime skill: `rm -rf assets/hello-shrijan-agent/app/skills/template-skill/`

## Testing

- [x] `conftest.py` only sets `IBD_TESTING=true`
- [x] Write a unit test for `say_hello` tool — assert it returns `"Hello Shrijan"`
- [x] Write one integration test: invoke the agent end-to-end with a mocked LLM, assert the response contains `"Hello Shrijan"`
- [x] Run `pytest` from `assets/hello-shrijan-agent/` (no args) — coverage must be ≥ 70%
- [x] Verify `assets/hello-shrijan-agent/app/agent.py` has exactly 3 decorated functions (`@agent_model`, `@agent_config`, `@prompt_section`) — run `grep -c "^@agent_model\|^@agent_config\|^@prompt_section" assets/hello-shrijan-agent/app/agent.py` and confirm 3
- [x] Run `pytest` again (no args) to generate final `test_report.json`
- [x] Verify `test_report.json` exists in `assets/hello-shrijan-agent/`
