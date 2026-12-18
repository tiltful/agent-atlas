# Official Model Context Protocol Registry

- **ID:** `official-mcp-registry`
- **Type:** Public registry / discovery integration
- **Capabilities:** `mcp-discovery`
- **Status:** Researching
- **Upstream:** https://registry.modelcontextprotocol.io/
- **License:** NOASSERTION
- **Last checked:** 2026-12-18

## What it provides

The official community-driven registry for discovering and publishing Model Context Protocol servers. Registry records expose server identity and distribution metadata, including package/version information where published.

The registry is a discovery and metadata source. It is not itself an MCP client, does not install servers into an agent, and does not certify that a listed server is safe.

## Recommended use in Agent Atlas

- Discover candidate MCP servers by capability.
- Resolve canonical package identifiers and version metadata.
- Cross-check upstream source repositories and publisher identity.
- Track registry metadata separately from Agent Atlas's own review status.

## Important limitations

- Publisher namespace ownership checks do not prove that a remote server endpoint is safe.
- The upstream project explicitly states that its experimental AI Catalog endpoint does not contact remote servers or verify ownership of their URLs.
- Registry metadata may change; resolve the publisher's canonical source and pin package versions before recommending an installation.

## Security notes

A registry listing is not a security endorsement. Inspect the source, publisher, package provenance, permissions, tool schemas, transport endpoint, authentication, and data handling before recommending or installing a server.

## Evidence

- https://registry.modelcontextprotocol.io/
- https://github.com/modelcontextprotocol/registry
- https://github.com/modelcontextprotocol/registry#experimental-ai-catalog
