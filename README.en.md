[Português](README.md)　/　[English](README.en.md)　/　[Español](README.es.md)

# DU_CONTRA

**If it’s broken, I’ll call it out.**

Use the agent for an independent second opinion. The original skill is still available below.

## Agent · DU_CONTRA

| Agent | |
|---|---|
| **DU_CONTRA** · `review` | Start with the highest-impact defect. |
| **SEM PIEDADE** · `deep` | Also investigate causes, edge cases, integrations and minute details. |
| **FISCAL** · `fiscal` | Compare against the previous report and flag blockers, uncertainties and regressions. |

### Install a native profile

```sh
git clone https://github.com/dlucasluna/DU_CONTRA.git
cd DU_CONTRA
```

Pick one install line. Run from the cloned directory. On Windows replace `python3` with `python` or `py -3`.

```sh
python3 du_contra.py install codex en
python3 du_contra.py install claude en
python3 du_contra.py install gemini en
```

Restart the client and ask it to delegate the review to the `du-contra` agent. Profiles are read-only. Check custom subagent support if the profile is missing. Installation refuses to overwrite an existing profile. Move the old profile out of the agents directory before updating.

[Codex](agents/en/codex/du-contra.toml) · [Claude Code](agents/en/claude/du-contra.md) · [Gemini CLI](agents/en/gemini/du-contra.md)

### Stateful audits with Codex CLI

Requires Python 3.9+ and a current, authenticated Codex CLI. The `run` command works independently of native profiles. Replace the sample path and filename.

```sh
python3 du_contra.py run ../project "Check whether the two-number average is correct." --lang en --mode deep --include calc.py
python3 du_contra.py run ../project "Recheck the requirements and look for regressions." --lang en --mode fiscal --include calc.py --watch 60
```

Watch runs once and repeats when selected file contents change. Stop with Ctrl+C. Each run may use your quota. There is no background service or automatic approval.

The default requests read-only access. With `--include`, selected text is sent to the model. Repeat for UTF-8 files up to 120,000 bytes combined. Without it, the CLI may inspect the project within its permissions. Share only authorized material and remove secrets first. Reports live under `~/.du-contra/history/` by project path. Up to 16,000 characters from the most recent report are supplied next time. Use `--no-memory` to skip reading and saving these reports.

Only use `--fix` on trusted projects. It enables workspace writes, excludes `--watch` and `--include`, and requires diff review. Restricted hosts may block commands.

```sh
python3 du_contra.py run ../project "Repair only the average formula and verify the results." --lang en --fix
```

Official guides · [Codex](https://developers.openai.com/codex/subagents/) · [Claude Code](https://code.claude.com/docs/en/sub-agents) · [Gemini CLI](https://geminicli.com/docs/core/subagents/)

## Skill and portable version

**Ready to ship? Put your work to the test.**

DU_CONTRA is a deliberately blunt, flaws-only review skill. It checks the original brief against the actual delivery, pinpoints failures and gives you a fix and a way to verify it. Use it for code, animation, interfaces, plans and work by humans or AI. Sarcasm is welcome. Evidence is required.

> “You asked for offline export and the only button calls a server. How the hell is that offline? Generate the file on the device. Disconnect, create a new record and check that it appears in the export.”

## Choose a format

[**Download English skill ZIP**](https://github.com/dlucasluna/DU_CONTRA/raw/refs/heads/main/downloads/du-contra-en.zip)　·　[**Copyable instructions**](downloads/du-contra-en.md)　·　[SKILL.md](skills/en/du-contra/SKILL.md)

## Set up in chat apps

### Claude

If custom skills are available, open **Customize → Skills → + → Create skill**. Upload the English ZIP and enable DU_CONTRA. Use the language ZIP, not the entire repository archive. If unavailable, paste the portable instructions into a chat.

### Gemini

In [Gemini](https://gemini.google.com/), open **Gems → New Gem**. Name it DU_CONTRA, paste the full **Copyable instructions** into the instructions field and save. Open the Gem and share the work.

### ChatGPT

Open **Copyable instructions** and paste the full text at the beginning of a conversation. For reuse, save it in project instructions if available. Attach the work and describe the original goal.

## Codex · Claude Code · Gemini CLI

Local installation requires Git and Python 3.9 or later. The installer copies only the chosen skill. It needs no API keys or extra packages and refuses to overwrite an existing folder.

```sh
git clone https://github.com/dlucasluna/DU_CONTRA.git
cd DU_CONTRA
```

Run **only the line for your client**. On Windows, replace `python3` with `py -3` or `python`. Pick one language per client.

```sh
python3 install.py codex en
python3 install.py claude en
python3 install.py gemini en
```

**Without Python** — Extract the language ZIP and place its `du-contra` directory at the corresponding path below. `~` means your home directory. `SKILL.md` must sit directly inside `du-contra`.

| CLI | User directory | Invoke or verify |
|---|---|---|
| Codex | `~/.agents/skills/du-contra/` | `$du-contra` |
| Claude Code | `~/.claude/skills/du-contra/` | `/du-contra` |
| Gemini CLI | `~/.gemini/skills/du-contra/` | `/skills list` |

Restart the client. In Codex or Claude Code use the command in the last column followed by your review request. In Gemini CLI, check the list and request a DU_CONTRA review. Gemini CLI may also discover the Codex installation. Avoid a duplicate if already listed. To switch languages, update or uninstall, move only this skill’s folder outside the skills directory first. Then install the desired version if needed.

## One-minute check

> DU_CONTRA, we have a 20-hour budget. The plan allocates 8 hours for research, 9 for implementation and 6 for review. The supplier says it fits. What is wrong and how do I verify a fix?

The review should find **23 hours, 3 over budget**. A project name does not grant access to private chats. Share only authorized material without credentials. Installation was tested in temporary directories. Results vary by model and platform.

## Build packages and run tests

```sh
python3 package_skill.py
python3 -m unittest discover -s tests -v
```

### Official documentation

[Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Gemini Gems](https://support.google.com/gemini/answer/15146780)

---
**DU_CONTRA** · [Lucas Luna](https://github.com/dlucasluna)
