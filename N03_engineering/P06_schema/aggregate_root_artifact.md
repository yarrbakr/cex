---
quality: null
id: p06_ar_artifact
kind: aggregate_root
8f: F4_reason
pillar: P06
title: "Aggregate Root: Artifact"
version: 0.2.0
bounded_context: "KnowledgeProduction"
strictness:
  cluster_member_value_objects:
    frozen: true
    slots: true
    kw_only: true
  root_entity:
    identity_field_immutable: true
    optimistic_concurrency: true
  rationale: "Inventive Pride -- the aggregate root protects 4 invariants. Cluster value objects (Frontmatter, Body, QualityScore, Tag) MUST be frozen so the root can rebuild from any serialized state without trusting in-place edits"
invariants:
  - "quality MUST be null until peer review assigns a numeric score via cex_score.py"
  - "id MUST match the naming pattern defined in the kind's pillar _schema.yaml"
  - "kind MUST exist in .cex/kinds_meta.json at creation time"
  - "frontmatter MUST include: id, kind, pillar, version, quality, tags, tldr"
commands:
  - "ProduceArtifact: precondition=8F pipeline COMPLETE, postcondition=artifact file exists with valid frontmatter"
  - "ScoreArtifact: precondition=peer reviewer identity known AND quality==null, postcondition=quality set to float 0.0-10.0"
  - "PublishArtifact: precondition=quality >= 8.0, postcondition=artifact committed and compiled"
  - "RetireArtifact: precondition=artifact exists, postcondition=moved to archive/, status=retired"
domain_events:
  - "ArtifactProduced: emitted when ProduceArtifact completes, payload={id, kind, pillar, path, author}"
  - "ArtifactScored: emitted when ScoreArtifact completes, payload={id, score, dimensions, reviewer}"
  - "ArtifactPublished: emitted when PublishArtifact completes, payload={id, commit_sha}"
  - "ArtifactRetired: emitted when RetireArtifact completes, payload={id, archive_path}"
repository: "ArtifactRepository"
cluster_members:
  - "Frontmatter (value_object)"
  - "Body (value_object)"
  - "QualityScore (value_object) -- see value_object_quality_score.md"
  - "Tag (value_object, collection)"
identity_type: slug
concurrency_strategy: optimistic
tags: [aggregate_root, artifact, knowledge_production, P06, ddd]
tldr: "Artifact aggregate root: owns 4 cluster members (Frontmatter, Body, QualityScore, Tags), enforces 4 invariants, emits 4 domain events."
keywords: [bounded context, aggregate root, value_object, slug string, pipeline, nucleus, peer review, artifact produced, artifact scored]
density_score: 1.0
updated: "2026-04-22"
related:
  - spec_05_skills_runtime
  - p01_kc_pydantic_patterns
  - bld_output_template_aggregate_root
  - p06_kind_cex_artifact_type
  - p01_qg_repo_map
---

# Aggregate Root: Artifact

The central domain entity in CEX's KnowledgeProduction bounded context.
An Artifact is the atomic output unit of the 8F pipeline: one kind, one pillar,
one set of invariants that must never be violated regardless of which nucleus produces it.

## Identity

**Root entity**: Artifact
**Bounded context**: KnowledgeProduction
**Cluster members**: Frontmatter (value_object), Body (value_object), QualityScore (value_object), Tag (collection of value_object)
**Identity field**: `id` (slug string, e.g., `p06_ar_artifact`)
**Identity type**: slug (human-readable, kind-scoped, unique within pillar)

## Invariants

1. `quality` MUST be null until peer review assigns a score via `cex_score.py --apply`. A nucleus NEVER self-scores.
2. `id` MUST match the naming pattern from `N00_genesis/P{xx}/_schema.yaml` for the artifact's pillar (e.g., `p06_ar_*` for aggregate_root in P06).
3. `kind` MUST exist as a key in `.cex/kinds_meta.json` at the moment ProduceArtifact is called.
4. Frontmatter MUST contain the required fields: `id`, `kind`, `pillar`, `version`, `quality`, `tags`, `tldr`.

## Commands

### ProduceArtifact(intent, nucleus_id, builder_path)
- Precondition: 8F pipeline has reached F6 PRODUCE; builder ISOs loaded; context assembled
- Postcondition: artifact file written to correct pillar directory; ArtifactProduced emitted
- Emits: `ArtifactProduced`

