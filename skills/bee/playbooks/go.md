# Go practice

Follow the module version and nearby packages. Keep startup wiring small. When lifecycle, persistence or domain rules change independently, compare cohesive packages with keeping them together. Use internal packages for private boundaries and named types where mixing values would violate a rule. Keep names clear at the call site. Prefer concrete types until a consumer needs a small interface. Make the zero value useful where practical. Use a constructor when initialisation must establish an invariant.

Write doc comments for new or changed exported declarations. Start with the declared name and explain what callers rely on, including mutation, ownership, error cases and concurrency guarantees where relevant. Preserve build tags, compiler directives and justified tooling annotations.

Handle errors where a decision is possible. Add context when propagating failures. Use `%w` when callers should inspect the underlying error with `errors.Is` or `errors.As`. Avoid exposing implementation errors unintentionally.

Trace each goroutine to its owner and exit path. Check cancellation, blocked sends, shared state and cleanup on failure. Pass a request context explicitly where cancellation matters.

Use the repository's equivalents of `gofmt` on changed files, `go vet ./...` and `go test ./...` from the appropriate module. Run relevant tests with `-race` for concurrent code. Inspect `go test -json` or verbose results for required cases. Use `-count=1` when fresh execution matters. Report unavailable checks.
