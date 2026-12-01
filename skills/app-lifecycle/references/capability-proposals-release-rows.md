# Capability proposals, rows 3: realtime to evaluators

Purpose: The third group of capability rows (realtime, hosted CI, production branch, deployed embedded agent, proxy firewall, validated evaluators), with what each is, when to propose it, the owner's part and where the how lives.

Use it when a trigger from the table in `references/capability-proposals.md` fired for one of these rows and you are writing the proposal.

## Realtime
Browser subscriptions, which reopen the boundary between the identity provider and the database with read-only policies scoped to the public resource.
- **When:** when polling's delay is the complaint, not before.
- **Owner:** confirm the delay is the problem; enable the agreed provider configuration.
- **How:** `references/choosing-defaults-sharing-and-operations.md` (polling); `references/data-and-database-production.md`; `/pm:access-control`.

## Hosted CI gate
A hosted gate connected to deployment only after it can run successfully.
- **When:** at go-live, or when a second person starts pushing to the product branch; wired after its secrets exist, never bundled with a product release.
- **Owner:** add the repository secrets; configure the required checks.
- **How:** `/pm:quality-launch` (guards and hosted CI).

## Production branch and release procedure
A named production branch, the migration-ledger check, the local gate, the independent review, the owner's go and the checks after deploy.
- **When:** the first release to a real audience.
- **Owner:** say go; connect the production branch on the host; provide the production provider configuration.
- **How:** `references/stage-front-door.md` (stage 9); `/pm:quality-launch`; `references/environments-and-secrets.md`; `references/data-and-database-production.md`.

## Embedded agent deployed
An agent reachable by someone other than the developer. Through a plain model API call it runs wherever the app runs, a serverless function included, when the slowest live run fits the function's time limit (measure it, do not assume). Through an agent SDK that spawns a subprocess it needs a long-lived host. On a managed-agent service the loop runs at the vendor, but the app still runs the tools and holds the stream, so the function's time limit still applies.
- **When:** the first agent that must leave localhost.
- **Owner:** create a model-provider key with a spend limit and supply it to the deployment; for a subprocess runtime or a run too long for a function, also create the long-lived host's project and approve what moves there.
- **How:** `/pm:ai-in-product`, starting with the agent's card, then the runtime that fits.

## Proxy firewall and origin seal
A proxy-side web application firewall and a secret-header origin check: a transform rule adds a secret header, the app rejects production requests without it (health route exempt), and only then trusts the proxy's client-IP header.
- **When:** blocked until a host that accepts a proxy in front of it is chosen; some hosts require DNS-only records.
- **Owner:** choose that host; configure the proxy, firewall and transform rule; supply account access. The agent generates the seal secret.
- **How:** `/pm:access-control` (origin bypass).

## Validated evaluators
An automated judge of the product's outputs, checked against people's verdicts. Its day-one part costs almost nothing: store each human verdict on a real output from the first one, because it cannot be recovered later, and the judge's verdict beside it once a judge exists.
- **When:** enough human labels on real outputs to measure agreement, and a decision rests on the judge; track agreement over time from the judge's second version. Before real use there are few labels, and validating on sample data measures the sample; an owner who asked "did we really need validated evaluators at this point?" after every judge was validated first had a point.
- **Owner:** label real outputs, or name who does.
- **How:** read real failures first, write a judge for a failure that keeps occurring, and validate it when something rests on it (`/pm:ai-in-product`, `/pm:analytics`).

## How you can tell it worked

- Each proposal names its trigger, owner part and test plan before code.
- Realtime waits until polling's delay is the stated complaint; evaluators wait until enough human labels exist.
- Human verdicts on real outputs are stored from the first one, whether or not a judge exists.