### ScoreArtifact(reviewer_id, score, dimensions)
- Precondition: quality == null; reviewer_id is a known peer nucleus or CI bot
- Postcondition: quality set to float in [0.0, 10.0]; ArtifactScored emitted
- Emits: `ArtifactScored`

### PublishArtifact(commit_message)
- Precondition: quality >= 8.0; artifact compiled (cex_compile.py returns 0)
- Postcondition: artifact committed to git; ArtifactPublished emitted
- Emits: `ArtifactPublished`

### RetireArtifact(reason)
- Precondition: artifact exists at current path
- Postcondition: file moved to archive/; status field updated to "retired"
- Emits: `ArtifactRetired`

## Domain Events

### ArtifactProduced
- Trigger: ProduceArtifact command
- Payload: `{id: str, kind: str, pillar: str, path: str, author: str, timestamp: RFC3339}`

### ArtifactScored
- Trigger: ScoreArtifact command
- Payload: `{id: str, score: float, dimensions: {D1: float, D2: float, D3: float, D4: float, D5: float}, reviewer: str}`

### ArtifactPublished
- Trigger: PublishArtifact command
- Payload: `{id: str, commit_sha: str, path: str}`

### ArtifactRetired
- Trigger: RetireArtifact command
- Payload: `{id: str, archive_path: str, reason: str}`

## Repository

Interface: `ArtifactRepository`
- `find_by_id(id: str) -> Optional[Artifact]`
- `find_by_kind(kind: str) -> List[Artifact]`
- `find_below_quality(threshold: float) -> List[Artifact]`
- `save(artifact: Artifact) -> void`
- `delete(id: str) -> void`

Implementation: file system under `N{nucleus}/P{xx}_{domain}/` + `.cex/kinds_meta.json` index

## Boundaries

**Inside cluster**: Frontmatter, Body, QualityScore, Tag collection
**Outside (referenced by ID only)**: Builder (lives in archetypes/builders/), Nucleus (lives in N0X_domain/)

## Strictness Contract (Inventive Pride)

The aggregate root protects 4 invariants -- it cannot do that if its cluster
members can be mutated out from under it. Every cluster value object MUST be:

| Flag | Setting | Why |
|------|---------|-----|
| `frozen=true` | dataclass / Pydantic `frozen=True` | Members hashed into root identity; mutation = corrupted root |
| `slots=true` | dataclass(slots=True) | No surprise attributes leak into the aggregate boundary |
| `kw_only=true` | dataclass(kw_only=True) | Cluster construction is keyword-only; positional args at this boundary are a code smell |

**Reference Python (cluster-aware):**

```python
from dataclasses import dataclass
from typing import Sequence

@dataclass(frozen=True, slots=True, kw_only=True)
class Frontmatter:
    id: str
    kind: str
    pillar: str
    version: str
    quality: float | None    # null until peer review (Invariant 1)
    tags: tuple[str, ...]    # tuple, NOT list -- immutable
    tldr: str

@dataclass(frozen=True, slots=True, kw_only=True)
class Artifact:                       # the aggregate root
    frontmatter: Frontmatter
    body: "Body"
    quality_score: "QualityScore | None"
    tags: tuple[str, ...]

    def __post_init__(self) -> None:
        # Invariant 1: quality is null until peer review
        if self.quality_score is not None and self.frontmatter.quality is None:
            raise ValueError("quality_score set but frontmatter.quality is null")
        # Invariant 4: required frontmatter fields
        for f in ("id", "kind", "pillar", "version", "tldr"):
            if not getattr(self.frontmatter, f):
                raise ValueError(f"frontmatter.{f} required")
```

**Refactor invariant:** to "update" an Artifact, you build a new instance and
assign it. The repository pattern handles persistence; mutation in place is
a domain rule violation enforced by `frozen=True`.

## References

- Quality scoring: `_tools/cex_score.py`
- Compiler: `_tools/cex_compile.py`
- Kind registry: `.cex/kinds_meta.json`
- QualityScore value object: `N03_engineering/P06_schema/value_object_quality_score.md`
- NucleusSignal event: `N03_engineering/P06_schema/event_schema_nucleus_signal.md`

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_05_skills_runtime]] | upstream | 0.34 |
| [[p01_kc_pydantic_patterns]] | upstream | 0.30 |
| [[bld_output_template_aggregate_root]] | related | 0.24 |
| [[p06_kind_cex_artifact_type]] | related | 0.24 |
| [[p01_qg_repo_map]] | downstream | 0.24 |
