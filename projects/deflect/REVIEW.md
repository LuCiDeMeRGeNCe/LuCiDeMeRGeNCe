# DeFLeCT review · 30 December 2026

[Concept](README.md) · [Pilot design](DESIGN.md) · [Run the experiment](recovery-test.mjs)

**Can someone start a request on one device and receive a handle on another without giving DeFLeCT the power to read it?**

## In the private pilot · v0.37

- Reserve an ID, set a start and duration or end date, then activate. Default is 30 days and unlisted. App visibility is independent.
- Open an invitation to see each expression of interest. Read external notes newest first, respond, decline or offer a selected handle. The registry stores URLs. The browser can read Cairnbin directly.
- The AI plugin supports lookup and discovery. A separate test client exercised the requester role. The plugin has no private exchange tools.
- The 12 browser scenarios passed in the local preview. The registry and exchange tests passed again, including isolation, withdrawal, receipt and expiry. These are functional tests with fictional data.

**Known limitation.** A second signed-in browser can see the request but lacks the original keys. The pilot checks a signature even on a note reply. A separate private key opens the handle. Recovering only that second key still leaves acceptance and acknowledgement blocked.

## Recovery experiment · separate from the pilot

The recipient publishes a public key with the request. Their client encrypts the matching private key locally. The proposed registry stores one encrypted backup per recipient and request, with a random salt and nonce. No general file storage. The unlock secret stays outside the registry.

A compatible passkey could reproduce the local secret using [WebAuthn PRF](https://www.w3.org/TR/webauthn-3/#prf-extension). Check for an actual result each time. Never send PRF results to the service, including in logs or serialized login responses. A database copy alone should be insufficient. Compromised clients, malicious software updates and key substitution remain risks.

**Local result.** Real AES-GCM and libsodium, simulated credential provider. After clearing the original private key buffer, the restored key opened a fictional sealed handle. Ten negative checks passed across wrong or missing unlock material, changed request context and altered backup fields. The test does not exercise a physical authenticator, live storage, signed acceptance or sync.

To reproduce in an empty folder with Node 24, save [recovery-test.mjs](recovery-test.mjs) and run

```sh
npm install libsodium-wrappers@0.8.2
node recovery-test.mjs
```

## Before enabling recovery

1. Test the same credential on two real devices and in an embedded browser. Confirm that cancellation, an unsupported provider and a different passkey leave the original request intact.
2. Separate ordinary account-authorized replies from handle approval. Require fresh proof for a new signing device. Verify the recipient and sender keys independently. Test acceptance and acknowledgement end to end without uploading a signing secret.
3. Check owner-only backup access, stale versions, simultaneous acceptance and revocation, and deletion on request closure or expiry. If recovery fails, allow cancellation before acceptance and a fresh offer with explicit sender approval. Never silently redirect an existing offer.
4. Let an AI coordinate within granted permissions. Receiving a handle requires explicit designation and a separate protected client key store. Otherwise finish in the browser.

**Review question.** Is recovering a pending offer worth the extra storage and device enrollment, or would a simple request to reissue be sufficient?
