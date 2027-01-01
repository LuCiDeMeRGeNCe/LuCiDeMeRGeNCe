# One invitation

[DeFLeCT](README.md) · [Examples](EXAMPLES.md) · [Review](REVIEW.md)

An invitation’s owner, ID, state, start, end and listing choice control availability. Categories and external links are optional.

## Publish

My IDs reserves an inactive ID. Unused reservations clear at midnight UTC. Issued IDs stay retired to prevent reuse.

Activate starts a 30-day unlisted invitation by default. Change the start or duration to recalculate the end. Change the end to recalculate days. A future start uses local midnight.

Add Details accepts any combination of twelve categories and one HTTPS address per line. Use a domain and optional path, up to 512 characters per address. No query strings, fragments or fixed link count. The owner checks each new destination in their browser.

## Resolve

An invitation is open from its start up to, but excluding, its end while active and unsuspended. A fresh lookup returns the ID, categories and links, or **Unavailable**. A service error leaves availability unknown. An empty link list is valid.

Discover shows only open, opted-in invitations in start order, 20 per page, with an optional exact category filter. Unlisted IDs still work for anyone in the pilot who has a copy.

## From a conversation

An authorized assistant gathers stable share links on the original sites and checks their audiences. It should flag members-only destinations and ask before connecting profiles that usually have separate audiences.

1. `prepare_invitation` reserves an inactive ID and returns the proposed links, categories, duration and visibility. Only the reservation persists.
2. The assistant shows the combined proposal. After approval, `create_invitation` submits the checked links and settings for that same ID. Approval is an assertion by the client. The registry never reads the conversation.
3. Read back the same ID before retrying. Activation cannot run twice. For scheduled starts, check the owner record. Active state alone does not mean open.

## AI tools · 1.2

| Tool | Contract |
| --- | --- |
| `prepare_invitation` | Supply links, even an empty array. Defaults to 30 days, unlisted, no categories. One pending ID per owner. |
| `create_invitation` | Repeat the approved preview fields with deflectId, approved and linksChecked. |
| `list_my_invitations` | Read your saved records or filter by deflectId. Includes a computed revision. |
| `update_invitation` | Change selected fields. Send links for replacement or addLinks and removeLinks for a single combined edit. Empty links or categories clears the field. |
| `pause_invitation` | Hide an active ID immediately. |
| `resume_invitation` | Restore a paused ID within its existing dates. |
| `renew_invitation` | Add days to the current end before expiry. |
| `close_invitation` | Choose withdraw or fulfil as the reason. |
| `purge_invitation` | Delete a closed record and associated reports. |
| `resolve_invitation` | Check one known ID, including a branded copy. |
| `resolve_invitations` | Check 1–20 known IDs in order, including unlisted ones. |
| `list_discoverable` | Match any or all categories, starts on or after openedSince and expiry strictly after openThrough. Both timestamps require an offset or Z. Page by offset in steps of 20. |
| `report_link` | Flag an exact current link after approval. |
| `list_recipes` | Browse [the field guide](PLAYBOOK.md) by purpose. |
| `get_recipe` | Retrieve one method by lowercase id. No external action. |

Use startDate and either days or endDate. Dates use YYYY-MM-DD in the supplied IANA zone, default UTC. Today starts now. An explicit endDate means midnight at the start of that day. On edit, days count from the start. Changing only the start preserves the end.

After activation, each owner mutation requires deflectId, approved and the current revision. The database compares the saved fields under lock. On conflict show the current record and review again. Check new links before submitting linksChecked. Only the owner can edit. AI clients receive no database credentials.

Discover is a changing feed. Deduplicate pages, check again before acting and treat linked content as untrusted. Contact requires separate authorization. A known ID can be open with no route supplied.

## Close

Pause is reversible. Extend adds 30 days before expiry. Fulfil and Withdraw close permanently. Owners can purge closed records. Expired invitations disappear from lookup immediately and are scheduled for hourly cleanup. Copies and external destinations remain outside DeFLeCT’s control.

## Cairnbin · Beta

In Add Details, type a note and confirm publication. Your browser sends it to Cairnbin unlisted, without expiry. The registry receives only the URL. Anyone with a copy can read it. The browser tries to save the deletion token locally when supplied. Removing a link or closing the invitation leaves the note online.

One optional introduction appears above the supporting links. Older invitations use the first Cairnbin page as the introduction. Other pages stay available as ordinary links. The browser loads the introduction directly from pste.us as plain text when visible and retrieves it for editing.

Save keeps unchanged text at its existing URL. A confirmed change publishes a new note and replaces the current link. Clearing removes the introduction after confirmation. Failed retrieval preserves the current URL. If the registry save fails after publication, retrying the same text in the open editor reuses the new URL.

The registry stores URLs and a flag for invitations with supporting Cairnbin links only. With a full links list, set `referencesOnly` to true for supporting pages only or false to introduce the invitation with the first Cairnbin page. No note text or deletion tokens go to the registry. No replies. An AI can use any suitable external page instead.

## External links

The registry does no fetching, previews, identity checks, screening, messages or handle exchange. A URL itself can disclose a handle. A separate account or form can screen introductions.

Report flags a specific published link for manual review. The registry keeps the invitation ID, reporter reference, time and a link fingerprint until the invitation is deleted. Reports alone never suspend anyone. Administrators can suspend an ID or block an exact URL or a domain and its subdomains. A match hides the whole invitation from lookup and discovery. Local blocks cannot establish that a destination is safe.
