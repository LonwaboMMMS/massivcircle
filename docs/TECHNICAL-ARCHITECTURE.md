# Massiv Circle — Technical Architecture

## Deployment shape
- Cloudflare Pages serves the static application and Pages Functions.
- D1 is the relational source of truth.
- R2 is the planned private/public media object store; direct uploads use short-lived signed upload authorisations in a later media milestone.
- Durable Objects are reserved for realtime coordination (presence, typing, live room state), not used as a substitute for relational persistence.
- Browser clients call same-origin `/api/*` endpoints. No database credentials are shipped to the browser.

## Current implementation
- Vanilla HTML/CSS/JavaScript PWA shell.
- Pages Functions catch-all API router.
- D1 schema for users, personal profiles, sessions, posts, follows, reactions, comments, reposts, bookmarks, notifications, blocks, reports and admin audit foundations.
- PBKDF2-SHA-256 password hashing (210,000 iterations) and opaque random session cookies. Only SHA-256 hashes of session tokens are stored.
- API queries use prepared statements; session cookies are HttpOnly, Secure and SameSite=Lax.
- Initial API: registration, login/logout/current session, public feed, create post, like, repost, bookmark, comment, own profile read/update, follow, notifications and health check.

## Domain boundaries
1. Identity: users, credentials, sessions, devices and verification.
2. Profiles: public identities, profile switching and privacy.
3. Social graph: follows, requests, blocks and mutes.
4. Publishing: posts, media references, audience and drafts.
5. Engagement: reactions, comments, reposts and bookmarks.
6. Discovery: search index, trending and ranking (future).
7. Messaging: conversations and encrypted message envelopes (future).
8. Communities: communities, memberships, roles and events (future).
9. Stories/video: expiring story metadata, video assets and processing jobs (future).
10. Trust & safety: reports, moderation cases, appeals and audit trail.
11. Notifications: in-app events and delivery preferences.
12. Commercial: billing, subscriptions, payouts and advertising (future).

## Security decisions and open work
- Email verification is not yet implemented; public registration must remain closed/private until verification, abuse controls, moderation workflows and legal review are complete.
- Add rate limiting at the edge (Cloudflare WAF/Rate Limiting or a Durable Object) before public launch.
- Add CSRF protection with a per-session token for state-changing endpoints before enabling cross-origin embedding or relaxing cookie policy.
- Add email verification, password reset, MFA/passkeys, device/session management and suspicious-login alerts.
- End-to-end messaging encryption must use a reviewed protocol and audited client libraries; do not invent cryptography. Plan identity keys, per-device keys, recovery, key changes and safety-number verification before implementing message storage.
- Private media must never be exposed through predictable public object URLs. Use short-lived authorised delivery.
- Add upload MIME sniffing, size limits, malware scanning and image/video processing before media uploads are enabled.
- Add moderation/report review and admin RBAC before public launch.
- Add account export/deletion and POPIA retention workflows before public launch.

## Feed strategy
- First release uses chronological public posts, with a Following filter.
- Ranking and recommendation explanations are a later service boundary. Avoid expensive per-row correlated queries at scale; denormalise counters and introduce feed fan-out only after measured demand.
- Use cursor pagination by (created_at, id), not offset pagination, for production-scale feeds.

## Environments
- Separate Cloudflare Pages projects and D1 databases for development, preview and production.
- Never reuse production credentials in preview.
- Apply versioned SQL migrations and test them against a disposable D1 database before production.
- Store secrets with Cloudflare environment variables/secrets, never in Git.

## Reliability
- Configure D1 backups and test restoration.
- Add structured logs, error monitoring, uptime checks and alerting.
- Set and monitor performance budgets on mobile networks.
- Add automated API/schema tests and browser tests before public launch.
