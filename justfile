# Tasks across every client. Each language also has its own native commands;
# see its README.

default:
    @just --list

# Download the latest published OpenAPI spec into spec/
spec-pull:
    curl -fsSL https://api.hackmd.io/v1/docs/swagger.json -o spec/hackmd-openapi.json

# Regenerate every client from spec/hackmd-openapi.json
codegen: codegen-nodejs codegen-python codegen-go codegen-rust

codegen-nodejs:
    cd nodejs && pnpm codegen

codegen-python:
    cd python && uv run python scripts/codegen.py

codegen-go:
    cd go && go generate ./...

codegen-rust:
    cd rust && cargo run --locked -p xtask -- codegen

# Lint, type-check and run the offline tests of every client
check: check-nodejs check-python check-go check-rust

check-nodejs:
    cd nodejs && pnpm typecheck && pnpm lint && pnpm build && HACKMD_ACCESS_TOKEN=test_token pnpm test

check-python:
    cd python && uv run ruff check . && uv run ruff format --check . && uv run mypy src tests examples && uv run pytest

check-go:
    cd go && test -z "$(gofmt -l .)" && go vet ./... && go test ./...

check-rust:
    cd rust && just check

# Fail if regenerating any client changes committed files
check-generated: codegen
    git diff --exit-code -- nodejs/src/generated python/src go/hackmd.gen.go rust/src/generated
    test -z "$(git status --porcelain -- nodejs/src/generated python/src go rust/src/generated)"
