# DeFLeCT

**Design proposal v0.12 · 29 December 2026**

DeFLeCT is a time-sensitive connectivity layer for the open web. An ID lets people and AI clients check whether an invitation is still open, even when the page that mentions it is years old. Participation is free. A participant can share one identifier, choose where it leads and withdraw the invitation when it is no longer current.

The design is open for [external review](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13). The prototype remains private. The following examples describe proposed behaviour.

## Minimum public record

| Field | Purpose |
| --- | --- |
| DeFLeCT ID | Resolve one participant-controlled context. Never reassign a retired ID. |
| Discoverability | Set at creation and change at any time. Unlisted by default. Anyone with the ID can resolve and share it. |
| References | Point to selected external profiles, work samples, invitations or contact services. An invitation is optional. |
| Categories | Optional. Select any number of the twelve indexed categories. |
| Free text (Beta) | Optional. Enter up to nine characters of unindexed plain text. |
| Expiry | Set the deadline for this opening. The default is 90 days. Edits preserve it unless the participant explicitly changes it. |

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

## Two paths to discovery

- **Known ID.** A person or client finds an ID on a post, résumé or other permitted source and asks DeFLeCT for the current record.
- **Public feed.** DeFLeCT publishes all active records whose owners opt in, in unranked pages. A client can find a new invitation here even if no search engine has indexed it.

Clients search, follow accessible references, apply private tags and assess relevance. Beyond the preset filter, discovery and ranking stay with clients. If the record and external sources lack context, the client should report that gap or skip the record.

Before publication, show the exact record and explain that anyone can collect links, combine them into profiles and retain copies. Unlisting removes the record from future feed reads while direct lookup continues. Withdrawal or expiry ends both paths. DeFLeCT cannot erase other parties’ copies.

## Use cases

1. **Share an ID.** A writer adds `S17FT-GD093 DeFLeCT (ask your AI)` to a portfolio. A visitor resolves the example ID and follows the selected links. The writer can change the destinations without editing every post.
2. **Publish an invitation.** A grower wants to compare cucumber varieties across different soils. The grower publishes the text with an external host and attaches the link. A compatible client can perform both steps with approval and identify the host before publishing.
3. **Find and reconcile.** A client combines feed records with IDs found in permitted external sources. It merges exact ID matches, checks current availability and keeps unrelated IDs separate. A closed invitation overrides an older post for contact through that ID. A copied ID alone proves neither authorship nor identity.
4. **Ask a question.** A visitor asks the grower about soil conditions through the linked messaging service. That service handles the conversation and notifications. Both parties may continue there without returning.
5. **Request a meet.** Choose an advertised platform, ask blind or offer acceptable platforms. The holder can decline or choose an allowed platform and a handle. A blind request leaves both choices open. The viewer shares no handle. The provider checks consent and current availability before disclosure. A disclosed handle cannot be recalled.
6. **Leave.** An owner can pause, renew, fulfil, withdraw or purge an opening. A closed ID leaves discovery and returns an unavailable response. External copies and conversations remain subject to their hosts’ controls.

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

The private 0.8 website and local MCP exercises use sample data and support multiple categories per ID and independent free text. The Supabase integration is under development. No public database, live contact delivery or cross-client authentication is claimed.

A release test must create an ID in one client, request contact in another and withdraw through the website. A delayed confirmation or retry must release nothing once withdrawal has committed.

## Operating principles

- **Free access.** No subscriptions, advertising, paid placement, data sales or referral fees. If resources run short, limit intake while preserving safety and exit controls.
- **Minimal custody.** Keep invitation text, profiles, messages and handles with the chosen providers. The optional beta label is the only hosted description. Keep private tags with clients. References can reveal personal information. Disclose the minimum operational data needed for ownership, expiry and abuse response.
- **Client choice.** The primary interface is an AI plugin. A website should offer the same controls without requiring an AI subscription. Clients interpret permitted sources and choose how to present them. A client can privately tag an ID “revisit in spring” without sending the label or its reasoning to DeFLeCT.
- **Separate permissions.** Discovery grants no permission to contact, disclose a handle or book a meeting. Limit request rates and provide reporting, blocking and removal controls. Explain where DeFLeCT’s control ends after an external handoff.
- **No retention incentive.** No fabricated participants, follow-up campaigns or relationship tracking. A single introduction can complete the service.

## External review

[Issue #13](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13) seeks concrete tests of cross-platform consent, category indexing and the free-text beta, withdrawal across providers and the smallest workable consent process. Use fictional examples. The [earlier design and pilot record](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/blob/038d3eed6cb7e209a14c369c1b86a5b588236186/projects/deflect/README.md) documents the previous approach.

