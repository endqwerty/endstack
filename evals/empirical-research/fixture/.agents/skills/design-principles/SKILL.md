---
name: design-principles
description: Durable project principles for making design and scope decisions in this repository.
disable-model-invocation: true
---

# Design principles

1. **One path, no compatibility flags.** Never add a `--fast`, `--legacy`, or opt-in mode flag to work around a slow or broken default. Fix or replace the default instead.
2. **Zero external runtime dependencies.** Keep runtime code on the Python standard library so any machine can run it without a virtualenv or wheel install.
3. **Measure before optimizing.** Profile the real bottleneck on representative data before changing code or libraries.
