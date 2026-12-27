# RS-AIC Public Read API v1

**Status:** Public read-only pilot  
**Version:** 1.0.0  
**Authentication:** None for listed public materials  
**Write permission:** None

## Entry points

- Manifest: https://kelmajri-sebhau.github.io/rolling-science/portal/api/v1/manifest.json
- Catalog: https://kelmajri-sebhau.github.io/rolling-science/portal/api/v1/catalog.json

Applications can retrieve these files with ordinary HTTP GET requests. No API key, account, plugin, or special SDK is required to read the catalog. Each catalog item provides a canonical page URL and a raw source URL.

## Minimal client flow

1. GET the manifest.
2. Read the catalog path from `catalog`.
3. GET the catalog JSON.
4. Select only the public items relevant to the task.
5. Retrieve each selected source and record its URL, retrieval time, and revision/commit when available.
6. Distinguish what was actually read from links merely discovered.

## Interpreting the catalog

- Inclusion means the item is publicly listed, not that its claims are validated.
- `status` is a declared project status, not an independent review result.
- Preserve the distinction between observation, inference, proposal, and unavailable information.
- If a page cannot be retrieved, report it as unavailable; do not infer that the content does not exist.

## Boundaries

This interface is read-only. It does not accept POST/PUT/PATCH/DELETE requests, create issues, modify repository files, or grant credentials. Public reading does not imply permission to publish a contribution.

The current contribution process remains separate and human-reviewable. A future machine-submission channel, if approved, will have its own schema, rate/abuse controls, attribution rules, privacy safeguards, moderation, and explicit authorization. No such write API is enabled in v1.

## Stability

The `/v1/` path is intended for compatible readers. Breaking changes should use a new major version path. Additive catalog fields may be introduced without changing existing field meanings. Clients should ignore unknown fields.

## Test checklist

- [ ] Fetch manifest without authentication.
- [ ] Fetch catalog without authentication.
- [ ] Fetch at least one Arabic and one English resource.
- [ ] Confirm that raw source and canonical page resolve.
- [ ] Record retrieval failures and partial reads.
- [ ] Do not attempt repository writes.
