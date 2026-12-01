# Operator commands, branches and showing development to the owner

Purpose: the rules scripts that touch an environment must hold in code, how branches map to deploys, how to record the verified environment mapping, and how to show a development server to the owner safely. It extends `references/environments-and-secrets.md`.

Use it when you write operator scripts (migrate, deploy a worker, provision a box, rotate a key), set up branch deploys, record an environment mapping, or share a running development app for a preview.

## Never infer the target, and record what you verified

- Record the mapping you verified with the date it was checked and the command that showed it: which project, branch or instance each environment uses and each database's major version.
- A development branch of a production database can hide: it is a child of the production project, absent from project listings. The owner's read of the production project's branches (dashboard or a time-boxed read-only production token) shows it and which git branch it is bound to.
- Never infer the target from a per-machine config file. A diagnostic server's configuration, a command-line link or similar is gitignored, per machine, and the last thing it named may have been production. Check its URL before believing any schema answer. (A diagnostic configuration once named production while the rules still allowed migration writes through it.)
- Mappings move: a former development database was once promoted to production and a new development branch created. A mapping in the doc is a receipt for the day it was checked.
- Once the product runs more than its host builds (a worker, a box, a login per component), the mapping becomes an inventory: every account, machine, runtime and its bindings, hostname and operator checkout, per environment. Read it from the providers' APIs by name, dated; compare values in memory and never write one down. (An infrastructure pass doing this found credentials shared between environments that no doc mentioned.)
- At go-live the doc records the verified production mapping with its date; that line is part of go-live's done-when.

## Branches

- The product branch is where stage work lands. The production branch (fast-forward only, after the local gate, the independent review and a human go) is what the host deploys to production. Until the production branch exists, the host deploys the product branch itself, so every push to it needs a review round first.
- At go-live the product branch becomes a branch deploy: scope its environment to the development values or it starts writing to production. Pin it before production's values go in, and deploy production again after they do. Per-branch values exist on every plan of typical hosts; only broader scopes (builds, functions, runtime) may be a paid feature.
- Or run two sites, each building only its own branch, with deploy previews and branch deploys off, so no build of the product branch can exist on the production site. Some hosts ignore skip and allowed-branch settings when a site is created through their API, so set them right after creation and read them back.
- Write the branch names once, in the product's release doc, at the first push.
- If the repository is itself a starter that products are copied from, its main branch is the reusable starter and never a product's production line; in a product made from it, main is usually the product branch.
- A database integration bound to a git branch may run migrations on push: record which branch it is bound to and whether it applies migrations, with the date it was read.

## Operator commands

Scripts that run against an environment are where a wrong target does the most damage, so they hold these rules in code.

- The checkout picks the environment. Scripts read the environment file from the directory they run in, so keep one operator checkout per environment and say in each command's output which one it is. Production's checkout sits at the production branch's tip, detached, and every command that builds or deploys a bundle there refuses a tree that is not that tip or has local changes: a promotion moves the branch, not the checkout. (A deploy from a stale production checkout once shipped the previous release's code, and its status check, run against the same old tree, still read current.)
- No production default. A configuration that names no target is refused before any request is made; it never falls back to production's names. (Two environments sharing one DNS zone meant an operator configuration naming no host could have repointed production's records.)
- Refuse any option a command does not read, per command, rather than ignoring it. (A dry-run flag that was ignored deployed development's worker for real; a shared list of allowed options once let a project-ref option through a command that never read it.)
- Never echo a value, in output or in a refusal: an echoed `--name=value` prints whatever was pasted there, a connection string's password included.
- A secret goes in on stdin or by naming the variable that holds it, never as an argument (`references/env-schema-and-host-values.md`).

## Showing development to the owner

For an owner's preview when the change is not on a deployed development URL, use a quick tunnel from a tunnelling tool to your development server: it prints a random public address that answers as long as the command runs, with no account and no DNS.

- Development servers refuse their own dev resources (hot-reload channel, chunks) to an origin they do not know, so through the tunnel the page never hydrates and the identity provider's scripts never load. Allow the tunnel's domain in the framework config's allowed-dev-origins setting (only the dev server reads it, so production is unchanged), with a comment giving the reason.
- The wildcard is an accepted risk, said out loud: it trusts every host under the tunnel provider's domain, not only yours, whenever the dev server runs, so a page someone else serves through a tunnel and opens in your browser could load your dev server's scripts. It is accepted because it takes a targeted lure and reaches development only, while naming each tunnel's host would mean editing the config at every preview.
- Sign-in works through the tunnel with a development identity instance.
- The address is public: anyone holding it reaches the development app, on development keys and the development database. So tunnel development only, never anything that holds production data; send the link to the owner and nowhere else (never a commit, a doc, an issue or a public channel); never put it into a deployed runtime's configuration (a link base set to a tunnel address bakes it into every link that runtime sends, and they all break when the tunnel closes; a development worker was once deployed that way); and when the owner is done, stop the tunnel and the dev server and say so.
- In a worktree whose dependency folder is a junction to another checkout, the default bundler may refuse to run; start the server with the alternate bundler flag.

## How you can tell it worked

- Every operator command prints which environment it targets and refuses when it names none.
- The production checkout refuses to build from a tree that is not the production branch's tip.
- After a preview, the tunnel and dev server are stopped and the address appears nowhere in the repository.
