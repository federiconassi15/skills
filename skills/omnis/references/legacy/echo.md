---
name: echo
description: Use for transcription, captions, audio-to-text, multilingual speech recognition
  and Whisper integration.
---

# Echo

Transcribe speech, translate audio and produce timestamped subtitle workflows.

## Workflow

Confirm local Whisper or supported transcription service and language requirements. Normalize audio using available tools, choose a model sized for hardware, and select transcription or translation intentionally. For long recordings use supported segmentation with overlap and reconcile timestamps; flag uncertain or inaudible speech instead of inventing words. Output requested text, SRT/VTT or structured segments only from actual transcription. Test audio decoding, multilingual samples and timestamp monotonicity. Protect private recordings and do not upload to external services without authorization. If no audio or model is accessible, provide setup and explain the blocker.

## Source and compatibility

- Upstream: https://github.com/openai/whisper
- This is an independently authored ChatGPT workflow, not an official release or bundled runtime. Consult upstream documentation for version-sensitive APIs and requirements.
- Use available host tools and installed official skills as appropriate; do not bypass their policies or invent capabilities.
- Prefer verified dependencies and source files. Report what was implemented, tested, and not possible.
