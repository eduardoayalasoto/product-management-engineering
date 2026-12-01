# Stages 3 and 4 in detail: sample-data screens and setup

Purpose: Stage 3 turns the approved design into a running app on sample data; stage 4 sets up development identity, database and keys.

Use it when you build the sample-data screens or set up development. Earlier stages are in `references/stages-brief-to-design.md`.

## 3. Screens on sample data

**Produces.** The approved design as a running app: first screens with realistic content and empty states, built from the kit, with sample data behind the seams the real system will use. The member's main screen sits at its own route (the member home), never at `/`. No database, no sign-in.

**Done when.** The newcomer walkthrough, rendered-screen pass, screenshot critique at 1440, 768 and 390 pixels (three rounds at most) and the scored audit passed with the highest-severity findings fixed (`/pm:ui-design`); the owner approved the look and clicked every state at phone and desktop width; kit tests pass; nothing asks anyone to sign in.

- Screens call the data and action functions the first real slice will make real, never the fixtures directly, so the swap changes what is behind the seam. Invent no storage meanwhile; the plan that introduces the database names the workspace table, authorization functions and first migration.
- The front door's screens come now: the landing at `/` (identical for every visitor), pricing on display where the product bills (sample prices, marked), and a placeholder behind each legal link that says the text comes before launch and holds no policy sentence. Stage 8 makes them true (`/pm:legal-privacy`).
- Sample data fills every screen and tab; empty states are shown on purpose beside it.
- Kit tests: contrast floors parsed from tokens for every set, no color literal in the stylesheet, then pins for what the kit holds (dialog declarations, button variants, complete wrapping). Pin the harness color scheme with a comment saying why.
- Scaffold with the framework's experimental caching and prefetching features off when your rules (nonce policy, dynamic reads, server-read theme) assume them off; check the config and pin it with a source guard.
- Compose every screen from the kit; extend a primitive instead of inventing one. A phone is a phone-sized viewport, not a resized window.
- Complete the phase checks before previewing, send the URL and actions for the look review, record the pending preview, and invite adjustments while sample screens are cheapest to change (a flat list of what should happen). Feedback becomes stages of the phase in flight.

## 4. Setup

**Produces.** The identity provider's application on a development instance (organizations on in the organization shape, test mode on with the owner's own verification code and a first test account); a development database of its own (production's comes at go-live; a development branch of production is the owner's choice); the command-line tool reaching development by its connection string; keys in the environment file.

**Done when.** The environment file has no placeholder; the tool and any diagnostic connection name the development target; the development database is empty; the app boots on development keys; test mode, the verification code and the test account are ready for stage 5's signed-in suite.

**Owner's part (dashboard clicks).**
- Create the identity application on its development instance. Skip any "add authentication" prompt that scaffolds an app of its own in a subfolder.
- Turn test mode on and change the default verification code to your own: it is the password to every test account. Create one test user with a test subaddress the provider never mails; keep the code out of chat and the repository.
- Organization shape: turn organizations on and require membership. Cost: every new member meets the choose-organization screen and their session is pending (treated as signed out) until they finish; a headless browser cannot, so the harness creates each test account's organization. Individual shape: leave organizations off.
- Create the development database and save its connection string outside chat in an uncommitted operator file; a read-only scoped token may serve logs and advisors.
- Keys go into the environment file and nowhere else; a key that touched chat is rotated.

**Doing it well.** Use the unlinked command-line tool for setup and migrations, naming the target every time. Verify instead of assuming: the string names development and answers, nothing is linked, the development database has no tables, no placeholders remain. See `references/environments-and-secrets.md`, `references/data-and-database-production.md`, `references/identity-production.md`.

## How you can tell it worked

- Nothing asks anyone to sign in before stage 4, and screens call data functions rather than fixtures.
- The environment file has no placeholder and every command names the development target.
- The development database is empty and the app boots on development keys.
