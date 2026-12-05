# Portable runtime setup

Resolve Python and library paths in the target environment. When the host supplies a managed runtime, use that runtime according to its instructions. For a standalone local installation, create a virtual environment from requirements.txt and use that environment's interpreter, such as `.venv/Scripts/python.exe` on Windows.

This snapshot does not include the original machine's virtual environment or runtime profile. Do not assume its dependencies are already installed on another machine. Keep generated project files in the user's requested workspace, outside this skill directory.

The original SKILL.md, attribution guard, workflow documents, and source scripts are unmodified. Read and follow SKILL.md before a presentation task.
