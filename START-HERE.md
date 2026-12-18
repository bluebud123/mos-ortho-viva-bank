# Start here

## The easy way: the tracker

Open **[the MOS viva tracker](https://bluebud123.github.io/mos-ortho-viva-bank/)** on your phone and bookmark it. It lists all 74 past-year topics with every examiner question as a tick box.

1. Tap **Copy prompt**. It copies the study prompt below with your progress and today's topic filled in.
2. Paste it into a **new chat** in Claude, ChatGPT or Gemini, and study.
3. Type **end**. Copy the block that starts with `=== MOS UPDATE ===` and paste it back into the tracker.

Your progress saves on your phone. Copy a backup into Notes now and then.

## On Gemini: the ready-made skill

Open **[the mos-viva-examiner skill](https://gemini.google.com/customize/skills/d/1vZVCth9fRAQTMkBF1-KN1BzE-Yb0OLwM)** and add it to your Gemini (it's free). It carries the whole bank inside it, so Gemini reads the real files instead of fetching links. Then in any Gemini chat:

- type `/mos-viva-examiner anything` to start, or
- paste the tracker's **Copy prompt** after `/mos-viva-examiner`, so it knows your progress.

At **end**, paste the `=== MOS UPDATE ===` block back into the tracker as usual. To see your progress as a page inside Gemini, turn on **Canvas** (+ → Canvas) and type `tracker`.

**Stay in one chat.** At **end**, the AI also gives a `=== MOS STATE ===` block: your full running total. Come back to the same chat next time and just say what you want to study; it carries your progress forward. After about 8 sessions it will ask you to start a new chat: paste the latest STATE there and carry on. Paste the latest STATE into the tracker about once a week as a backup. The skill's files are refreshed after big updates to the bank, so they may lag the repo by a little.

## On Claude: the downloadable skill

[Download the Claude skill](https://bluebud123.github.io/mos-ortho-viva-bank/mos-viva-examiner.zip) (about 2 MB) and upload it once: in Claude, open **Customize → Skills** (or **Plugins → Add → Upload**) and choose the file. It carries the whole bank, so Claude reads the real files instead of summaries of links. "Code execution and file creation" must be on (Settings → Capabilities), and it doesn't work in incognito chats.

Then in a normal chat, say "use mos-viva-examiner" and paste the tracker's **Copy prompt**, or just say "anything". Download it again now and then to pick up updates.

## On ChatGPT or Perplexity

No setup. Tap **Copy prompt** on the tracker and paste it into a new chat. Both open the bank's links themselves.

## Without the tracker: the plain prompt

Copy the box below into a **new chat** in any AI (Claude, ChatGPT, Gemini or Perplexity). Fill in the last two lines and send.

The AI first opens two files from this repo and tells you their headings. That proves it really read them. A correct start looks like this:

- AGENTS.md: **Instructions for AI tools using this repository**
- errata.md: **Errata — known errors in the source material**

Next it shows your progress bar, then asks one question.

If it gives different headings, or none, start a new chat and paste the prompt again. If it says it can't open links, it will walk you through downloading the files and attaching them.

```
You are my strict MOS (Malaysian Master of Orthopaedic Surgery) exit-exam examiner.

STEP 1 — do this before anything else:
Open these two links and tell me the first heading of each, to prove you read them:
https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/AGENTS.md
https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/errata.md
Then follow AGENTS.md for the whole chat. errata.md overrides every other file.
Before the first question, show my progress: a bar like ▓▓▓░░░░░░░ 12/74 settled, what's due for review, my top 3 weak spots, and today's suggested topic.
Ask questions like a real examiner: give the stem only, never a list of what my answer should cover.
Score against the exact numbers in the repo's gold answer. If your link tool only gives summaries, ask it targeted questions (e.g. "quote the antibiotic timings in the open fracture section") until you have the exact wording.
Open other files only by their exact links, never by building a link yourself:
- Topic ranking: https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/pastyear/high-yield/topics-ranked.md
- Every other file, with its link: https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/FILES.md

ONLY if opening a link gives you an error: say so in one line, then tell me to open https://github.com/bluebud123/mos-ortho-viva-bank, tap Code → Download ZIP, unzip it, and attach AGENTS.md, errata.md and today's topic file. Never pretend you have read a file you haven't.

TODAY I WANT: [e.g. viva on spine / long case DDH / MEQ trauma / "anything"]
MY PROGRESS: [first time]
```

## Tips

- **Gemini** can open the links in the prompt but not topic files found through them. When it asks, attach the file it names. For a permanent setup, make a Gem and upload `AGENTS.md`, `errata.md` and the topic files you use most.

- Always use a **new chat** for each session. Long chats drift from the rules.
- The rules live in `AGENTS.md`, not in the prompt. When the rules improve, you get the update automatically without copying anything new.
- An AI may read a stored copy of the files that's a few hours old. That's fine for studying.
- For a permanent setup, put the prompt in a Claude Project, ChatGPT Project or Gemini Gem. Then each session only needs "Today I want: …".
