# HackMD API Clients

This repository contains client packages for the [HackMD API](https://hackmd.io/@docs/developer-portal).

## Documentation

- [HackMD Developer Portal](https://hackmd.io/@docs/developer-portal): getting started and creating an API token
- [HackMD API reference](https://api.hackmd.io/v1/docs) (OpenAPI): every endpoint, its parameters and responses. Raw spec: [swagger.json](https://api.hackmd.io/v1/docs/swagger.json)
- [Node.js client reference](https://hackmdio.github.io/api-client/): methods and types of `@hackmd/api`

## Clients

Every client is generated from the same OpenAPI spec, [`spec/hackmd-openapi.json`](./spec/hackmd-openapi.json), and adds the same retries, errors and ETag handling on top. [docs/conformance.md](./docs/conformance.md) lists the shared rules and how each client meets them.

| Language | Package | Generator | Status |
|---|---|---|---|
| [Node.js / TypeScript](./nodejs) | [`@hackmd/api`](https://www.npmjs.com/package/@hackmd/api) | [hey-api openapi-ts](https://heyapi.dev/) | Stable |
| [Python](./python) | `hackmd-api` | [openapi-python-client](https://github.com/openapi-generators/openapi-python-client) | Experimental, unpublished |
| [Go](./go) | `github.com/hackmdio/api-client/go` | [oapi-codegen](https://github.com/oapi-codegen/oapi-codegen) | Experimental, untagged |
| [Rust](./rust) | `hackmd-api` | [progenitor](https://github.com/oxidecomputer/progenitor) | Experimental, unpublished |

## Development

Each client uses its own toolchain (pnpm, uv, Go, Cargo); see its README. The root [`justfile`](./justfile) runs a task across all of them:

```bash
just spec-pull   # download the latest published spec into spec/
just codegen     # regenerate every client
just check       # lint, type-check and run offline tests for every client
```

The repository root is a pnpm workspace for the JavaScript packages only (`nodejs` and `examples/*`). Each language has its own CI workflow, which runs only when its directory or `spec/` changes. Release tags are prefixed per language: `nodejs-v*`, `python-v*`, `rust-v*`, `go/v*`.

## Examples

To help you get started quickly, we provide comprehensive usage examples in the `examples/` directory:

Python, Go and Rust examples live with each client: [`python/examples`](./python/examples), [`go/example_test.go`](./go/example_test.go) and [`rust/examples`](./rust/examples).

### Node.js Example

The `examples/nodejs/` directory contains a complete example project demonstrating:

- User information retrieval
- Note creation and management
- ETag support for caching
- Content updates
- Error handling with retry logic
- Environment variable configuration

To run the Node.js example:

1. Navigate to the example directory: `cd examples/nodejs`
2. Follow the setup instructions in [examples/nodejs/README.md](./examples/nodejs/README.md)
3. Set your HackMD access token
4. Run `pnpm start`

The example includes detailed comments and demonstrates best practices for using the HackMD API client.

### Book Mode Conference Note Example

The `examples/book-mode-conference/` directory contains a TypeScript example for creating a "book mode" conference note system:

- **Book Mode Notes**: Creates a master note that links to all session notes
- **Bulk Note Creation**: Automatically creates individual notes for each conference session
- **TypeScript Implementation**: Full type safety with tsx support for direct execution
- **Configurable Templates**: Customizable note templates and conference settings
- **Hierarchical Organization**: Sessions organized by day and time in the main book
- **Error Handling**: Graceful handling of API failures during bulk operations

To run the book mode conference example:

1. Navigate to the example directory: `cd examples/book-mode-conference`
2. Follow the setup instructions in [examples/book-mode-conference/README.md](./examples/book-mode-conference/README.md)
3. Customize the configuration constants and session data
4. Set your HackMD access token
5. Run `pnpm start`

This example demonstrates advanced usage patterns including bulk operations, team note management, and creating interconnected note structures for conferences or events.

## LICENSE

MIT
