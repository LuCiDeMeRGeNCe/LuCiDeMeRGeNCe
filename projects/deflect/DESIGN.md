# How DeFLeCT works

[Concept](README.md) · [Examples](EXAMPLES.md) · Private pilot v0.37 · [Progress and recovery tests](REVIEW.md)

## Invitations

Opening My IDs reserves one inactive code. Refreshing reuses it. At midnight UTC the pilot strips abandoned reservations and retains the bare codes to prevent reuse.

Activate uses the selected start. Start, days and end are editable together. A future invitation waits until its start. The default is 30 days, unlisted, with every optional field empty. Existing invitations appear active first, newest start first within each group. An explicit renewal adds 30 days.

| Invitation data | Visibility |
| --- | --- |
| Owner reference, start and internal state | Owner controls and access checks |
| ID, expiry and listing choice | Available on active lookup |
| Categories, external links and selected app names | Optional on active lookup |

Direct lookup works while active. Discover includes only listed active invitations, in chronological order, with optional exact category filtering. Multiple categories are allowed. App names remain hidden unless the owner opts to reveal all preferred apps. Listing is a separate choice.

Dating · Friendship · Job Hunt · Hiring · Business · Invest · Research · Education · Mentoring · Volunteer · Creative · Social

Pause hides the invitation and cancels outstanding deliveries. Resume before expiry. Withdrawal and fulfilment close it permanently and clear requests. Expiry blocks access immediately. Hourly cleanup removes expired invitations and their requests.

## External content

Use one HTTPS URL per line. There is no fixed link count. The pilot accepts distinct addresses of up to 512 characters without credentials, queries or fragments. Check each destination yourself. The registry validates format and never crawls links. Clients decide whether to open links or follow a link tree. Treat retrieved text as untrusted.

The nine-character label is retired. Paste your own link or explicitly publish a note through [Cairnbin](https://pste.us/server/help). The browser sends text directly to the provider, requests an unlisted URL with no expiry and adds that URL to the form. Send note publishes first and appends the URL. Inline previews load directly from Cairnbin in the browser by default. Disable them in the footer to avoid automatic reads. Cairnbin may see those visits. Cancelling a request or withdrawing an invitation leaves external content intact. Keep any deletion token. Anyone with a link may read the note. Never publish private handles in introductions.

## Interest and responses

A visitor needs pilot access, but no active invitation. One request per visitor per invitation holds the latest links from each side, requested apps, public keys, state and read markers. A new note appends its URL. Editing the link list replaces that side’s selection. Current links appear together, newest first by server revision. Older links without reliable ordering appear separately. A response remains available even if the other person misses the alert.

Only the participants can read a request through the app. Registry operators can see request metadata and URLs. Both participants can refresh manually. The visible portal checks badges once a minute. Request details are excluded from discovery and the read-only AI tools.

## Contact

1. Choose one or more handles. Each starts unchecked. Type them for this offer or use masked entries saved on this browser.
2. Confirm the offer. The recipient sees app names. The sender can revoke until acceptance.
3. Accept to retrieve and decrypt in the original browser. Decline to discard. The recipient can retry retrieval until acknowledgement or expiry.
4. Acknowledge receipt to remove the package from the active database. Offers expire in 48 hours or at invitation expiry, whichever comes first. A minute-by-minute job clears expired packages. Copies, external notes and backups may outlast removal.

The invitation owner can offer first. Once both participants have registered keys, either can make the next offer. Sharing works one way at a time. Reciprocity requires a separate decision.

## Protection and limits

The browser uses [libsodium sealed boxes](https://doc.libsodium.org/public-key_cryptography/sealed_boxes) with separate [Ed25519 signatures](https://doc.libsodium.org/public-key_cryptography/public-key_signatures). The original browser signs replies as well as exchange actions. A different browser may read the thread but cannot sign those actions. The server checks the pilot identity, role, request version and signature on exchange actions. Local keys and optional saved handles are encrypted in IndexedDB using a non-exportable browser key.

A signature proves key possession. Compare fingerprints independently to check first contact. No protection is promised against compromised devices, malicious application updates, a dishonest recipient or a person who copies a link. Clearing browser data may destroy access. Either participant can remove the request under Check keys and start over. There is no central key recovery.

## Pilot boundary

The private website and @DeFLeCT share a registry. The AI tools are `resolve_invitation` and `list_discoverable`. Both are read-only. Private exchange requires the portal. External push, unattended AI exchange and device transfer remain future work.

Use fictional data only. Before broader access, verify live two-device behavior, abuse reporting, rate limits, accessibility, key authentication and retention with independent reviewers. Free participation, no paid placement, no ads, no data sales.

[Open review](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/13)
