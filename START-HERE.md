# Start here: the study prompt

Copy the box below into a **new chat** in any AI (Claude, ChatGPT or Gemini). Fill in the last two lines and send.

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
- Progress template: https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/progress/progress-template.md
- Every other file, with its link: https://raw.githubusercontent.com/bluebud123/mos-ortho-viva-bank/main/FILES.md

ONLY if opening a link gives you an error: say so in one line, then tell me to open https://github.com/bluebud123/mos-ortho-viva-bank, tap Code → Download ZIP, unzip it, and attach AGENTS.md, errata.md, my-progress.md and today's topic file. Never pretend you have read a file you haven't.

TODAY I WANT: [e.g. viva on spine / long case DDH / MEQ trauma / "anything"]
MY PROGRESS FILE: [attach my-progress.md. First time? Download the progress template, rename it my-progress.md, and attach it]
```

## Your progress file

Before your **first** session, download [`progress/progress-template.md`](progress/progress-template.md) and rename it `my-progress.md`. Attach it every session, starting with the first. The rules at the top of the file tell any AI how to draw your progress bar, set review dates and hand the whole file back. When you type **"end"**, the AI hands back the whole updated file; save it over the old one.

Every week or two, the AI offers to draft an anonymous progress report for GitHub. This shows the maintainer which answers juniors struggle with.

## Tips

- **Gemini** can open the links in the prompt but not topic files found through them. When it asks, attach the file it names. For a permanent setup, make a Gem and upload `AGENTS.md`, `errata.md` and the topic files you use most.

- Always use a **new chat** for each session. Long chats drift from the rules.
- The rules live in `AGENTS.md`, not in the prompt. When the rules improve, you get the update automatically without copying anything new.
- An AI may read a stored copy of the files that's a few hours old. That's fine for studying.
- For a permanent setup, put the prompt in a Claude Project, ChatGPT Project or Gemini Gem. Then each session only needs "Today I want: …".
