# EDO integration experiment: VocBench → Node-RED

A loopback-only proof of concept for a read-only RDF snapshot candidate. No
institutional endpoint, credentials, project names, user data or approved
ontology artifacts are included. The HTTP service in the test is a mock;
`/fixture/export` is **not** a Semantic Turkey API route.

## Reproduce

Node.js 24.24.0, npm 11.21.3, Node-RED 5.0.11, N3 2.13.12. In this directory:
```sh
npm ci --ignore-scripts --no-audit --no-fund
npm test
```
The tests embed Node-RED, bind both servers to ephemeral loopback ports and
load `flows.json` into a temporary user directory. No credentials or persistent
runtime configuration are supplied. The flow is illustrative: importing it
alone into a normal runtime does not work without the trusted
`functionGlobalContext.checkCandidate` function and loopback fixture port.

## Validated behavior (2026-12-16)

Nine integration tests passed: valid Turtle (two synthetic triples, SHA-256,
byte count), exact repeat digest, non-200 status, wrong media type, malformed RDF,
empty content, oversized body, transport disconnect and redirect refusal.
The transient startup/routing failure was resolved by waiting for flows:started;
the double-response issue was resolved by routing request errors only to Catch.
The result is marked candidate-only, not approved and not published.

Limits: the response size is checked after the HTTP node receives it (not a
streaming memory cap); hash checks byte identity and does not prove RDF semantic
equivalence. No SHACL validation, real VocBench API/authentication, user-interface
extension, model export or release publication has been tested.

## Next steps

1. Confirm installed VocBench/Semantic Turkey versions, authorized test project,
   working graph(s), inference and transformation options, and supported read-only
   export interface. Use the official API guide and client/service implementation
   matching that version; do not guess service URLs.
2. Implement a separately configured least-privilege adapter and test against a
   disposable project. Document graph scope, provenance, and RDF dataset semantics.
3. Link a verified snapshot with the existing release integrity utility and fail
   closed before invoking approved EDO jobs. Add explicit authorization and
   independently reviewed publication gates. No production deployment from this example.

Sources (consulted 2026-12-16):
- https://nodered.org/docs/embedding
- https://nodered.org/docs/user-guide/handling-errors
- https://nodered.org/docs/user-guide/writing-functions
- https://vocbench.uniroma2.it/doc/user/global_data_management.jsf
- https://vocbench.uniroma2.it/doc/user/versioning.jsf
- https://semanticturkey.uniroma2.it/doc/user/web_api.jsf
