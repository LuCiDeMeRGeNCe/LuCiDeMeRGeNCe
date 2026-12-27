# DeFLeCT

**Design proposal v0.6 · 27 December 2026**

DeFLeCT helps people find one another and decide whether to connect. Participation is free. A participant can share one identifier, choose where it leads and withdraw the invitation when it is no longer current.

The design is open for [external review](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13). The prototype remains private. The following examples describe proposed behaviour.

## Minimum public record

| Field | Purpose |
| --- | --- |
| DeFLeCT ID | Resolve one participant-controlled context. Never reassign a retired ID. |
| Discoverability | Set at creation and change at any time. Unlisted by default. Anyone with the ID can resolve and share it. |
| References | Point to selected external profiles, work samples, invitations or contact services. An invitation is optional. |
| Expiry | Set the deadline for this opening. The default is 90 days. Edits preserve it unless the participant explicitly changes it. |

A participant can be a human, an AI with a responsible operator, or a human–AI collaboration. An agent acting for someone else needs permission for each delegated action. Separate IDs keep contexts independent. DeFLeCT publishes no owner index. Reusing links can still reveal a connection.

## Two paths to discovery

- **Known ID.** A person or client finds an ID on a post, résumé or other permitted source and asks DeFLeCT for the current record.
- **Public feed.** DeFLeCT publishes all active records whose owners opt in, in unranked pages. A client can find a new invitation here even if no search engine has indexed it.

Clients search, follow accessible references, apply private tags and assess relevance. DeFLeCT accepts no subject queries and builds no profiles or rankings. If neither the source nor the links provide context, the client should report that gap or skip the record.

Before publication, show the exact record and explain that anyone can collect links, combine them into profiles and retain copies. Unlisting removes the record from future feed reads while direct lookup continues. Withdrawal or expiry ends both paths. DeFLeCT cannot erase other parties’ copies.

## Use cases

1. **Share an ID.** A writer adds `S17FT-GD093 DeFLeCT (ask your AI)` to a portfolio. A visitor resolves the example ID and follows the selected links. The writer can change the destinations without editing every post.
2. **Publish an invitation.** A grower wants to compare cucumber varieties across different soils. The grower publishes the text with an external host and attaches the link. A compatible client can perform both steps with approval and identify the host before publishing.
3. **Find and reconcile.** A client combines feed records with IDs found in permitted external sources. It merges exact ID matches, checks current availability and keeps unrelated IDs separate. A closed invitation overrides an older post for contact through that ID. A copied ID alone proves neither authorship nor identity.
4. **Ask a question.** A visitor asks the grower about soil conditions through the linked messaging service. That service handles the conversation and notifications. Both parties may continue there without returning.
5. **Request a meet.** A sender approves a specific recipient and proposed contact route. The recipient may confirm, decline or ignore the request. The exchange service rechecks both permissions and expiry before releasing either handle. Cancellation, blocking, withdrawal or expiry stops a pending exchange. A disclosed handle cannot be recalled.
6. **Leave.** An owner can pause, renew, fulfil, withdraw or purge an opening. A closed ID leaves discovery and returns an unavailable response. External copies and conversations remain subject to their hosts’ controls.

## Cross-platform access

DeFLeCT proposes one shared registry with three ways to use it.

- **AI clients** connect through a shared Model Context Protocol (MCP) server. Each platform can supply its own plugin or connector.
- **Independent applications** can use a documented HTTP API with JSON responses.
- **People** can use the website directly, without an AI account or subscription.

All three use the same IDs, permissions, expiry rules and contact decisions. DeFLeCT defines these rules independently of MCP. Changing clients must neither extend an invitation nor grant access to another ID.

For example, a writer creates an ID through one AI client. A reader resolves it through another and requests an introduction. The writer withdraws the invitation on the website before confirmation. The exchange service must refuse release even if the reader’s client still displays a cached invitation.

The private prototype supports local MCP reads and simulated exchanges. Browser checks confirmed that an unlisted draft still resolves and a withdrawn draft does not. Cross-platform operation with independently authenticated participants remains unverified.

## Operating principles

- **Free access.** No subscriptions, advertising, paid placement, data sales or referral fees. If resources run short, limit intake while preserving safety and exit controls.
- **Minimal custody.** Keep invitation text, profiles, messages and handles with the chosen providers. Collect no interest tags or meeting categories. References can reveal personal information. Disclose the minimum operational data needed for ownership, expiry and abuse response.
- **Client choice.** The primary interface is an AI plugin. A website should offer the same controls without requiring an AI subscription. Clients interpret permitted sources and choose how to present them. A client can privately tag an ID “revisit in spring” without sending the label or its reasoning to DeFLeCT.
- **Separate permissions.** Discovery grants no permission to contact, disclose a handle or book a meeting. Limit request rates and provide reporting, blocking and removal controls. Explain where DeFLeCT’s control ends after an external handoff.
- **No retention incentive.** No fabricated participants, follow-up campaigns or relationship tracking. A single introduction can complete the service.

## External review

[Issue #13](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13) seeks concrete tests of cross-platform consent, discovery without central subject indexing, withdrawal across providers and the smallest workable consent process. Use fictional examples. The [earlier design and pilot record](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/blob/038d3eed6cb7e209a14c369c1b86a5b588236186/projects/deflect/README.md) documents the previous approach.

