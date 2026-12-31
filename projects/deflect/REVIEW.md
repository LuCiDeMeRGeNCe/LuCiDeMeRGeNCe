# DeFLeCT 1.1 · Private pilot

[Concept](README.md) · [Design](DESIGN.md) · [Examples](EXAMPLES.md)

## Decision · 30 December 2026

A profile can stay online for years. An invitation has its own lifetime. Contact happens wherever the owner chooses.

The earlier iPhone experiment recovered a fictional Signal offer in Chrome after a retry. It demonstrated recovery on that phone. We retired the exchange because screening and handle release belong with the external service. The [historical test](recovery-test.mjs) is separate from the running pilot.

## 31 December 2026

AI clients can prepare and activate invitations. The web form offers one-way Cairnbin publishing and optional inline viewing in Beta. Contact stays external.

## Tested locally

The website API and read-only AI tools ran against the same PostgreSQL test database with separate test accounts.

- A three-profile AI draft, approval flags, activation, duplicate retry, discovery and withdrawal.
- Cairnbin publication with a simulated provider response.
- Reservations, default dates, scheduled starts across daylight saving time and expiry.
- Multiple categories, unlisted lookup, filtered discovery and pagination.
- Four links, owner confirmation, invalid URLs and duplicate rejection.
- Owner-only changes, renewal, pause, resume, withdrawal, fulfilment and purge.
- Duplicate reports, blocked URLs, domains and suspended IDs.
- Retired exchange, device and recovery routes rejected.

## Before wider release

Test the simplified interface on phones, measure whether Discover helps, exercise report review and rate limits under load, and review retention of legacy pilot data. The local blocklist has no external threat feed. No link carries a safety guarantee.
