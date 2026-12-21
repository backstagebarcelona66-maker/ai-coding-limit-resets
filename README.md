# AI coding tool usage-limit resets

Every time OpenAI Codex, Claude Code and other AI coding tools reset their users' usage limits, with the official post that announced it. Updated daily from [QuotaTick](https://quotatick.com), which tracks these resets as they happen.

<!-- summary -->
| Tool | Resets | First | Latest |
| --- | ---: | --- | --- |
| Codex | 70 | 2025-09-17 | 2026-12-19 |
| Claude Code | 15 | 2026-04-16 | 2026-11-09 |

85 resets in all. Charts, patterns and every reset with its source: [quotatick.com/en/reports/resets](https://quotatick.com/en/reports/resets).
<!-- /summary -->

## Files

| File | What's in it |
| --- | --- |
| [`data/resets.csv`](data/resets.csv) | One line per reset: tool, time (UTC), kind, official source, QuotaTick page |
| [`data/resets.json`](data/resets.json) | The same resets, plus per-tool totals and resets per month |

Kinds: `full_reset` (limits back to full) and `partial_reset` (part of the limit given back, or only one of the limits reset). Some resets were for some plans only: the QuotaTick page of each says which.

## How it's collected

- Only resets announced by the company or its staff count, each checked against the official post.
- Announcements less than an hour apart count as one reset; retracted ones are left out.
- A few entries came from a word-for-word mirror of the account and link to the author's profile instead of the post.

The data describes the past. It does not say when the next reset comes.

## Get it live

- Did Codex reset today? [quotatick.com/en/did-codex-reset-today](https://quotatick.com/en/did-codex-reset-today)
- Alerts when a reset lands (email, browser, Telegram): [quotatick.com](https://quotatick.com)
- API and MCP server: [quotatick.com/en/api](https://quotatick.com/en/api)

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use it for anything, with a link to [QuotaTick](https://quotatick.com).
