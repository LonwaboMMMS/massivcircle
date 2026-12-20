# Cloudflare Setup

1. In Cloudflare, create a D1 database named `massiv-circle-db`.
2. Open the database console and execute the contents of `schema.sql` once.
3. In the Cloudflare Pages project connected to this repository, add a D1 binding:
   - Variable name: `DB`
   - Select the `massiv-circle-db` database.
4. Set the project root/build output directory to the repository root (`.`). No build command is required.
5. Ensure Pages Functions are enabled (the `functions/` directory is at the repository root).
6. Deploy. Check `/api/health` and then test registration with a non-sensitive test account.
7. Configure a separate D1 database and binding for preview deployments.
8. Do not use the placeholder database ID in `wrangler.toml`; either replace it locally with the actual ID or rely on the Pages dashboard binding.

## Important
- Email verification is not wired yet. Keep access private while testing.
- Do not put secrets, API keys or real user data in Git.
- R2, email delivery, OAuth and push credentials are not required for this initial foundation.
- A production domain can be connected after the first successful deployment.
