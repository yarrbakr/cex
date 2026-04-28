---
id: kc_container_orchestration_patterns
kind: knowledge_card
pillar: P01
title: Container Orchestration Patterns
version: 1.0.0
quality: null
tags: [containers, orchestration, kubernetes, docker, infrastructure]
related:
  - p09_kc_kubernetes_ai_requirement
  - p01_kc_docker_ai_containerization
---
## Overview
Container orchestration is the automated management of containerized
applications across multiple hosts, handling deployment, scaling,
networking, health checks, and recovery. Without orchestration, running
containers in production at scale becomes operationally infeasible: each
host needs manual coordination, scaling is reactive, and failure recovery
falls on humans. Orchestrators turn that into declarative state.
## Major Platforms
| Platform | Strength | Weakness | Best for |
|----------|----------|----------|----------|
| Kubernetes | Largest ecosystem, declarative, multi-cloud | Steep learning curve, operational overhead | Production at scale, polyglot stacks |
| Docker Swarm | Simple, integrated with Docker CLI | Smaller ecosystem, fewer features | Small teams, simpler workloads |
| Nomad | Lightweight, schedules non-container workloads | Smaller community, less tooling | Mixed workloads (VMs + containers + binaries) |
| ECS/Fargate | Managed AWS-native, no control plane to run | AWS lock-in, less portable | AWS-only shops |
Each trades complexity for capability. [[p09_kc_kubernetes_ai_requirement]]
captures the AI-specific layer (GPU scheduling, model serving) that sits
on top of these orchestrators.
## Core Patterns
| Pattern | What it does | Where it shows up |
|---------|-------------|-------------------|
| Declarative desired state | You describe what should run; orchestrator reconciles | Kubernetes Deployments, Swarm services |
| Service discovery | Stable virtual endpoints for ephemeral pods | kube-dns, Consul, Nomad service stanza |
| Rolling updates | Replace instances incrementally with health gating | Deployment.strategy.rollingUpdate |
| Autoscaling | Adjust replica count based on metrics | HPA, KEDA, custom metrics |
| Self-healing | Restart failed containers, reschedule on dead nodes | Liveness/readiness probes, node drain |
The shared abstraction is reconciliation loops: the orchestrator
continuously compares desired state to observed state and acts on the
delta. [[p01_kc_docker_ai_containerization]] covers the container layer
beneath these patterns -- image build, runtime, and registry concerns
stay independent of which orchestrator schedules them.
## Selection Criteria
When choosing a platform, weigh team size against operational maturity,
existing cloud commitments, and workload mix. Kubernetes pays off when
you have enough services that the abstraction overhead amortizes; Swarm
or Nomad fit better with a handful of services and a small ops team.
Managed offerings (EKS, GKE, AKS, Fargate) remove the control-plane
operational burden but lock you to a cloud.
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p09_kc_kubernetes_ai_requirement]] | related | 0.18 |
| [[p01_kc_docker_ai_containerization]] | related | 0.17 |
