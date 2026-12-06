# Project Instructions

## Python Environment

- This project uses `uv` for Python dependency and environment management.
- Use `uv sync` to install dependencies.
- Use `uv add` to manage dependencies and `uv run` to execute Python commands.
- Do not use `pip` directly.

## Code Reuse

- Reuse existing code as much as possible.
- Inspect the existing implementation before introducing new functionality.
- Do not reimplement existing game logic.
- Extend or integrate existing functionality instead of duplicating it.
- Avoid unnecessary refactoring and unrelated changes.

## Platform Compatibility

- On macOS, the application must not use port `5000`, as it may conflict with the AirPlay Receiver service.
- Use an alternative port, such as `5001`, on macOS.
- Ensure that the application remains compatible with Windows, Linux, and macOS.
