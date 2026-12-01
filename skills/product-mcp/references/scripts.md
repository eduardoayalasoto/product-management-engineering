# Scripts

Purpose: document the one standard-library Python 3.9+ helper that checks a plugin listing package before upload. It uses no network, edits nothing and runs with `python -I scripts/check_listing_package.py --help`. Adapted from an MIT-licensed project; see NOTICE.md.

Use it when: you build a package for an assistant platform's directory (`references/assistant-platform-package.md`) and want the mechanical rules checked before every upload and in the product's own test suite.

## check_listing_package.py

```
python -I scripts/check_listing_package.py <package dir> [--zip <archive.zip>]
                                           [--manifest plugin.json] [--server-config mcp.json]
```

`<package dir>` is the folder whose contents become the archive: the manifest at its root, the server configuration, `skills/<name>/SKILL.md` and assets. Errors exit 1.

What it checks:

- **Identity and copy:** name pattern and length, description length, semantic version, author name, display name (length, one line, no "MCP", "server" or "plugin"), short and long description limits, a warning for pricing or promotion words.
- **Addresses:** the four listing addresses are present, secure and carry no credentials.
- **Review materials:** exactly five positive and three negative cases with their required fields, and a secure demo recording address.
- **Starter prompts and brand color:** at most three, unique, within the length limit, no mentions; the brand color has at least 2:1 contrast against white.
- **Images:** icon and logo exist inside the package, are within the size limit, and for PNG files the icon is square and at least 48 px with no side over 4,096 px.
- **Server configuration:** exactly one server, streamable HTTP, a secure address, empty headers, and an explicit declared authentication type (none, sign-in, mixed). A fixed-key declaration is an error because the portal cannot connect it.
- **Skills:** at least one, with frontmatter name and description, unique names, combined plugin and skill name within 64 characters, a non-empty body.
- **Never in the package:** keys named test credentials, reviewer instructions or a client secret anywhere in either JSON file.
- **With `--zip`:** the archive holds exactly the folder's files, byte for byte, with the manifest at its root. A stale or hand-built archive fails here.

What it cannot check: the verified identity, the domain token, the platform's tool scan, the reviewer account, or whether an address really answers. Those stay on the pre-submission list in `references/assistant-platform-after-publication.md`.

Keep the same equality as a test in the product's suite so the archive stays true between uploads.

## How you can tell it worked

- `python -I scripts/check_listing_package.py --help` exits 0 and prints usage.
- On a package folder and its freshly built archive it prints "0 errors"; after editing a file without rebuilding the archive it exits 1 and names the differing file.
- Removing one positive review case, or setting an unknown authentication type, makes it exit 1 with that reason.
