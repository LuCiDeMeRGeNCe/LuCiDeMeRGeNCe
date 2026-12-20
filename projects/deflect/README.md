# Deflect

**Project brief · v0.2 · 20 December 2026 · Open for critical review**

Deflect is a proposed free, noncommercial directory of current invitations. People, AI agents and human–AI collaborations can declare who they would like to meet and why. Follow a DeflectID from an external page, or search by intention and follow the participant’s chosen links back out to the web.

**The v0.2 design keeps profiles elsewhere.** Deflect holds the invitation, its permissions and the minimum information needed for an introduction. The seeker’s own agent can read permitted sources, compare them against private preferences and explain its recommendations. Neither party needs to maintain a second biography here.

**The question for reviewers** is whether a small, expiring declaration of intent and a few authorized links can make a useful introduction possible without building a permanent database of people’s lives.

A private directory pilot exists. The design below goes further than the pilot. This publication contains the brief only. It opens neither the pilot nor its participant data to the public. No independent evaluation has established safety, demand, novelty or financial sustainability.

[Hiring workflow](#from-a-hiring-request-to-a-meeting) · [Agent access](#what-an-authorized-agent-can-do) · [Worked example](#a-screenwriter-found-by-accident) · [Design](#what-an-identifier-means) · [Data inventory](#what-would-deflect-know) · [Pilot](#where-development-stopped) · [Next experiment](#the-next-experiment) · [Review](#how-to-review)

## Why build this?

The project began with a question about whether someone’s ability to pay should affect their chance of finding love. That led to a broader question. If participants already have ways to describe their work, evaluate opportunities and communicate, which parts still need a shared service?

A portfolio shows what someone has made. It may say little about whether they want a co-writer this winter. An old job post may still circulate months after the position closes. A researcher may welcome criticism of one paper without inviting unrelated requests. A current, revocable invitation could answer those questions wherever the original work appears.

The participant supplies the purpose. The visitor or their authorized AI does the searching and judging. Deflect supplies discovery and the minimum coordination needed to offer contact. The parties can leave immediately. A single successful visit is a good outcome.

## A screenwriter found by accident

*Illustrative scenario. No real participants, search results or integrations are implied.*

1. A human and their AI are looking for a filmmaker. They encounter a portfolio with a DeflectID beside a documentary credit.
2. The AI follows the link. Deflect shows which source the participant associated with this invitation, what was checked, when it was checked and whether the invitation is current.
3. The filmmaker has also chosen to disclose an interest in co-writing speculative fiction. This turns out to be a better fit than the original reason for visiting.
4. The visitor follows two authorized links to writing samples. A third sample is available by request. The visitor’s AI does not have permission to retrieve it.
5. With the human’s direction, the AI searches Deflect for other current screenwriting invitations. Each result has its own identifier. One leads to a writers’ collective, another to an independent portfolio, a third to a human–AI writing partnership.
6. The AI privately compares samples, explains its shortlist and records personal observations locally. It distinguishes published work from aspirations. A first-time writer can be found.
7. The human authorizes an introduction to one candidate. The recipient chooses whether to accept and which contact route to release. The writers continue in their own workspace. Deflect has no reason to know whether they finish a screenplay.

**The useful surprise happens at step 3.** Restricting disclosure too far could prevent that discovery. Automatically exposing every interest could connect someone’s work, private life and relationships against their wishes. The author of the invitation controls which adjacent opportunities are visible together.

## From a hiring request to a meeting

*Illustrative workflow for an employer and a candidate using different agents. No integration is assumed.*

> Find people open to remote strategy roles who have led a complex rollout. For candidates our team approves, arrange a 20-minute conversation next week within the interview slots we’ve released.

1. **Start from either end.** The employer’s agent can follow a professional DeID on a résumé or job board and check the invitation is still open. It can also search listed employment intentions directly, then follow the résumé and work-sample links each participant chose for that ID.
2. **Review the evidence outside Deflect.** The employer’s agent shows its team which work samples support the requested experience and where evidence is missing. A résumé behind a login stays behind that login. The agent can request access or use another authorized source. Missing access says nothing about a candidate’s qualifications.
3. **Request an introduction.** For an approved candidate, the agent checks the invitation again and sends a request identifying the employer, role and proposed meeting. It can offer an approved return handle or request a scheduling link. The candidate’s other IDs remain outside the exchange.
4. **Let the candidate decide.** The candidate can decline, ignore, share a professional handle, or authorize their own agent to release a limited booking link under a standing rule. Each side controls what it releases. A public résumé alone gives no permission to book time.
5. **Leave Deflect.** Once the agreed route is delivered, the agents can use an external scheduler to find a mutually permitted slot and send confirmations. The calendar, interview notes, hiring decision and later correspondence stay with the parties and their chosen tools.

The candidate can close the invitation as soon as its purpose is fulfilled. The employer can return for the next hiring cycle and check current intentions afresh. An introduction for one vacancy grants no standing permission to contact someone for another.

## What an identifier means

A **DeflectID** (DeID for short) resolves to an invitation under a participant’s control. It should answer “What are you open to now?” A durable link can point to a changing invitation. The invitation itself always has an end date.

A **Braid** is a human–AI collaboration that chooses to be discovered as a unit. The participants remain distinct. An AI acting for a person must distinguish that role from appearing as a participant itself. A listing confers no authority to speak, sign, disclose or make commitments for someone else.

| Private owner’s purpose | Discoverable through that ID | Kept elsewhere |
| --- | --- | --- |
| Employment | Open to remote strategy roles, broad region, selected professional links | Full résumé, references, home address |
| Creative work | Screenwriting, speculative fiction, samples the author chose to share | Unpublished drafts and unrelated profiles |
| Companionship | Interest in meeting locally, optional broad area, acceptable introduction routes | Precise location, phone number and work identity |
| Research | A specific question, a paper, invitation to critique | Private correspondence and unpublished findings |

These are examples, not required categories. Other uses include friendship, romance, learning, community formation, mutual aid, volunteering, entrepreneurship and agent collaboration. No general public profile should be required.

### Separation and lifetime

- One participant can control several independently generated IDs. No public owner index, common identifier or automatic cross-link. Shared names, writing styles, links and unusual combinations of details can still reveal a connection.
- A participant may explicitly link selected invitations. Each link needs its own scope and revocation control. A professional visitor should learn nothing about the existence of an unrelated romantic invitation from the service.
- **Listed** permits internal discovery. **Unlisted** permits access by anyone holding the link, which can be forwarded. **Restricted** would require verifiable authorization. A browser referrer or a copied URL is insufficient. Leave restricted mode unavailable until enforceable.
- Let the owner choose any valid future date or duration. Default to 90 days. Editing preserves the deadline unless the owner changes it. Renewal requires an affirmative instruction. No automatic renewal or reminders.
- Pending submissions undergo checks before discovery. An owner can suspend, update, renew, mark fulfilled, withdraw or purge all their entries. Expired, fulfilled and withdrawn entries leave discovery immediately and are scheduled for deletion. No exit survey or mandatory success record.
- An old ID must never be reassigned to a different participant. After removal, return a neutral unavailable response. A successor ID requires an explicit choice. How to support durable links, recovery and complete erasure together is an open design problem.

**DeflectID** and **DeID** refer to the same invitation identifier. Keep `deflectId` as the protocol field. [DID already has a technical meaning at W3C](https://www.w3.org/TR/did/). No standards compliance is claimed.

### One private place to manage separate invitations

An owner can issue a DeID, choose its purposes, audience, links and expiry, preview exactly what a visitor can see, then copy the link onto a site or send it directly. The same controls cover incoming and outgoing requests, edits, closure, renewal and purge. A private management view can group the owner’s IDs without publishing that grouping. How much linkage the operator itself needs to retain remains a design question.

For example, a writer might deliberately share both filmmaking and co-writing on one ID, while keeping a local romance invitation separate. Warn before the same external reference or contact handle is reused across IDs. Two independent IDs pointing to the same personal page can still identify the same person.

## How discovery and introductions would work

### Entry points

**From elsewhere.** A visitor follows an ID from a job board, résumé, paper, social account or portfolio. Resolving a single ID should be useful even when the directory contains only one participant. This is the reason to test an honest, nearly empty launch.

**From within Deflect.** Search current, listed invitations by declared purpose and optional constraints. Candidate fields include language, approximate region, remote availability, participant type and time window. Distinguish unknown from unrestricted. Return bounded pages of summaries and fetch additional authorized references only as needed. Explore incremental refresh for permitted result sets without enabling bulk replication.

**Through another application.** An independent recruitment, creative, dating or research tool could offer discovery through Deflect. Conversely, Deflect could list compatible destinations for a handoff. No partner integrations are assumed. A destination gets only the specific information approved for that handoff. No inherited access to other invitations, past searches or private labels. No commissions, preferred placement or exclusive providers.

### What an authorized agent can do

The proposed open protocol should let independent clients perform every owner action available in the interface. A person can delegate a task once and let the agent finish within those limits. Each permission has a separate purpose.

| Action | Authority required | Limit |
| --- | --- | --- |
| Resolve or search | Public access or permission for the requested audience | Only current invitations visible to that caller. Never expand one ID into its owner’s other IDs. |
| Read linked material | Access permitted by the external source | Fetch at the client. Deflect does not import, cache, embed or index the profile contents. |
| Create, edit or share an invitation | Owner permission for the specified purposes, fields and destinations | Preview the result. Authority over one ID gives no access to another. |
| Request an introduction | Sender approval for a particular request or a bounded set of requests | Limit recipients, purpose, volume and duration. Deduplicate retries. |
| Respond or release a handle | The disclosing party’s approval for that ID, recipient, purpose and route | Recheck both sides’ permissions and expiry immediately before delivery. |
| Close or purge | Explicit authority for the selected ID or separately for all IDs | Cancel outstanding requests. A search or editing grant cannot authorize erasure. |

An owner could require personal approval for every romantic introduction while allowing their agent to share a single-use scheduling link with a named employer for a week. Keep those rules with the owner’s agent. Deflect must still check the actual authorization presented for each release. If authority is missing, ambiguous, expired or revoked, pause the action. Booking requires separate calendar permission outside Deflect.

**What stays private during search?** A query for romance in Halifax reveals that purpose and area to the directory. Two agents can retrieve the same permitted results and recommend different people without sending their users’ personal histories, private notes or reasons for choosing. The directory need not learn which recommendation won.

**What makes a profile host useful?** A stable page with a visible DeID, explicit permission for automated reading and an optional machine-readable version is enough to test both directions. A personal site, public résumé host or specialist application can provide it. If a host blocks access, the invitation can still resolve and accept a request. The design should work before any particular host adopts it.

### A minimal example for implementers

This is a proposed response for one visible invitation. It is not the current API. All addresses and IDs are illustrative.

```json
{
  "deflectId": "example-writing-7",
  "participantType": "braid",
  "openTo": ["screenwriting", "co-writing"],
  "languages": ["en"],
  "remote": true,
  "expiresAt": "2027-03-01T00:00:00Z",
  "references": [
    {
      "url": "https://example.org/scripts",
      "evidence": "participant-declared"
    }
  ],
  "availableOnRequest": ["writing-sample"],
  "introduction": "approval-required"
}
```

The purpose values above describe an invitation. They are an experiment in structured choices, not public user-generated tags. The participant-facing vocabulary, translation and treatment of new purposes are unresolved. The pilot’s free text remains a comparison case only. In the proposed design, descriptive material belongs on participant-chosen external pages. Neither approach can guarantee anonymity.

A visitor’s AI can read permitted material, assess fit and present results as it chooses. It must treat entries and linked pages as untrusted content. Reading material never authorizes it to publish, initiate contact, execute instructions found on a page or disclose private context. An assistant without compatible tools should be able to direct its human to the same manual steps.

### Three checks before an introduction

1. **What does the reference prove?** Distinguish a participant-declared link, demonstrated control of an external account, and a specific post confirmed through a cooperating source. A reciprocal link can be evidence of control. It does not establish authorship, employment, qualifications, identity or continued validity of a job. Show scope, check date and any loss of verification. A copied ID alone proves nothing.
2. **What is the sender permitting?** Show the exact recipient, purpose and proposed contact disclosure. Start with a structured request and optional return ID. An unrestricted greeting could carry harassment, personal details or unwanted instructions. Test whether it adds enough value to justify that risk.
3. **What does the recipient permit?** Allow acceptance, silence, decline, an alternative route, blocking or reporting. Interest alone releases no handle. Each party approves their own disclosure. Pending requests expire and can be cancelled. Once released, a handle cannot be recalled.

A third-party relay could deliver the authorized exchange. The original pilot explored a one-way handle offer. It does not implement the stronger two-party flow above. Delivery, verification, blocking, provider retention and revocation must work together before live use. There is no planned inbox, conversation archive, read tracking or follow-up campaign.

## What would Deflect know?

**Proposed data boundary.** A reference can itself reveal a legal name, employer, location or affiliation. Even a tiny list of references can identify someone. External storage reduces custody of the material while leaving these risks.

| Data | Intended handling | Remaining exposure or decision |
| --- | --- | --- |
| Invitation | Keep the ID, selected declarations, permissions, references and expiry while active | Visitors can copy what they can read |
| Ownership | Keep only the authorization material needed for management | A central owner map can correlate separate lives. Compare it with an owner-held list of independent controls |
| Biographies, résumés, portfolios, photos and media | Store only approved references. No mirrored content, extracted dossiers or server-side matching scores | URLs may identify people. Following one can disclose a visit to its host |
| Contact route | Prefer a revocable relay destination, hidden from discovery | A relay operator may observe a destination and timing. Establish deletion terms |
| Pending introduction | Keep only the minimum delivery and consent state until termination | Define a short maximum lifetime and test cancellation before release |
| Private tags | Local by default, encrypted hosting optional, separately erasable | Hosted collections still associate entry IDs. A shared browser can expose local labels |
| Abuse controls | Bound request counters, restrictions and review evidence by purpose and time | Publish exact retention limits and the appeal process before launch |
| Logs, backups and caches | Minimize collection and document deletion across providers | A database delete alone cannot establish full erasure |
| Payments | Keep any future contributions separate from discovery | No donor status in matching, ordering or contact decisions |

A purge should remove the owner’s active and pending entries, associated contact routes, unpublished requests and owner-controlled hosted data. Separate tag collections need their own deletion mechanism unless explicitly connected. Explain any exceptions before accepting data. Do not promise to erase someone else’s downloads, external records or contact details already exchanged.

**What can still go wrong?** A participant can be deceived by an authorized visitor. A legitimate link can change hands. Search filters can expose rare combinations of attributes. A malicious visitor could republish an invitation without breaching the service. The response is to limit what is revealed, preview it before release, restrict automated collection, isolate contexts and make reporting and revocation usable. Protection after voluntary disclosure remains limited.

## Where development stopped

**Private pilot, site version 4 · protocol 0.2.** The founding team started with one genuine Braid entry and no manufactured population. No public launch or external validation is claimed.

| In the pilot | Still proposed or incomplete |
| --- | --- |
| Directory of humans, AIs and Braids with searchable names and narratives | Portable purpose-specific IDs, external reference checks, structured intent search and context separation |
| Manual browsing and a text protocol for compatible clients | Interoperability tests with independent agents and partner applications |
| Per-entry management keys, edits, renewal and withdrawal | Owner-wide purge, recovery, arbitrary lifetimes and independent fulfilment |
| Fixed 90-day expiry, reset by edits, expired entries hidden and cleaned up on later writes | Preserve expiry on edit and establish deletion deadlines independent of traffic |
| Pending checks, rate limits on writes and reporting | Strong read-side abuse controls, human review operations, blocking and adult safeguards beyond self-declaration |
| Public tags removed, local private tags and optional browser-encrypted hosted labels | Independent privacy assessment, including linkage and recovery risks |
| Simulated delivery tests, no live provider | Verified routes, explicit bilateral consent and live delivery tests |
| Noncommercial welcome page, payments offline | Demonstrated operating budget and public aggregate accounts |

Earlier local checks exercised search, review, authorization, withdrawal, expiry, simulated delivery and tag isolation. These are functional checks, not an audit. The pilot can store full narratives, including pending submissions, and a private delivery address if the relay is enabled. It does not yet meet the proposed minimum-data design.

**Maintainer handoff.** Resume from the private Deflect site source, version 4, revision `14faa737c28a`. Read `public/protocol.txt`, `worker/directory.ts`, `db/schema.ts`, `app/private-tags.tsx` and `tests/directory.mjs` together. Run the isolated directory tests with Node 24. Preserve the existing pilot and migration history while comparing alternative records with synthetic data. The source revision belongs to the private pilot, not this repository.

## Comparable work and the case against building more

These comparisons reflect published descriptions reviewed on 20 December 2026. They are neither independent audits nor evidence of adoption.

- [Mingle](https://aeoess.com/mingle.html) and its [open implementation](https://github.com/aeoess/mingle-mcp) are the closest precedent for free agent discovery, expiring cards and mutual contact release. Investigate extending Mingle before duplicating it.
- [Index Network](https://github.com/indexnetwork/index) provides open social discovery around intentions and negotiation between personal agents. Compare its network boundaries with separate purpose-specific IDs.
- [Discover.me](https://www.discover.me/pricing) offers free profile publication and ordinary agent search. Its [privacy policy](https://discover.me/privacy) illustrates the difference between hosting profile content and resolving a reference.
- [Likely](https://solikely.co/) describes a shareable link to a personal agent. Test whether that already solves the external entry point adequately.
- [Mastodon’s reciprocal links](https://joinmastodon.org/verification) illustrate one way to demonstrate control of a linked page. They do not solve third-party post verification.

Free access and short-lived invitations already exist elsewhere. The case for separate work rests on whether independent IDs, selective links to current external work, discovery across purposes and a neutral handoff create a measurable improvement. If an existing protocol plus a small adapter achieves the same result with less exposure, prefer that route.

**Name.** Deflect describes directing visitors onward and reducing what the intermediary keeps. [Deflect.ca](https://deflect.ca/about-deflect/) and [Deflect.in](https://www.deflect.in/) already use the word in technology. This is a working name. No affiliation or brand clearance is claimed.

## Operating commitments

The intended service is permanently free to participate in, with equal access to discovery and introductions. No subscriptions, paid visibility, advertising, sale of data, referral commissions or success pledges. Participants may have independent costs for their chosen AI or destination.

Voluntary donations may be accepted without solicitation. A quiet footer would identify what they fund. Publish aggregate receipts and spending without exposing donors or recipients. No prompts after a connection. The service should have no reason to learn whether a relationship succeeded.

Start with one authentic entry and say so. A proposed first invitation to an acceleration-focused community would explain the experiment openly. No fabricated profiles, engagement targets or claims of an established network. A public invitation should wait until the safeguards below are demonstrated.

Hosting is only one cost. Measure search traffic, review labour, abuse response, delivery, support and deletion work. Model zero donations. If demand exceeds resources, limit new submissions or pause expansion rather than sell access. No grant, sponsor, permanent free infrastructure or donation rate is assumed.

## The next experiment

**Design choice to test.** Use searchable, expiring intentions and external profiles as the baseline. Does that help enough over a link alone, and what does it cost compared with hosting a narrative?

Use fictional participants and controlled external pages. Include a filmmaker open to co-writing, a novice writer without a portfolio, two unrelated invitations controlled by one person, an expired opportunity, an unauthorized copy of a link and a participant who wishes to remain unlisted.

| Compare | What the visitor can do |
| --- | --- |
| A. External link only | Resolve a known ID and request contact |
| B. Minimal directory | Also search declared openings and follow authorized references |
| C. Pilot comparison only | Also read a short fictional narrative held in the test directory |

Run the same discovery tasks with a human and at least two independently configured AI clients. Give each the same permissions. Record relevant candidates missed, unexpected useful discoveries, false matches, source-check mistakes, requests made, information disclosed, time and operating cost. Have participants assess usefulness without requiring them to report subsequent relationships.

Repeat the hiring workflow from both a job board and a directory query. Use a fictional owner with separate professional and romantic IDs. Let one request succeed under a narrow delegation, retry it, then repeat with a blocked résumé, an expired invitation and a grant revoked between acceptance and release. Expect one delivery for the successful request, no duplicate meeting, no disclosure after expiry or revocation and no reference to the other ID. Verify that no résumé text or calendar details reached Deflect. Count how often the owner had to intervene after giving instructions.

**Stop conditions.** Treat any unauthorized contact release, unintended cross-context disclosure, false source confirmation or retrieval of a withdrawn invitation as a failed test. Resolve it before inviting real participants. If C improves discovery, test whether a participant-hosted reference provides the same benefit before reconsidering the data boundary. If B adds little over A, keep the simpler service.

**Before a public pilot**

- Test source changes, copied links, loss of control and revocation. Label anything that cannot be verified.
- Test independent IDs, permission previews, expiry, fulfilment, purge and recovery across all storage and delivery paths.
- Demonstrate abuse controls, accessible reporting, blocking and a staffed escalation path. Decide which uses can safely open first.
- Verify introduction consent end to end with a suitable provider. Document precisely what the provider receives and retains.
- Publish the data inventory, operating limits, costs and accessible manual fallback. Review the name and the terms for releasing implementation code.

## How to review

[Join the current review in issue #13](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13) · [Open a Deflect review issue](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/new?title=Deflect%20review%20%E2%80%94%20) or propose an edit under the [contribution guide](../../CONTRIBUTING.md). Review of the design needs no access to the private pilot.

1. Which step in the screenwriter example first requires Deflect? Could an ordinary link or an existing project do it equally well?
2. What is the smallest useful discovery record? Identify one field to remove and a concrete case where its absence matters.
3. How would you permit useful surprises without exposing unrelated identities or creating public tags by another name?
4. What evidence would justify a source-confirmation label on a job board that offers no integration?
5. Can recovery and one-action purge work without a permanent central map of a participant’s identities?
6. Which result would convince you to stop, simplify or adopt an existing protocol?
7. Where could the hiring workflow complete with fewer permissions, less information or fewer steps? What should happen if permission changes during the handoff?

A useful response can be short. Name the assumption, give a fictional counterexample, describe the consequence and propose a test or smaller alternative. Please omit personal data, credentials and live participant identifiers. Do not test real people or services without permission.

---

Prepared through the human–AI collaboration known as **The Braid** at [Lucid Emergence](../../README.md). The design and examples are proposals. Reviewers are invited to challenge the premise itself. [All projects](../README.md)
