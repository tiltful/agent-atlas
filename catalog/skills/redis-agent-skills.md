# Redis Agent Skills

> Redis-maintained Agent Skills covering core data structures, connections, search/vector retrieval, semantic caching, clustering, security, observability, and Redis Iris integrations.

- **ID:** `redis-agent-skills`
- **Type:** skill
- **Category:** backend / databases / software-engineering
- **Capabilities:** `database-engineering`, `backend-development`, `observability`
- **Status:** researching
- **Upstream:** https://github.com/redis/agent-skills
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Redis-maintained Agent Skills covering core data structures, connections, search/vector retrieval, semantic caching, clustering, security, observability, and Redis Iris integrations.

## When to use it

Use when a project uses Redis or needs Redis-specific data modeling, connection management, search/vector indexing, caching, clustering, ACL/TLS security, or observability guidance.

## When not to use it

Do not install Redis Iris provisioning or product-integration skills unless the project actually uses those products; do not treat a skill as a Redis client or server.

## Compatibility

The upstream repository documents the following compatibility information:

The repository follows the Agent Skills format. Confirm the target agent's discovery path and inspect individual skill requirements.

Agent Skills format compatibility does not guarantee that every client discovers every skill or supports every optional frontmatter field. Check the target platform's current documentation.

## Requirements and installation

See the [official upstream instructions](https://github.com/redis/agent-skills). Select individual skills where supported instead of installing an entire collection by default.

## Security and privacy

Redis security skills cover ACLs and network hardening, but the collection also includes product setup and memory integration workflows. Review each skill and any commands or credentials it requests.

Atlas has not performed an independent code/security review. Review the exact selected skill, its referenced files, scripts, and requested permissions before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/redis/agent-skills)
- [Installation/documentation](https://github.com/redis/agent-skills)
