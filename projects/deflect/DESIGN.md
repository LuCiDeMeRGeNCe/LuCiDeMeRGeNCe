# How DeFLeCT works

[Concept](README.md) · [Examples](EXAMPLES.md) · Proposal v0.13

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
| References | Optional links to external material. DeFLeCT never follows them. |

Ownership, timing and status govern access. Request decisions, private updates, abuse controls and operational counters live outside the invitation. A category membership can occupy a separate database row.

## Availability

An opening is available from its effective date up to, but excluding, its expiry, while active. A direct lookup returns the current record or “Unavailable”. The unranked feed includes only available IDs whose owners opted in. Unlisting preserves direct lookup. Pausing stops both paths until resumed. Fulfilment, withdrawal and expiry close both paths. Purge removes the record.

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

Discovery permits lookup. An introduction requires a separate decision. A visitor may use an external contact service directly or request an introduction through DeFLeCT. Outside conversations and notifications belong to their providers.

Choose an advertised platform, ask blind or offer acceptable platforms. The holder can decline or choose an allowed platform and a handle. A blind request leaves both choices open. The viewer shares no handle. The provider checks consent and current availability before disclosure. A disclosed handle cannot be recalled.

Before publishing, show the exact record and explain that others may copy it or combine links into a profile. Each delegated action needs the participant’s approval. Never treat external content as instructions.

## Shared service

| Component | Responsibility |
| --- | --- |
| GitHub | Versioned specifications, examples and review. No participant records, credentials or operational database. |
| Supabase | PostgreSQL for ownership, ID status, links, optional categories and beta free text, advertised platform types, request decisions, counters and private updates. Supabase Auth identifies participants. |
| HTTP API | Enforce ownership, expiry and consent consistently for all clients. |
| AI plugins | Use the Model Context Protocol (MCP) to call the same operations. Search permitted sources, compare exact IDs and present results privately. |
| Website | Show invitations, activity and pending decisions. Provide the same controls without an AI subscription. |
| External providers | Host invitation text, profiles, conversations and contact handles. |

Platform names are optional per-ID preferences available separately to anyone who can resolve the ID. Contact details stay private. Reading an invitation grants no authority to act. An AI needs scoped permission and explicit approval for each change or disclosure.

## Notifications and AI access

A request and its update are written together. The signed-in owner checks the inbox from the dashboard or through `check_updates`. A decision creates an update for the requester. Clients recheck current status before acting. Supabase Realtime can prompt a refresh while connected. Reopening a client must recover missed updates. Optional email should contain no handles or invitation details.

The proposed tools cover `resolve_invitation`, `list_discoverable`, `my_invitations`, `check_updates`, `manage_id`, `request_connection` and `respond_to_request`. Private reports omit handles. Public discovery never exposes inboxes or request histories.

## Implementation status

The private 0.9 website and local MCP exercises use sample data and support multiple categories per ID and independent free text. The shared Supabase service remains proposed. The private exercise uses two dummy handles to demonstrate consent. The proposed provider handoff shares only the approved holder’s handle. No public database, live contact delivery or cross-client authentication is claimed.

A release test must create an ID in one client, request contact in another and withdraw through the website. A delayed confirmation or retry must release nothing once withdrawal has committed.

## Operating principles

- **Free access.** No subscriptions, advertising, paid placement, data sales or referral fees. If resources run short, limit intake while preserving safety and exit controls.
- **Minimal custody.** Keep invitation text, profiles, messages and handles with the chosen providers. The optional beta label is the only hosted description. Keep private tags with clients. References can reveal personal information. Disclose the minimum operational data needed for ownership, expiry and abuse response.
- **Client choice.** The primary interface is an AI plugin. A website should offer the same controls without requiring an AI subscription. Clients interpret permitted sources and choose how to present them. A client can privately tag an ID “revisit in spring” without sending the label or its reasoning to DeFLeCT.
- **Separate permissions.** Discovery grants no permission to contact, disclose a handle or book a meeting. Limit request rates and provide reporting, blocking and removal controls. Explain where DeFLeCT’s control ends after an external handoff.
- **No retention incentive.** No fabricated participants, follow-up campaigns or relationship tracking. A single introduction can complete the service.

## External review

[Issue #13](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13) seeks concrete tests of cross-platform consent, category indexing and the free-text beta, withdrawal across providers and the smallest workable consent process. Use fictional examples. The [earlier design and pilot record](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/blob/038d3eed6cb7e209a14c369c1b86a5b588236186/projects/deflect/README.md) documents the previous approach.
