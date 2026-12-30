// HISTORICAL ONLY · Retired before DeFLeCT 1.0. See REVIEW.md.
// DeFLeCT recovery experiment. Fictional data only. No network or persistent storage.
// Node 24, in a scratch folder with libsodium-wrappers@0.8.2 installed.
// Run node recovery-test.mjs
import assert from 'node:assert/strict'
import { createRequire } from 'node:module'
const sodium = createRequire(import.meta.url)('libsodium-wrappers')
await sodium.ready
const { subtle } = crypto
const random = n => crypto.getRandomValues(new Uint8Array(n))
const encode = x => new TextEncoder().encode(JSON.stringify(x))
const hex = sodium.to_hex
const unhex = sodium.from_hex

// Future browser adapter: obtain a fresh authenticated challenge from the server.
// Only the local PRF output goes into the wrapping operation. Never send
// extension results to the server. This is not a WebAuthn login verifier.
export async function unlockMaterial(credentialId, challenge, salt) {
  const credential = await navigator.credentials.get({publicKey: {
    challenge, allowCredentials: [{type:'public-key', id:credentialId}],
    userVerification:'required', extensions:{prf:{eval:{first:salt}}}
  }})
  const output = credential?.getClientExtensionResults().prf?.results?.first
  if (!output || output.byteLength !== 32) throw Error('PRF unavailable')
  return new Uint8Array(output)
}

// The context must come from the confirmed request, independently of the backup.
async function params(prf, ctx, iv) {
  if (!(prf instanceof Uint8Array) || prf.length !== 32) throw Error('Missing unlock material')
  const key = await subtle.importKey('raw', prf, 'AES-GCM', false, ['encrypt','decrypt'])
  const {account, request, role, publicKey, generation} = ctx
  const additionalData = encode(['deflect-recovery-v1', account, request, role, publicKey, generation])
  return [{name:'AES-GCM', iv, additionalData}, key]
}
async function backup(privateKey, ctx, evaluate) {
  const salt = random(32), iv = random(12)
  const args = await params(await evaluate(salt), ctx, iv)
  const data = await subtle.encrypt(...args, privateKey)
  return {salt:hex(salt), iv:hex(iv), encrypted:hex(new Uint8Array(data))}
}
async function restore(record, ctx, evaluate) {
  const args = await params(await evaluate(unhex(record.salt)), ctx, unhex(record.iv))
  const key = new Uint8Array(await subtle.decrypt(...args, unhex(record.encrypted)))
  if (hex(sodium.crypto_scalarmult_base(key)) !== ctx.publicKey) throw Error('Wrong recipient')
  return key
}

// Stand-in for a passkey provider. The secret never enters the simulated registry.
async function fakeProvider() {
  const secret = await subtle.generateKey({name:'HMAC',hash:'SHA-256'}, false, ['sign'])
  return async salt => new Uint8Array(await subtle.sign('HMAC', secret, salt))
}
const provider = await fakeProvider()
const {publicKey, privateKey} = sodium.crypto_box_keypair()
const ctx = {account:'sample', request:'demo', role:'guest', publicKey:hex(publicKey), generation:1}
const record = JSON.parse(JSON.stringify(await backup(privateKey, ctx, provider)))
privateKey.fill(0)
const offer = sodium.crypto_box_seal('fictional-handle', publicKey)
const restored = await restore(record, ctx, provider)
assert.equal(sodium.to_string(sodium.crypto_box_seal_open(offer, publicKey, restored)), 'fictional-handle')
restored.fill(0)
console.log('PASS restored recipient key opens a sealed fixture')
await assert.rejects(restore(record, ctx, await fakeProvider()))
await assert.rejects(restore(record, ctx, () => undefined))
for (const field of Object.keys(ctx)) {
  await assert.rejects(restore(record, {...ctx, [field]:'other'}, provider))
}
for (const field of Object.keys(record)) {
  const bytes = unhex(record[field])
  bytes[0] ^= 1
  await assert.rejects(restore({...record, [field]:hex(bytes)}, ctx, provider))
}
console.log('PASS rejected wrong or missing provider output, five context changes and three record edits')
