# Stage 7 in detail: publish

Purpose: The first deploy: the repository on a code host, the first deploy with its environment, and a health route, still on development identity and database.

Use it when you are making the first deploy of a product. Earlier stages are in `references/stages-slice-and-proof.md`.

## 7. Publish

**Produces.** The repository on the code host, the first deploy with its environment, and a health route. Still development identity and database, no custom domain. The URL is shared with nobody: sign-up is open and the legal pages are placeholders until the front door.

**Done when.** The full gate (both browser suites) and the phase review series passed before the deploying push; the deploy is green; the deployed health route reports the database; the owner can sign in and use the app from a phone that never saw their laptop.

**Doing it well**
- Start the product's history at one commit holding its starting point (from a template repository, not a clone). That commit belongs to the product, so every whole-product review includes it. A folder whose history began elsewhere (clone or fork) gets the same treatment; its tags and branches are not the product's releases. The first push goes only to the repository the owner made for the product.
- Name the product branch at the first push and, in the release procedure, the production branch's name for later.
- Keep the host's build configuration in the repository and add nothing the dashboard could drift from. Without a build command the host may publish the repository root as static files and every page 404s.
- The health route answers only when configuration parsed and the database replied, so one request says which half is wrong. Open it first.
- The host's environment holds the set the app refuses to boot without, secrets marked secret. A public key compiled into the browser bundle is needed at build time. The application URL variable is the easy one to skip: nothing local needed it, the build goes green, every request fails, and share cards, robots file and sitemap emit URLs that resolve only on the build machine. Test variables never go on the host.
- Review the completed phase before the first deploying push, because the host builds what you push; push the commit the review cleared (`/pm:quality-launch`).
- No uptime monitor yet; a development deploy nobody uses has nothing to watch. It is proposed once go-live holds.
- A worker deployed against the development database is scoped away from the test accounts' workspaces, or the suites move to their own database, before it starts.
- When the build fails, read the log from the top. A missing config, a build command you did not write, or a type error in a file you fixed days ago all mean the host builds a commit without your work: the branch is not pushed. Committing is not publishing; every push to this branch is a deploy and gets a review round first.

**Owner's part.** The product's repository on the code host (private unless public is wanted; new and empty with nothing added at creation when it is not template-made); the host's site and environment, or a token the agent sets them with (time-boxed, and mindful that some host tokens reach the whole account; `references/environments-and-secrets.md`); nothing for monitoring yet.

## How you can tell it worked

- The deployed health route reports the database, and no variable is unset on the host.
- Nothing was pushed to the deploy branch without a review round first.
- The URL is shared with nobody and sign-up is understood to be open and placeholder-legal.
