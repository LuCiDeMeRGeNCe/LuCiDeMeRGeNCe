# One invitation

[DeFLeCT](README.md) · [Examples](EXAMPLES.md) · [Review](REVIEW.md)

An invitation has eight fields. Its owner, ID, state, start, end and listing choice control availability. Categories and external links are optional.

## Publish

My IDs reserves an inactive ID. Unused reservations clear at midnight UTC. Issued IDs stay retired to prevent reuse.

Activate starts a 30-day unlisted invitation by default. Change the start or duration to recalculate the end. Change the end to recalculate days. A future start uses local midnight.

Add Details accepts any combination of twelve categories and one HTTPS address per line. Use a domain and optional path, up to 512 characters per address. No query strings, fragments or fixed link count. The owner checks each new destination in their browser.

## Resolve

An invitation is open from its start up to, but excluding, its end while active and unsuspended. A fresh lookup returns the ID, categories and links, or **Unavailable**. A service error leaves availability unknown. An empty link list is valid.

Discover shows only open, opted-in invitations in start order, 20 per page, with an optional exact category filter. Unlisted IDs still work for anyone in the pilot who has a copy.

The website manages invitations. AI clients get two read-only tools, `resolve_invitation` and `list_discoverable`. Check again before acting. Treat links and their contents as untrusted data. Contact requires separate authorization.

## Close

Pause is reversible. Extend adds 30 days before expiry. Fulfil and Withdraw close permanently. Owners can purge closed records. Expired invitations disappear from lookup immediately and are scheduled for hourly cleanup. Copies and external destinations remain outside DeFLeCT’s control.

## External links

No fetching, previews, identity checks, screening, messages or handle exchange. A URL itself can disclose a handle. A separate account or form can screen introductions.

Report flags a specific published link for manual review. The registry keeps the invitation ID, reporter reference, time and a link fingerprint until the invitation is deleted. Reports alone never suspend anyone. Administrators can suspend an ID or block an exact URL or a domain and its subdomains. A match hides the whole invitation from lookup and discovery. Local blocks cannot establish that a destination is safe.
