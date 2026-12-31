# DeFLeCT 1.2.0-rc.2 · Private pilot

[Concept](README.md) · [Design](DESIGN.md) · [Examples](EXAMPLES.md)

## Decision · 30 December 2026

A profile can stay online for years. An invitation has its own lifetime. Contact happens wherever the owner chooses.

The earlier iPhone experiment recovered a fictional Signal offer in Chrome after a retry. It demonstrated recovery on that phone. We retired the exchange because screening and handle release belong with the external service. The [historical test](recovery-test.mjs) is separate from the running pilot.

## 31 December 2026

The candidate exposes 15 tools for managing and finding invitations, reporting links and reading 16 [recipes](PLAYBOOK.md). It adds no invitation fields or tables. The web form offers one-way Cairnbin publishing and optional inline viewing in Beta. Contact stays external.

## Tested locally

The website API and AI tools ran against the same PostgreSQL test database with separate test accounts.

- A three-profile AI draft, approval flags, activation, duplicate retry, discovery and withdrawal.
- Cairnbin publication with a simulated provider response.
- Reservations, default dates, scheduled starts across daylight saving time and expiry.
- Multiple categories, unlisted lookup, filtered discovery and pagination.
- Four links, owner confirmation, invalid URLs and duplicate rejection.
- Owner-only changes, renewal, pause, resume, withdrawal, fulfilment and purge.
- Duplicate reports, blocked URLs, domains and suspended IDs.
- Retired exchange, device and recovery routes rejected.

- Ordered batches including blocked and unknown IDs, exact any/all filters and time boundaries.
- AI link changes, stale revisions after web edits, repeated renewal and rejection of premature purge.
- All 16 guide entries retrieved through the packaged worker.

## [Twelve-person exercise](UNIVERSE.md)

The scripted encounters now run with the regression suite. This candidate bounds slow note publication, rejects malformed provider IDs, protects in-progress form inputs during publishing and keeps the edit label accurate when listing changes. The discovery tool now describes how to handle conversational searches.

## Before wider release

Repeat the owner and visitor flow on separate live accounts. The local suite substitutes the identity gateway. It does not publish to external sites.


Test the simplified interface on phones, measure whether Discover helps, exercise report review and rate limits under load, and review retention of legacy pilot data. The local blocklist has no external threat feed. No link carries a safety guarantee.
