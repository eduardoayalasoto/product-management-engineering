# Who may call the server, and the anonymous surface

Purpose: who may connect, and what an anonymous surface costs.
Use it when: you decide whether anything answers without sign-in, or who may connect.

## Who may call it

**The default is one server on which every call is authenticated, the opening handshake included:** either a sign-in token from the provider's OAuth flow or a workspace API token (prefix, identifier, secret; stored as a keyed hash: `/pm:access-control`), told apart by the token's prefix and checked before the body is read. Directories list and score such a server without trouble.

**An anonymous surface is a product decision recorded with its costs.** Example: a plugin that lets a chat user make a live room with no account. It costs:

- **A new kind of caller.** The model has a member session and an anonymous cookie, never mixed; a platform's statement about its own user is neither. Give it its own entry in the entry file and permissions document, saying what it is and is not.
- **An identity the platform must vouch for.** A platform-supplied anonymous user id is the platform's statement only when the request comes from its published address ranges; refresh the list on a schedule, keep the previous list through a failed refresh, and refuse when none exists.
- **Gate the tool call, not the endpoint: discovery answers anyone.** A directory's scanner calls from outside those ranges; an endpoint that refuses it cannot be scanned or submitted. The handshake, ping and tool listing answer anyone; the tool call is gated.
- **Declare it as having no sign-in before the first upload, and never complete a sign-in for it.** A portal may read a package's declared authentication, and an existing connection can lock it.
- **The address checked must be the caller's.** Putting a proxy in front of the host made the host see the proxy as every caller: the platform's own check was refused and every per-address limit fell on a few shared addresses.
- **A second front door** with its own kind of workspace, daily limits, lifetime (rooms that close after 48 hours, say) and abuse surface.
- **A test mode that must never reach production.** Off the platform no identity arrives, so local checks need a flag that admits any caller, in which anyone can claim any user's data. Put it behind its own flag beside the one enabling the surface, guard the configuration schema against it in production, and test it both ways.
- **A disclosure burden the listing enforces.** A first version was rejected for returning identifiers the request did not need, and fields the privacy page did not name, nested and debug data included.
- **No sign-in is required for writes, but confirmation is for what cannot be undone;** a tool marked destructive gets the platform's confirmation.

**Who may connect.** An admitted OAuth caller gets the full grant a new API token carries, in exactly one workspace. Admit by the permission that mints such a token, checked through the three functions on every request against live membership, with no membership cache: a demotion takes effect on the next call, because offline token verification cannot see a revoked grant until expiry.

## How you can tell it worked

- The decision log records the choice and its costs.
- Discovery answers anyone; the gated step is the tool call.
- A demoted member is refused on the next call.
