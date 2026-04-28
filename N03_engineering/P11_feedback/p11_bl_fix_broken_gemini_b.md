---
id: kc_container_orchestration_patterns
title: Container Orchestration Patterns
kind: knowledge_card
version: 1.0.0
quality: null
tags: [containers, orchestration, kubernetes, docker-swarm, nomad, infrastructure]
related:
  - p09_kc_kubernetes_ai_requirement
  - p01_kc_docker_ai_containerization
---

## Overview

Container orchestration automates the management of containerized applications by handling:

| Aspect                  | Description                                                                                     |
|-------------------------|-------------------------------------------------------------------------------------------------|
| Deployment & Scaling    | Automated deployment, scaling, and management of container lifecycles.                          |
| Networking              | Facilitates service-to-service communication and external access.                               |
| Secrets Management      | Secure handling of sensitive data like passwords and API keys.                                  |
| Health Checking         | Monitors application health and performs self-healing actions.                                  |
| Rolling Updates         | Enables seamless updates with minimal downtime.                                                 |
| Complexity Management   | Abstracts underlying infrastructure complexity, mapping choices to team size, scale, and complexity tolerance. |

See [[p09_kc_kubernetes_ai_requirement]] for AI-workload constraints and [[p01_kc_docker_ai_containerization]] for the per-container layer that sits beneath any orchestrator.

## Platform Comparison

| Platform | Control Plane | Scheduling Model | Best Fit | Operational Cost |
|----------|--------------|------------------|----------|------------------|
| Kubernetes | etcd + N control-plane nodes | declarative; reconciler loops | large fleets, polyglot, multi-tenant | high (CNI, CSI, RBAC) |
| Docker Swarm | embedded raft on managers | declarative services | small teams, Compose continuity | low (single binary) |
| Nomad | raft + autopilot | bin-packing; multi-driver | mixed workloads (containers, VMs, batch) | medium |
| ECS / Fargate | AWS-managed | task definitions + services | AWS-native shops | low ops, high lock-in |

## Key Components of Orchestration

| Component          | Description                                                                     | CEX Builder Mapping |
|--------------------|---------------------------------------------------------------------------------|---------------------|
| Control Plane      | Manages cluster state, scheduling, and API.                                     | `control-plane-builder` |
| Worker Nodes       | Hosts the containerized applications.                                           | `node-builder`      |
| Container Runtime  | Software responsible for running containers (e.g., Docker, containerd).         | `runtime-builder`   |
| Service Discovery  | Enables services to find and communicate with each other.                       | `service-discovery-builder` |
| Load Balancer      | Distributes incoming traffic across multiple instances of a service.            | `load-balancer-builder` |
| Secrets Management | Securely stores and manages sensitive information like passwords and API keys. | `secrets-manager-builder` |

## Decision Criteria

| Criterion      | Condition                                                    | Recommended Orchestrator                               |
|----------------|--------------------------------------------------------------|--------------------------------------------------------|
| Scale          | <50 nodes                                                    | Swarm or Nomad                                         |
| Scale          | >100 nodes with multi-team                                   | Kubernetes                                             |
| Workload Mix   | Containers only                                              | Kubernetes / Swarm                                     |
| Workload Mix   | Containers, VMs, raw exec                                    | Nomad                                                  |
| Team Expertise | Existing Compose users                                       | Swarm                                                  |
| Team Expertise | SRE bench available                                          | Kubernetes                                             |
| Compliance     | Regulated workloads                                          | Kubernetes (RBAC, admission controllers)               |
| Cost Ceiling   | Trades hourly premium for zero control-plane ops             | Fargate (AWS-native shops)                             |

## Anti-Patterns

- Running Kubernetes on three nodes for a single team service (control-plane > workload)
- Hand-rolled Compose-on-VM with cron rollouts in lieu of any orchestrator at scale
- Mixing two orchestrators in the network namespace without a service mesh
- Treating the orchestrator as a config store; secrets and large blobs belong elsewhere

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p09_kc_kubernetes_ai_requirement]] | related | 0.18 |
| [[p01_kc_docker_ai_containerization]] | related | 0.17 |
