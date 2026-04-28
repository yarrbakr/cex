---
id: kc_container_orchestration_patterns
kind: knowledge_card
pillar: P01
nucleus: N04
title: Container Orchestration Patterns
version: 1.0
quality: null
tags: [containers, orchestration, kubernetes, deployment]
---

## Overview

Container orchestration is the automated management of containerized applications across multiple hosts. It handles deployment, scaling, networking, and lifecycle management of containers. Modern orchestration platforms provide:

- **Declarative configuration** — define desired state, platform achieves it
- **Automatic scheduling** — place containers on available resources
- **Self-healing** — restart failed containers, replace unhealthy nodes
- **Rolling updates** — zero-downtime deployments with rollback capability
- **Service discovery** — dynamic DNS and load balancing

## Architecture Patterns

| Pattern | Platform | Best For | Trade-offs |
|---------|----------|----------|-----------|
| **Swarm mode** | Docker | Simple clusters (<50 nodes) | Limited features, active development paused |
| **Kubernetes** | CNCF | Production clusters (50+ nodes) | Operational complexity, steep learning curve |
| **Nomad** | HashiCorp | Multi-workload (containers + VMs) | Smaller ecosystem, less mature |
| **ECS** | AWS | AWS-native deployments | Vendor lock-in, limited portability |

## Kubernetes Overview (Dominant Pattern)

Kubernetes orchestrates containers at scale via:

1. **Pods** — smallest deployable unit (1+ containers + shared network)
2. **Services** — expose pods via stable IP/DNS
3. **Deployments** — manage pod replicas, rolling updates
4. **StatefulSets** — ordered, persistent pod identities (databases)
5. **Jobs/CronJobs** — batch and scheduled work

Architecture: **master node** (control plane) manages **worker nodes** (run containers).

## When NOT to Use Orchestration

- Single-host deployments (use Docker Compose)
- Serverless workloads (use Lambda, Cloud Functions)
- Trivial apps (<10 containers) — orchestration overhead exceeds benefit
- Real-time, latency-critical systems — scheduler overhead may be problematic

## Related Artifacts

[[p09_kc_kubernetes_ai_requirement]] -- Kubernetes requirement specification
[[p01_kc_docker_ai_containerization]] -- Docker containerization patterns
