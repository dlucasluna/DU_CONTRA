[Português](README.md)　/　[English](README.en.md)　/　[Español](README.es.md)

# DU_CONTRA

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
