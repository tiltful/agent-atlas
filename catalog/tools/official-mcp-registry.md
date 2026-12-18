# Official Model Context Protocol Registry

- **ID:** `official-mcp-registry`
- **Type:** integration
- **Capabilities:** `mcp-discovery`
- **Status:** verified
- **Upstream:** https://registry.modelcontextprotocol.io/
- **License:** NOASSERTION (upstream licensing transition)
- **Latest repository release:** v1.8.37 (2026-12-18)
- **Last checked:** 2026-12-18

## What it provides

The official community-driven registry for discovering and publishing publicly accessible Model Context Protocol servers. Registry records expose standardized `server.json` metadata, including server identity, package/version information, remote URLs, transports, and installation configuration.

The hosted registry is currently in preview. Breaking changes or data resets may occur before general availability. The repository's license file describes a transition: new code/spec contributions are Apache-2.0, documentation is CC BY 4.0, and some earlier contributions remain MIT. Atlas therefore records the overall license as NOASSERTION rather than claiming a single license.

## Recommended use in Agent Atlas

- Discover candidate MCP servers by task capability.
- Resolve canonical server names, package identifiers, remote transports, and version metadata.
- Cross-check namespace and publisher identity against the claimed source.
- Use the official registry as one discovery source, then verify the actual server independently.

## Important limitations

- The registry is a metadata source, not an MCP client, installer, security scanner, or compatibility guarantee.
- Publisher namespace verification proves control of the published name, not necessarily control of a remote endpoint URL.
- For remote-only servers, the registry does not verify control of the remote URL.
- The experimental AI Catalog endpoint does not contact remote servers or verify ownership of their URLs.
- Security scanning is delegated to underlying package registries and downstream aggregators; the registry itself focuses on metadata and namespace authentication.
- Registry metadata may change. Resolve the publisher's canonical source and pin package versions before recommending an installation.

## Permission classes

`network-egress`, `external-data-transfer`

## Data flows

| Direction | Data | Recipient / purpose |
| --- | --- | --- |
| Outbound | Server name, search terms, and API query parameters | Public registry API for metadata search and retrieval |
| Inbound | server.json metadata, publisher namespace, package identifiers, remote URLs, transports, headers, and installation configuration | Agent context for candidate discovery and subsequent verification |

## Security notes

**Metadata source verified; not a security endorsement of listed servers.**

Treat all descriptions, URLs, package identifiers, remote endpoints, and installation arguments returned by the registry as untrusted discovery data. Independently inspect the source, publisher, package provenance, permissions, tool schemas, transport endpoint, authentication, and data handling before recommending or installing a server.

## Evidence

- [Public registry](https://registry.modelcontextprotocol.io/)
- [Official API documentation](https://registry.modelcontextprotocol.io/docs)
- [Repository](https://github.com/modelcontextprotocol/registry)
- [v1.8.37 release](https://github.com/modelcontextprotocol/registry/releases/tag/v1.8.37)
- [Registry overview and trust model](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/about.mdx)
- [Remote server ownership limitations](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/remote-servers.mdx)
- [Official Registry API](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/api/official-registry-api.md)
- [License transition](https://github.com/modelcontextprotocol/registry/blob/main/LICENSE)
