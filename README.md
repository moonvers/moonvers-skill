# Moonvers Skill

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Deploy with your AI agent](https://img.shields.io/badge/deploy%20with-your%20AI%20agent-6E40C9.svg)](https://moonvers.com/connect/?utm_source=github&utm_medium=moonvers-skill&utm_campaign=gh-launch)

Use the Moonvers Skill to teach your AI coding assistant how to deploy an app, diagnose a failed build and update the same project. The connector gives it access to your account after sign-in.

## Install

Use a chat that supports remote MCP connectors and can build your app. You need a Moonvers account to publish. For tested installation paths, see [compatibility checks](#compatibility-checks).

1. **[Choose your AI tool](https://moonvers.com/connect/)** and add the Moonvers connector (`https://mcp.moonvers.com`). Sign in in your browser. Never paste a password or API key into chat.

   [Free plan](https://moonvers.com/pricing) · 1 project, 50 MB total storage including the database and versions, 10,000 visits a month. The app sleeps when idle and wakes on a visit. Use the included address. Custom domains and team access require a paid plan.

2. **Publish a sample.** In the connected chat, ask “Build a picnic RSVP page for Saturday at 3 pm with a guest list. Publish it on Moonvers and send me the link.” Open the link and add a fictional guest.
3. **Update the same app.** Ask “Move the picnic to 4 pm. Update the same project and keep the guest list.” Refresh the original link and check the time and your sample RSVP.

[Explore the RSVP example](https://github.com/moonvers/moonvers-examples/tree/main/event-rsvp) · [Ask the community](https://github.com/moonvers/moonvers-skill/discussions/1)

[Plugin commands and standalone downloads](#other-installation-options) · [Compatibility checks](#compatibility-checks)

**Current revision:** `r189` (2026-12-26) · [What changed](CHANGELOG.md) · [All releases](https://github.com/moonvers/moonvers-skill/releases)

### → [moonvers.com](https://moonvers.com/?utm_source=github&utm_medium=moonvers-skill&utm_campaign=gh-launch)

An API key is only for your own automation, such as CI or a script that calls the Moonvers API. Keep it in a secret manager or an environment variable. Never paste it into a chat.

## What the connector can do, and what it may touch

| Permission | What it covers | Tools |
|---|---|---|
| Read projects (granted by default) | See projects, versions, logs, domains, members, visitor numbers, status; check a project before a deploy, and whether a name is free; list old versions to delete (the person deletes them on the project's Versions screen in the Moonvers app) | `list_projects` `project_info` `deploy_status` `project_health` `check_project` `check_name` `list_versions` `list_env` `domain_status` `deploy_logs` `visitor_stats` `launch_check` (per project) `list_members` `import_status` (only where switched on) `platform_status` `delete_versions` |
| Deploy and manage projects (granted by default) | Deploy, change settings, domains, variables, members, password protection; open the database export page | `create_project` `deploy` `redeploy` `create_upload` `upload_files` `commit_upload` `rollback` `set_env` `delete_env` `add_domain` `verify_domain` `remove_domain` `pause_project` `resume_project` `set_password` `remove_password` `invite_member` `set_member_role` `remove_member` `export_database` |
| See plan and usage (granted by default) | Plan and usage, read-only | `account_usage` `upgrade_link` |
| Start deleting a project (only when the assistant asks for it by name) | Starts a deletion; the person finishes it in the Moonvers app | `delete_project` |
| Delete old versions (only when the assistant asks for it by name) | Not used for deleting: the person deletes old versions for good on the project's Versions screen in the Moonvers app | none |
| Replace a database (only when the assistant asks for it by name) | Gets a project's Moonvers database ready to be replaced with a copy of another PostgreSQL database and shows a preview; the person starts the import, and any roll back, in the Moonvers app | `import_database` (only where switched on) |
| Download source files (only when the assistant asks for it by name) | The raw source ZIP, which may contain secrets | `download_source` |
| No permission | The build guide | `get_build_guide` |

Your client sends the permissions it wants; you approve them in the browser, and you can review connected apps in your account. An assistant that asks for nothing gets only the first three rows, plus the build guide. Some tools are available only on accounts or projects where Moonvers has switched them on. Moonvers asks a new connection only for those three; the other permissions are given only to an assistant that asks for them by name, and you approve each one. Deleting old versions for good is done by you on the project's Versions screen in the Moonvers app, not by the assistant.

## Compatibility checks

Checked 2026-12-28 against r189. A dash means **not tested**, including the client version where unknown. Installation alone does not verify a live deployment.

| Client | Version | Clean install | Sign-in | Deploy | Open URL | Update |
|---|---|---|---|---|---|---|
| Claude Code | 2.1.251 | Passed (public marketplace, 1.189.0) | — | — | — | — |
| Claude web | — | — | — | — | — | — |
| ChatGPT | — | — | — | — | — | — |
| Codex CLI | 0.180.0-alpha.5.1 | Passed (public marketplace, 1.189.0) | — | — | — | — |
| Gemini CLI | — | — | — | — | — | — |
| Kiro | — | — | — | — | — | — |
| Cursor | — | — | — | — | — | — |
| Cline | — | — | — | — | — | — |
| VS Code / Copilot | — | — | — | — | — | — |
| Windsurf | — | — | — | — | — | — |
| Gemini Gem | — | — | — | — | — | — |
| ChatGPT custom GPT | — | — | — | — | — | — |
| LobeHub | — | — | — | — | — | — |
| Claude desktop | — | — | — | — | — | — |

The LobeHub listing tracks the connector server version separately from the Skill package.

## Other installation options

<details>
<summary>Installation commands by tool</summary>

**Claude Code** (inside a session):

```text
/plugin marketplace add moonvers/moonvers-skill
/plugin install moonvers@moonvers
```

**Codex CLI** (tested version above):

```bash
codex plugin marketplace add moonvers/moonvers-skill
codex plugin add moonvers@moonvers
```

**Gemini CLI:**

```bash
gemini extensions install https://github.com/moonvers/moonvers-skill
```

**Kiro:** Powers panel, Add Custom Power, Import power from a repository URL, then enter `https://github.com/moonvers/moonvers-skill`.

**Cursor:** a team admin can import this repository as a team marketplace (Dashboard, Plugins & MCPs, Add Marketplace, Import from Repo). For one person, add the connector: [connect Cursor](https://moonvers.com/connect/?utm_source=github&utm_medium=moonvers-skill&utm_campaign=gh-launch).

**Cline:** ask Cline to set up Moonvers MCP from this repository; the steps it needs are in [`llms-install.md`](llms-install.md).

**Claude and ChatGPT in the browser, VS Code and others:** add the connector `https://mcp.moonvers.com`, as in [Connect your AI](https://moonvers.com/connect/?utm_source=github&utm_medium=moonvers-skill&utm_campaign=gh-launch).

</details>

### What the plugin connects to

- **One remote server:** `https://mcp.moonvers.com`, run by Moonvers, with OAuth sign-in. What it may do is in [What the connector can do](#what-the-connector-can-do-and-what-it-may-touch).
- **Nothing else runs on install:** no hooks, no install scripts, no local server, no telemetry in the plugin. The Skill's two helper scripts run only when your agent runs them.
- [Privacy](https://moonvers.com/privacy/) · [Terms](https://moonvers.com/terms/) · [Contact](https://moonvers.com/contact/)

<details>
<summary>Standalone Skill files without the plugin</summary>


Merge instructions into existing files to preserve your project settings. Instruction files alone do not grant account access.

- **Windsurf or Codex:** use [AGENTS.md](dist/AGENTS.md) in the project root.
- **GitHub Copilot:** use [copilot-instructions.md](dist/copilot-instructions.md) under `.github/`.
- **ChatGPT custom GPT or Gemini Gem:** use the [GPT instructions](dist/chatgpt-instructions.txt) or [Gem instructions](dist/gemini-gem-instructions.md) with the [guide](moonvers-guide.md) as knowledge.
- **Claude desktop:** use the [release bundle](https://github.com/moonvers/moonvers-skill/releases/latest) if your client supports custom Skills.
- **LobeHub:** [listing metadata](lhm.plugin.json) only. No tested installation procedure.
- **Download page:** [moonvers.com/skill/](https://moonvers.com/skill/?utm_source=github&utm_medium=moonvers-skill&utm_campaign=gh-launch) has the right file for your tool.
- **From this repo:** choose the [file for your assistant](dist/) or read the [complete guide](moonvers-guide.md).
- **From a release:** each [release](https://github.com/moonvers/moonvers-skill/releases) carries the `.skill` bundle, the kit ZIP and the single-file guide.
- **For agent builders:** the discovery index is at `https://app.moonvers.com/.well-known/agent-skills/index.json`.

</details>

The source folder and standalone guide now use the Moonvers name. If you installed the Skill manually, update your local folder and script paths together. Keep only one active copy. If you installed the plugin before r189, your existing installation keeps its original identifier. To switch, add the new marketplace, install the new package and verify the connection before retiring the previous one. Keep the [previous release](https://github.com/moonvers/moonvers-skill/releases/tag/r187) available for rollback.

## Staying up to date

The Skill is versioned with the product (`rNN`). The revision you have is in [`VERSION`](VERSION) and in the "Skill version" section of the [Skill](moonvers/SKILL.md). The current published revision is always at:

```text
https://app.moonvers.com/skill/version.json
```

If its `revision` is higher than yours, download the new files from [moonvers.com/skill/](https://moonvers.com/skill/) or the latest release. Agents connected through Moonvers MCP read the current guide from Moonvers itself (the connector's `get_build_guide` tool), so they never depend on an old local copy.

## Repository guide

- [Skill instructions](moonvers/SKILL.md) and [reference guides](moonvers/references/) cover setup, deployment and recovery.
- [Plugin distribution](skills/moonvers/) and [assistant files](dist/) are generated from the same source.
- [Build script](build.mjs) and [adapter settings](adapters.json) produce the release kit.
- **Release maintainers:** from a clean checkout with Git, Python 3.9+ and Node 20+, run `python3 package-release.py ../release-candidate` with a new directory. This builds the guide, Skill and kit from tracked sources, checks the plugin copies and verifies each archive locally. It never publishes.

## Safe by default

This repo is documentation, plugin manifests, helper scripts and a build script. It holds no secrets. When the helper script packages a project, `.env` files, `node_modules` and `.git` are always left out.

## More

[Docs](https://docs.moonvers.com/docs/getting-started/) · [llms.txt](https://moonvers.com/llms.txt) · [Changelog](https://moonvers.com/changelog/) · [Status](https://moonvers.com/status/) · [Security](https://moonvers.com/security/) · [Support](https://moonvers.com/contact/)

Found a security issue? Please don't open a public issue. Report it as described at [moonvers.com/security/](https://moonvers.com/security/).

## Contributing

[Open an issue](https://github.com/moonvers/moonvers-skill/issues/new/choose) for bugs or suggestions. We do not accept outside pull requests. See our [contribution policy](https://github.com/moonvers/.github/blob/main/CONTRIBUTING.md). Report sensitive matters through [private support](https://moonvers.com/contact/).

## License

MIT. See [LICENSE](LICENSE).
