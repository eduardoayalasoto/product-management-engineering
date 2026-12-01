# Database gotchas in depth: reads, functions and types

Purpose: Query, function and type traps that failed silently or looked like a different problem the first time. It expands the short list in `references/data-and-database-production.md`; connection and hosted-project traps continue in `references/database-connections-and-flaky-tests.md`.

Use it when you write a query, an RPC or a migration, or a database error makes no sense. The mechanics are those of a hosted relational database behind a REST gateway; the reasons carry to others.

## Reads and embeds

- **The server's reads are never cached.** Server-rendering frameworks patch fetch and the database client uses it, so a read can be served from the framework cache. Set no-store on the one client and force dynamic rendering on any page reading live data. (Symptom: a row written and missing from the very next render.)
- **The gateway will not guess an ambiguous embed.** With two paths between the same tables (a foreign key and a join table), name the relationship you meant or get a server error on a public page.

## Functions and return types

- **A return type cannot be widened by create-or-replace.** Drop the exact signature first in the same migration, and mind the window: the deployed build may still call the old signature.
- **Status codes come from the SQL state, and three mislead.**
  - No-data-found reaches the client as a 500, not a 404. An explicit raise with that code does it, and so does any select-into-strict that finds no row, including one never meant as a not-found. A not-found the product raises needs a custom code that maps to 404.
  - A call matching no function the calling role can see in the gateway's schema cache is answered with a not-found of its own. The function may be missing, not reloaded yet, not visible to that role, or called with different argument names, types or count, so it is not by itself a pending migration, and it passes for the product's own not-found unless code and message are checked too.
  - Raise your own conflicts with a custom conflict code (the gateway maps custom codes to the HTTP status in the code and puts the code in the body), never a serialization-failure code: the gateway retried that itself in older versions and answers 500 from a later one, so the client library got no code at all and the "changed in another tab" mapping never fired.
  - Tests assert a refusal by status, code and message together, with real argument names.
- **Refused restrict-deletes changed SQL state in database major version 18.** Up to major version 17 a refused delete on a restrict key raises foreign-key violation; from 18 it raises restrict violation. No-action (the default) and an insert naming a missing parent stay foreign-key violation. Code that turns a refused delete into a message checks both, and so does a test that asserts one. Development and production can run different majors and nothing announces the move, so record each project's major. A local stand-in on another major, an embedded build included, is no evidence about the hosted project; check schema behaviour on the development project.
- **Two runtime-only mistakes in procedures and drivers.** A procedural loop variable named like a table alias used in a query inside the loop fails with "ambiguous column" only when the loop runs; give loop variables names no query uses. A node driver sends a JavaScript array as a database array, so an array bound to a JSON parameter fails or arrives as the wrong type; pass stringified JSON and cast the parameter. Both pass the migration and the catalog suite; only a test that runs the function end to end catches them.
- **Parenthesize JSON extraction beside other operators.** The arrow operators share precedence with containment and bind differently beside subtraction, concatenation and existence: `doc -> 'details' - ARRAY['note']` groups as `doc -> ('details' - ARRAY['note'])`, and `a -> 'items' @> b -> 'items'` groups left to right as `((a -> 'items') @> b) -> 'items'`. Write each extraction chain in parentheses. Let unexpected errors escape a validator and test true and false directly; a catch-all that returns false reports a broken expression as invalid input (it once made a first bug reject every input).

## Types and runtimes

- **Generated types call every argument without a default non-null.** A call that really passes null fails to typecheck. Say so at the call site deliberately rather than loosening the generated file. Until a new function's migration is applied and types regenerated, a small hand-written overlay stands in, replaced by the regenerated file in the same change.
- **The database client needs a global WebSocket in Node.** It builds its realtime client even when nothing subscribes, and fails at construction without one. A recent Node major has one; an older one only behind an experimental flag. Run the host's Node major locally and pin the engine. Where that cannot be guaranteed, the integration config appends the flag when the global is undefined and every Node script that creates a client (a seed script) runs with it.
- **The command-line tool can fail on the package manager's install-script policy.** Older tool releases install their binary in a postinstall script, which newer package managers block by default or can be set to block, so the runner fails. Pin a release that has no such script, or approve the older one once.

## How you can tell it worked

- Every refusal test asserts status, SQL state and message with real argument names.
- Each project's major version is recorded.
- A JSON operator expression is parenthesized and a validator lets unexpected errors escape.
