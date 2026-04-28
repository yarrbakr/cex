---
id: kc_container_orchestration_patterns
kind: knowledge_card
title: Container Orchestration Patterns
version: 1.0.0
quality: null
tags: [containers, orchestration, kubernetes, docker-swarm, nomad, infrastructure]
related:
  - p09_kc_kubernetes_ai_requirement
  - p01_kc_docker_ai_containerization
---

## Overview

Container orchestration is the automated management of containerized
applications across multiple hosts. It handles deployment, scaling,
networking, secrets, health-checking, and rolling updates so that operators
do not have to wire each container into the cluster by hand. The dominant
patterns differ in their consistency model, scheduling primitives, and
operational surface; the choice maps directly to team size, scale,
and tolerance for control-plane complexity. See
[[p09_kc_kubernetes_ai_requirement]] for AI-workload constraints and
[[p01_kc_docker_ai_containerization]] for the per-container layer that
sits beneath any orchestrator.

## Platform Comparison

| Platform | Control Plane | Scheduling Model | Best Fit | Operational Cost |
|----------|--------------|------------------|----------|------------------|
| Kubernetes | etcd + N control-plane nodes | declarative; reconciler loops | large fleets, polyglot, multi-tenant | high (CNI, CSI, RBAC) |
| Docker Swarm | embedded raft on managers | declarative services | small teams, Compose continuity | low (single binary) |
| Nomad | raft + autopilot | bin-packing; multi-driver | mixed workloads (containers, VMs, batch) | medium |
| ECS / Fargate | AWS-managed | task definitions + services | AWS-native shops | low ops, high lock-in |

## Decision Criteria

- Scale: <50 nodes -> Swarm or Nomad; >100 nodes with multi-team -> Kubernetes
- Workload mix: only containers -> Kubernetes/Swarm; containers + VMs + raw exec -> Nomad
- Team expertise: existing Compose users -> Swarm; SRE bench available -> Kubernetes
- Compliance: regulated workloads benefit from Kubernetes RBAC + admission controllers
- Cost ceiling: Fargate trades hourly premium for zero control-plane ops

## Anti-Patterns

- Running Kubernetes on three nodes for a single team service (control-plane > workload)
- Hand-rolled Compose-on-VM with cron rollouts in lieu of any orchestrator at scale
- Mixing two orchestrators in the same network namespace without a service mesh
- Treating the orchestrator as a config store; secrets and large blobs belong elsewhere

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p09_kc_kubernetes_ai_requirement]] | related | 0.18 |
| [[p01_kc_docker_ai_containerization]] | related | 0.17 |
