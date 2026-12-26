# Research Skills

Reusable research workflows by **Luofei Wang**.

This public repository collects file-based agent skills for scientific work. Each skill lives in its own directory, with instructions, documentation, examples, and explicit licensing. Read the applicable license before using, modifying, or redistributing any skill.

## Skill catalog

| Skill | What it covers | Version | License |
|---|---|---|---|
| [APS Quantum Writing](skills/aps-quantum-writing/README.md) | Manuscript planning, scientific writing, figures, and journal-specific typography for seven APS journals | [2.0.1](skills/aps-quantum-writing/CHANGELOG.md) | [Noncommercial source-available](skills/aps-quantum-writing/LICENSE) |

**Publicly readable does not mean unrestricted open source.** APS Quantum Writing permits noncommercial use and private modifications, with restrictions on commercial use and redistribution/repackaging. Its research-output, third-party, and platform exceptions are described in the license. Future skills may use different terms.

## Install a skill

For APS Quantum Writing 2.0.1, copy the complete [skill directory](skills/aps-quantum-writing) from the source tree and verify the files against its `SHA256SUMS`. See [APS installation](skills/aps-quantum-writing/docs/INSTALL.md) for details. The [v1.4 release archive](https://github.com/eternal-fly/research-skills/releases/tag/v1.4) contains an earlier version.

Before drafting, the skill offers a section-by-section choice of figures and tables. For visual examples, browse the optional guides [by physical quantity](skills/aps-quantum-writing/references/observable-views.md) and [by field](skills/aps-quantum-writing/references/figures-by-field.md).

## Project layout

```text
research-skills/
  README.md
  CONTRIBUTING.md
  skills/
    aps-quantum-writing/
      SKILL.md
      LICENSE
      references/
      docs/
      assets/
      scripts/
      tests/
```

Each added skill should declare its own name, purpose, version, license, dependencies, and validation scope. Shared catalog changes must not silently change an existing skill's permissions.

## Quality and provenance

The APS skill emphasizes one central scientific question, evidence-linked argument, clear definitions, readable proofs, and informative figures. Its seven-journal metadata index and review-depth limitations are documented in [provenance](skills/aps-quantum-writing/docs/PROVENANCE.md).

The skill includes synthetic demonstrations and credited examples from the literature, including [phonon spectra and dispersion](skills/aps-quantum-writing/references/field-matter.md#phonon-dispersion-and-stacked-spectra). See the [third-party notices](skills/aps-quantum-writing/THIRD_PARTY_NOTICES.md) for the terms that apply to each collection.

## Contributions and reports

See [CONTRIBUTING.md](CONTRIBUTING.md). Start with a specific issue and a reproducible example, without uploading private research material. Obtain permission before redistributing modified restricted-license skills.

This repository is independent of APS, OpenAI, and the other projects it cites.
