# Official Model Context Protocol Registry

- **ID:** `official-mcp-registry`
- **Type:** Public registry / discovery integration
- **Status:** Researching
- **Upstream:** https://registry.modelcontextprotocol.io/
- **License:** NOASSERTION

## What it provides

The official public directory for discovering and publishing Model Context Protocol servers. Registry records expose server identity and distribution metadata, including package/version information where published.

The registry is a discovery and metadata source. It is not itself an MCP client, does not install servers into an agent, and does not certify that a listed server is safe.

## Recommended use in Agent Atlas

- Discover candidate MCP servers by capability.
- Resolve canonical package identifiers and version metadata.
- Cross-check upstream source repositories and publisher identity.
- Track registry metadata separately from Agent Atlas's own review status.

## Security notes

A registry listing is not a security endorsement. Inspect the source, publisher, package provenance, permissions, tool schemas, transport endpoint, authentication, and data handling before recommending or installing a server.

## Evidence

- https://registry.modelcontextprotocol.io/
- https://github.com/modelcontextprotocol/registry

Last checked: 2026-12-18.
