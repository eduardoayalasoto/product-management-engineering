# Requirements from existing code

Purpose: reverse-engineer a requirements document from a running or inherited codebase, in business language, detailed enough that someone could rebuild every screen and endpoint.
Use it when: a product exists but its specification does not (handover, audit, migration, documenting a prototype). To compare what a spec promises with what the code does, use `/pm:quality-launch` (intended versus implemented).

## Two audiences

Business readers need what the system does, not how. Builders need enough detail (fields, rules, interfaces) to reproduce it. Write in plain language and include a technical detail only when it changes visible behavior: interface paths, validation rules, permission conditions.

## Phase 1: global scan

1. **Structure.** Find the screens or routes, the shared components, the route configuration, the service layer that calls interfaces, state or data stores, translation files (display names often live there), and for server code the controllers, handlers, schemas and data models. Identify the framework first; routing and state differ.
2. **Inventory.** One table of screens: path, title, menu level, source file. For server-only work, a table of endpoints: path, method, handler, owning module, whether authentication is needed. File-based routing infers the path from folders. A first pass can come from `scripts/code_inventory.py` (`references/scripts.md`); confirm every row in the code.
3. **Global context.** Capture global state (user, permissions, flags), shared layout and guards, constants and enumerations, interface base settings (headers, error handling), data models with relationships, and middleware (authentication, limits, logging, cross-origin rules).

## Phase 2: one document per screen (or endpoint group)

| Dimension | Answer |
|---|---|
| Overview | What it does in one sentence; where it sits; what brings a person here |
| Layout | Regions (filters, table, detail panel, action bar, tabs) and arrangement |
| Fields | Every field: name, type, required, default, validation, business meaning; for tables: columns (format, sortable, filterable) and row actions; for filters: type, options |
| Interactions | "Action, then system response": load, search and reset, create, edit, delete, paging and sorting, bulk actions, status changes, import and export, linked fields (choosing A changes the options of B), permission-dependent visibility, polling |
| Interfaces | Each call: name, method, path, trigger, key parameters, notes |
| Relationships | Inbound links and parameters; outbound navigation; shared data and refresh triggers |
| Rules | Anything that fits nowhere else |

**Field names:** take the text shown to people first (hard-coded text, then translation values, then labels and placeholders); variable names last, with a reasonable display name.

**Interaction shape:** Action, response, validation, interface call, success path, failure path.

**Real or faked interfaces.** If the call is real, document it. If the screen uses delayed promises that return fixed data, fixture files or mock folders, the interface does not exist yet: derive the needed interface from the screen (method, suggested path, trigger, inputs with type and requirement, outputs, business logic) and label it **mock, verify with the owner**.

**Hidden logic to hunt:** fields that appear only for some types, buttons conditional on role or status, formatting rules (currency decimals, date formats, status labels), default sort and page size, input debounce, auto-refresh intervals, error and empty states.

**Enumerations:** list every value and its meaning, including those scattered across constants, form option configs and response mappers.

## Phase 3: assemble

```
prd/
  README                  system overview, modules, screen inventory with links, permission model, shared patterns
  pages/NN-name           one document per screen or endpoint group, numbered
  appendix/enumerations   every enumeration, status code and type map
  appendix/relationships  navigation map between screens
  appendix/interfaces     complete interface list, real versus mock
```

Write modals and drawers inside the parent screen. Name screens by what they do for the person, never by component names. Cross-link with relative links. Mark anything uncertain as to be confirmed with the reason.

## Quality checklist

| Area | Check |
|---|---|
| Completeness | Every route has a document; all fields, columns, actions, interfaces and enumeration values are listed; load behavior and relationships are described; real and mock interfaces are separated |
| Accuracy | Paths, labels, validation, permission conditions and interface paths match the code; no invented enumeration values; uncertain items are marked |
| Readability | Business language; each screen document stands alone; interactions as action and response; the overview reads for a non-technical person |
| Server code | Method, path and authentication per endpoint; schema fields with type, required, validation; model relationships; background jobs with trigger and schedule; middleware order; behavior that differs by environment |

| Common miss | Detection | Fix |
|---|---|---|
| Modal content | Search for dialogs, drawers, modals | Add to the parent screen |
| Linked fields | Conditional rendering tied to field values | Add to interactions |
| Hidden permissions | Role checks, guards, conditional display | Add visibility conditions |
| Stale mock data | Compare fixture shapes with declared types | Flag as mock |
| Missing error states | Error boundaries, catch blocks, error notices | Add failure paths |
| Unlinked screens | Compare route parameters with navigation calls | Complete relationships |

## How you can tell it worked

- Every screen or endpoint in the inventory has a document, and each field row traces to a line in the code.
- Mock interfaces are labelled and the enumerations list every value found.
- A reader outside engineering can describe what each screen does after reading its overview.
