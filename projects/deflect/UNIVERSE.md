# Twelve people, nine invitations

[DeFLeCT](README.md) · [Field guide](PLAYBOOK.md) · [Release review](REVIEW.md)

**Pilot Universe 01** · 31 December 2026 · 1.2.0-rc.2

James wants to walk around Halifax with someone who enjoys photography and thoughtful conversation. Searching Friendship and Creative turns up two possibilities. Elena mentions conversation. Maya mentions both. James can follow Maya’s invitation to a workshop form. If she pauses the invitation before he acts, his assistant stops.

This is a test of what an assistant can assemble with DeFLeCT. The registry never learned what James was looking for.

## Who published

| Owner | Listed | Days | Categories | References |
| --- | --- | ---: | --- | --- |
| Maya, photographer | Yes | 30 | Creative, Friendship | Gallery and note |
| Daniel, executive | Yes | 45 | Hiring | Careers page |
| Priya, researcher | Yes | 60 | Research, Mentoring, Education | Repository and lab page |
| Elena, newcomer | Yes | 14 | Friendship | Note only |
| Marcus, consultant | No | 90 | Job Hunt, Business | Three résumé links |
| Marcus, second ID | No | 30 | None | Availability only |
| Sofia, founder | Yes | 30 | Business, Invest | Pitch page |
| Leo, newcomer | No | 21 | Dating, Friendship | External profile |
| Amara, organizer | Yes | 10 | Volunteer, Social | Volunteer page and note |

Six listed, three unlisted. All twelve categories appear. The other participants are James (photographer), Claire (investor), Oliver (graduate student) and Nadia (AI specialist). Nadia has a professional page outside the registry.

## What happened

Each script receives a starting post or filters. It checks results against the expected destination after searching. All twelve cases passed.

| Visitor | Starting point | Observed result |
| --- | --- | --- |
| James | Photography post | Maya’s workshop form |
| Claire | Invest | Sofia’s pitch call |
| Oliver | Research or Mentoring, graduate mentorship | Priya’s lab application |
| Nadia | Hiring, AI strategy | Daniel’s careers page |
| Daniel | External CV | Marcus’s public résumé worked alongside a login wall and a missing page |
| Leo | Friendship | Elena’s note supplied a route |
| Elena | Social post | Leo’s unlisted ID resolved directly |
| Maya | Creative or Volunteer, photography | Amara’s exhibition signup |
| Amara | Creative, workshop | Maya’s gallery |
| Priya | Conference page | Nadia’s external route, no ID inferred |
| James | Friendship, thoughtful conversation and friendship in the text | Elena’s walking invitation |
| Daniel | Printed CV | Marcus’s second ID was open with no references |

Ten approved handoffs were recorded in a disposable outbox. No messages left the test. The two boundary cases above produced no handoff. A separate manual choice of categories and keywords for James’s Halifax search led to Maya. Whether an independent AI would choose this tool on its own remains open.

## What we challenged

- Every one of the 99 non-owner attempts to pause an invitation was denied. Each owner saw their own saved records.
- Two renewals using the same revision produced one success. A web edit invalidated an earlier AI revision in the companion suite.
- Losing access to notes left a gallery usable. A note-only invitation lost its actionable route.
- Changing a destination, removing its link or pausing the ID stopped prepared handoffs. A fresh lookup after withdrawal was unavailable. External pages remained.
- The companion checks cover expiry, future starts, reports, blocked destinations and rejected inputs. The registry rejects free-text searches. Client-side matching uses the available pages.
- In the isolated Chrome preview, changing 30 days to 14 updated the end date. Two selected categories appeared in Discover, activation refreshed the list and both clipboard formats matched. The linkless listing warned the publisher and gave visitors a next step.

## Evidence boundary

The private project runs the exercise on every npm test. It uses the packaged worker and PostgreSQL through PGlite with twelve distinct test principals. Seven activations used the AI interface and two used the web API. A separate browser check used a disposable preview.

These are scripted clients. Fictional posts, pages, Cairnbin responses and form destinations are fixtures. A deterministic text filter can establish that a route exists. It cannot establish autonomous AI judgement, real provider delivery or resistance to every malicious instruction. No public test profiles were created.

Before a public release, test independent signed-in accounts, fresh AI sessions without product hints, an external publication and removal with a controlled provider, abuse controls under load and mobile behaviour on a physical phone.
