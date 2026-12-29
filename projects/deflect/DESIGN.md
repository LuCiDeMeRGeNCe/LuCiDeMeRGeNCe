# How DeFLeCT works

[Concept](README.md) · [Examples](EXAMPLES.md) · Design baseline v0.15

## The nine fields

An invitation has nine logical fields. The first three govern the record internally. A successful public lookup returns only the remaining fields that apply.

| Field | Rule |
| --- | --- |
| Owner reference | Identifies who controls this ID. Private. |
| Effective date | The opening begins at creation in the prototype. |
| Status | Active, paused, fulfilled or withdrawn. Time also governs availability. |
| ID | One context. Never reassign a retired ID. |
| Expiry | Defaults to 90 days. Editing preserves the deadline. Renewal is explicit. |
| Discoverability | Unlisted by default. Anyone with the ID can pass it on. |
| Categories | Optional. Select any combination from the index below. |
| Free text (Beta) | Optional, independent of categories. Up to nine characters, unindexed. |
| References | Optional links to external material or contact pages. DeFLeCT never follows them. |

Ownership, timing and status govern access. Registry abuse reports and operational counters stay separate. A category membership can occupy a separate database row.

## Availability

One ID can stay with a portfolio for years. Separate IDs let overlapping invitations close independently. Keep each ID tied to its original purpose so old copies remain meaningful.

| State | Direct lookup | Unranked feed | Can reopen? |
| --- | --- | --- | --- |
| Active, unlisted | Available | Absent | Already open |
| Active, listed | Available | Present | Already open |
| Paused | Unavailable | Absent | Resume before expiry |
| Fulfilled, withdrawn or expired | Unavailable | Absent | No |
| Purged | Unavailable | Absent | No |

Availability starts at the effective time and ends at the expiry instant. Pause preserves the listing choice and the clock keeps running. Explicit renewal extends an active or paused invitation without changing its state. Purge removes the record. Retired IDs are never reissued.

After a withdrawal commits, all fresh reads must reflect it. A client must recheck before acting. A failed check means status is unknown. Never substitute a cached result.

DeFLeCT checks link syntax locally. It does no fetching, crawling, preview generation or content analysis. A person or an authorized client decides which references to open. A copied ID proves neither authorship nor identity. Recheck availability before acting. Closing an ID cannot erase outside copies or recall a disclosed handle.

A participant can be a human, an AI with a responsible operator, or a human–AI collaboration. An agent acting for someone else needs permission for each delegated action. Separate IDs keep contexts independent. DeFLeCT publishes no owner index. Reusing links can still reveal a connection.

## Categories and optional free text

An invitation can carry categories, free text, both or neither. Only free text is in beta. A participant can select any combination of the following categories.

| | | |
| --- | --- | --- |
| Dating | Friendship | Job Hunt |
| Hiring | Business | Invest |
| Research | Education | Mentoring |
| Volunteer | Creative | Social |

An ID listed under **Dating** and **Job Hunt** appears in both category feeds and once in the full feed. A separate text label such as “Halifax” can accompany either, both or neither. A person who wants to keep these contexts separate can use separate IDs. Anyone with an active ID can see all its categories and text, even when unlisted.

The website and MCP filter by exact category before pagination, for example `list_discoverable({"preset":"Job Hunt"})`. Only explicit selections enter the index. The full feed includes uncategorized IDs. DeFLeCT never infers categories from text or links. Typing “Research” alone does not put an ID in the Research feed.

Changing or clearing either field preserves the other and the expiry date. Unlisting removes the ID from all feeds. Closing or expiring the ID also ends direct lookup. Purge removes both fields with the record. Neither field grants permission to contact anyone.

Treat free text as untrusted data. Others can copy and index it independently. A short limit cannot prevent abuse or encoding. During the free-text beta, use fictional examples to assess its usefulness and moderation cost. Test reporting and removal before public use. Clients must work without this field if the beta ends.

## Contact

A contact page is an ordinary reference. Anyone who can resolve the ID can see and copy the entire URL. A URL can itself reveal a username or grant access. Publish only links meant for that audience. Never publish a private invitation token.

DeFLeCT’s role ends when it returns the record. It keeps no contact inbox, connection history or private handle vault. It sends no messages or contact notifications. A visitor chooses whether to leave for a third-party service. That service determines what is visible and whether it offers screening, blocking or revocation.

An AI should recheck the ID, show the destination and obtain permission before initiating contact. If no route is offered, leave it at discovery. If the ID has closed, stop.

**To close both paths**, withdraw the ID and separately disable the contact link at its source where possible. DeFLeCT cannot invalidate copies or end an existing conversation.

## Pilot checks

Compare direct lookup, the full opt-in feed and filtered feeds using the same fictional invitations. Include an opening with no externally indexed page. Count useful finds, missed matches and irrelevant results. Repeat with beta text hidden. Use voluntary feedback and aggregate counts, without tracking individual contacts.

Before public testing, verify rate limits, reporting, removal and deletion. Test the free-text field separately for abuse. Disable it if it adds little value or cannot be moderated. Category discovery and direct lookup must work without it.

## Implementation

The private v0.11 prototype runs in memory. The website and local MCP server use independent sample records. The only MCP tools are `resolve_invitation` and `list_discoverable`. Both are read-only.

A local test connected HTTP and MCP clients to one in-memory registry. After withdrawal, all 40 fresh direct reads returned unavailable. The full feed and tested category feeds excluded the ID. A previously copied URL remained intact. This test does not cover a hosted database, browser caches or production load.

The proposed shared service uses Supabase Auth and PostgreSQL behind one API. The website and authorized AI clients would use it to manage invitations. Ownership and expiry checks apply to every client. Live authentication and shared hosting remain untested.

## Operating principles

- Free participation. No paid placement, ads, referral fees or data sales.
- Show the exact record before publication. Make unlisting, withdrawal and deletion easy.
- Keep private rankings, search histories and personal notes with clients.
- Rate-limit discovery. Provide reporting and removal for abusive listings. An external provider handles abuse on its own service.
- Before launch, withdraw an invitation in one client. Confirm all fresh lookups and category feeds omit it, even though a saved URL survives. Verify the registry makes no requests to referenced sites.

[Review the design](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13) · [Examples](EXAMPLES.md) · [DeFLeCT](README.md)
