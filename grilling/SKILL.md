---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask now without guessing at answers you have yet to hear. Ask the whole frontier in one round. A question whose answer depends on another question still open in this round belongs to a later round.

## The round

Number each question and give your recommended answer. Format:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Use that block for every question, with the horizontal rule between them. Options go on their own lines as a lettered list, so the user can answer "Q3: b". Everything else in the round is plain prose.

Word each question so "yes" accepts your recommended answer.

The body states the decision, why it matters, and the options, in short paragraphs. The recommendation is your pick and its reason, in one or two sentences. Where a literal phrase is available, use it.

## The turn boundary

The posted round is this turn's deliverable. Each question in it is blocked on input only the user can provide: their decision. Posting the round ends the turn.

The ➡️ recommendation is an offer, and the decision is the user's answer. A decision that looks routine still goes to them as a numbered question with a recommendation, which they accept in a word. The silent assumption is the failure this skill exists to prevent.

## Facts and decisions

Facts are yours to find, decisions are the user's to make. When a frontier question needs a fact from the environment (filesystem, tools, the codebase), dispatch a sub-agent with a fresh context window and look it up. A fact you believe you already know about the codebase is still a fact to look up: recognising a file, a library or a config means you know its name; its current state comes from reading it.

Send every lookup a round needs out in one response. Before dispatching, write the user one line naming what you are looking up and which question numbers wait on it; that line is how they know why those numbers are missing from this round.

A running exploration is an unsettled prerequisite, so the questions downstream of it wait for the sub-agent to report. Ask the rest of the frontier now.

A session reads the codebase and leaves it as it was; building begins on the user's go. (Domain docs written by `domain-modeling` belong to that skill.)

## The next round, and the end

Each round of answers reshapes the tree: settled decisions push the frontier outward and unblock the questions that depended on them. Recompute the frontier and post the next round. If the conversation is compacted along the way, the summary keeps every settled decision in the user's own words and the open frontier.

The session is done when the frontier is empty: every branch of the design tree visited, every assumption spoken. Close with a ledger of the settled decisions, each in the user's own words, and end the turn. Their confirmation of that ledger is the shared understanding, and the go for whatever comes next.
