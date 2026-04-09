# skills-ref-pre-commit

A [pre-commit](https://pre-commit.com) hook that runs [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref) validation on changed [Agent Skills](https://agentskills.io/home) directories.

When files inside a skill directory (containing `SKILL.md`) are modified, the hook automatically detects the affected skill roots and validates each one exactly once using `skills-ref`.

## Usage

### [pre-commit](https://pre-commit.com)

Add to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/agentskills/skills-ref-pre-commit
    rev: v0.1.0
    hooks:
      - id: skills-ref-validate
        files: ^skills/
```

### [prek](https://prek.j178.dev)

Add to `prek.toml`:

```toml
[[repos]]
repo = "https://github.com/agentskills/skills-ref-pre-commit"
rev = "v0.1.0"
hooks = [{ id = "skills-ref-validate", files = "^skills/" }]
```

Adjust `files` to match the path where your skill directories live.
