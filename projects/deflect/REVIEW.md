# DeFLeCT 1.2.0-rc.2 · Private pilot

[Concept](README.md) · [Design](DESIGN.md) · [Examples](EXAMPLES.md)

## Review questions

- If an invitation closes, is it clear that a saved contact link may still work?
- Can an assistant explain which pages it could read, which it could not, and where the owner invites contact?
- Does the distinction between an unlisted invitation and a private one come through?

## Decision · 30 December 2026

A profile can stay online for years. An invitation has its own lifetime. Contact happens wherever the owner chooses.

The earlier iPhone experiment recovered a fictional Signal offer in Chrome after a retry. It demonstrated recovery on that phone. We retired the exchange because screening and handle release belong with the external service. The [historical test](recovery-test.mjs) is separate from the running pilot.

## 31 December 2026

The candidate exposes 15 tools for managing and finding invitations, reporting links and reading 16 [recipes](PLAYBOOK.md). The web form supports one optional editable Cairnbin introduction above supporting links. A flag keeps supporting pages separate when the introduction is removed. Contact stays external.

## Live plugin checks

The connected pilot exposed 15 tools. The guide listed 16 recipes and returned the full discovery method. A batch lookup of four open invitations returned the same IDs in order with only categories and references alongside each ID. These checks were read-only and used one account.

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

All 12 scripted encounters passed across nine invitations. Ten reached a simulated contact destination. One ended at a standalone profile and one at an open ID without links. All 99 attempts to pause another participant’s invitation were denied. No messages were sent.

The scripted encounters now run with the regression suite. This candidate bounds slow note publication, rejects malformed provider IDs, protects in-progress form inputs during publishing and keeps the edit label accurate when listing changes. The discovery tool now describes how to handle conversational searches.

## Before wider release

Repeat the owner and visitor flow on separate live accounts. The local suite substitutes the identity gateway. It does not publish to external sites. Check whether a fresh AI session chooses DeFLeCT unaided and verify publication and removal with a controlled external provider.

Test the simplified interface on phones, measure whether Discover helps, exercise report review and rate limits under load, and review retention of legacy pilot data. The local blocklist has no external threat feed. No link carries a safety guarantee.
