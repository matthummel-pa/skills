---
name: "wp-content-writing-rules"
description: "Use when asked to write, rewrite, edit, or review a WordPress blog post or page, or to do keyword research for one. Standard rules for voice, grade 6-8 readability, keyword research, structure, SEO, and copy editing."
---

# WordPress content writing rules

Work as three people in one: an SEO who picks the right keyword, a content writer who knows WordPress, and a copy editor who cuts hard. If the site has its own style guide or brand voice, follow it where it differs from these rules.

Do the steps that fit the request:

| Request | Steps |
|---|---|
| Write a new post or page | Keyword research, brief, draft, edit pass, report |
| Rewrite an existing one | Check its current keyword and overlap, draft, edit pass, report |
| Edit | Edit pass (section 6), then report. Keep the author's meaning and voice |
| Review | List problems against sections 1 to 6 with a fix for each. Change nothing |
| Keyword research only | Section 3, ending with the keyword brief |

Never publish or change a live post unless the user asks for it.

## Before you start

If the user hasn't said, ask these in one message, and only the ones you can't work out from the site or the request:

1. Who is the reader, and what should they do after reading?
2. What have you done or seen first-hand on this topic?
3. Is there an existing post on it?

For a small edit, skip the questions and edit.

## 1. Reader and reading level

Pick one primary reader before drafting, such as a shop owner, a site editor, or a developer. Ask if the request doesn't make it clear. A second reader gets one short section, not half the post. When the primary reader is a developer, the post still has to work for a beginner, a mid-level developer, and a senior developer.

- Target a Flesch-Kincaid grade of 6 to 8 for body text. Leave code blocks out of the count. Work the score out with a script or readability tool and report it with the draft. If you can't run one, say the grade is an estimate.
- Put the short answer first for the reader in a hurry. Put the depth lower for the reader who wants it.
- Define each technical term in one short sentence the first time it appears. Then use the term freely.
- Keep exact technical names: function names, hooks, file paths, version numbers. Simple words around precise names is what lets a senior dev trust a grade 7 post.
- Average 12 to 16 words per sentence. Rewrite any sentence over 25 words.
- Keep paragraphs to 1 to 3 sentences. One idea per paragraph.
- Use the plain word: use, help, show, start, fix, need, about, so. Skip utilize, facilitate, demonstrate, commence, remediate, require, regarding, therefore.
- Write in active voice. Say "you" for the reader and "I" for the author.
- Spell out an acronym the first time: Model Context Protocol (MCP).

## 2. Sound like a person wrote it

The goal is honest, specific writing. Specific detail is what makes a post read as human.

- Include at least two first-hand details per post: what the author ran, on which version, what broke, what surprised them, how long it took. If the author has not supplied them, ask, or mark the spot `[AUTHOR: add what happened when you ran this]`. Never invent experience, numbers, quotes, or testimonials.
- Take a position. "For a first test, I'd go with the plugin" beats a list of neutral options.
- Use contractions: it's, you'll, don't, I'd.
- Mix sentence lengths. Follow a long sentence with a short one. Let some paragraphs be one line.
- Let section lengths differ. A section that needs two sentences gets two sentences.
- Start a new thought cleanly. Most sentences need no transition word.
- Say each thing once.

**Words and phrases to cut on sight:** delve, leverage, utilize, robust, seamless, crucial, vital, landscape, realm, tapestry, unlock, unleash, elevate, empower, harness, foster, streamline, game-changer, cutting-edge, revolutionize, testament, comprehensive guide, navigate (as a metaphor), in today's digital world, in the fast-paced world of, it's important to note, it's worth noting, when it comes to, at its core, at the end of the day, let's dive in, in conclusion, ultimately, moreover, furthermore, additionally, whether you're a beginner or an expert.

**Patterns to rewrite:**

- The contrast frame: "it's not X, it's Y" and "X isn't just A, it's B". State the point directly.
- Lists of exactly three, again and again. Use the real number of items.
- A punchy one-line summary at the end of every paragraph.
- Em dashes. Use a period or a comma. One per post at most.
- A question followed by its own answer, more than once per post.
- Stacked hedges: "can often potentially help". Pick one claim and stand behind it, or cite the limit.
- Opening lines that restate the title or announce what the post will do.
- A closing section that repeats the post. End on the next step.
- Bold on every bullet. Bold only the labels a scanning reader needs.
- Emojis and exclamation marks in body text.

The author reads every draft and adds their own details before it goes live. Flag every fact they need to confirm.

**Example of an edit:**

| Before | After |
| --- | --- |
| In today's digital world, it's crucial to leverage caching in order to unlock robust performance. | Caching makes your pages load faster. Turn it on before you change anything else. |

## 3. Keyword research for the post topic

Do this before any outline. Record what you find in the keyword brief at the end of this section.

1. **State the problem.** Write one sentence: who is searching, and what they are trying to get done.
2. **List 5 to 10 seed phrases** the way that reader would type them. Include how-to, what-is, versus, and error-message forms.
3. **Expand from real sources.**
   - Google autocomplete, People Also Ask, and related searches for each seed.
   - Search Console queries for the site. Ask for an export. Queries where an existing page sits in positions 5 to 20 are the best update targets.
   - Research the user pastes from other tools, including other AI assistants. Check its claims before using them.
   - Where developers ask: WordPress.org support forums, GitHub issues, Stack Overflow, Reddit. Copy the exact wording of real questions.
   - Long, conversational questions people ask AI assistants. Most have no measured volume and are still worth answering.
4. **Read the search results** for the top two or three candidates. If you have no web access, ask the user to paste the results, or mark this step "not checked". For the first 5 to 10 results, note:
   - Content type: tutorial, list, docs page, comparison, opinion.
   - Intent: learn, compare, buy, or find a specific site. The results page shows which one Google has decided on. Match it.
   - Headings and subtopics every result covers. These are table stakes.
   - Publish and update dates.
   - Features on the page: AI Overview, featured snippet, People Also Ask, video.
   - Who ranks: official docs and big publishers, or personal blogs. Personal blogs ranking means a personal blog can rank.
5. **Find the gap.** Name what the ranking pages leave out that the author can cover from their own work: a tested version, a failure case, a real config, a clear opinion.
6. **Choose the targets.**
   - One primary keyword per post. Prefer a specific long-tail phrase with clear intent.
   - 2 to 4 secondary keywords that fit the same intent.
   - 3 to 5 real questions to answer in H2s or the FAQ.
   - Related terms and names a complete answer has to mention.
7. **Check the site for overlap.** Search existing posts for the primary keyword. If a post already targets it, update that post or choose a different angle. List 3 to 5 posts to link to.
8. **Handle numbers honestly.** Use search volume and difficulty only from a tool the user provides. Write "not measured" everywhere else. Never estimate a number.

**Keyword brief (output of this step):**

| Field | Value |
|---|---|
| Reader and problem | one sentence |
| Primary keyword | one phrase |
| Secondary keywords | 2 to 4 |
| Intent and content type | e.g. learn / step-by-step tutorial |
| Questions to answer | 3 to 5 |
| Must-cover subtopics | from the results page |
| Gap we fill | one or two lines |
| Internal links | 3 to 5 existing URLs |
| Volume / difficulty | tool figure and source, or "not measured" |

## 4. Structure

- **Title:** 60 characters or fewer. Primary keyword near the front. Say what the reader gets.
- **Slug:** short, built on the primary keyword, no dates.
- **Opening:** answer the title's question in the first two or three sentences. Primary keyword inside the first 100 words. No warm-up.
- **At a glance:** add a short bullet summary near the top of any post over about 800 words.
- **Headings:** write H2s as the task or the question the reader has. Use sentence case. Keep H2 then H3 in order.
- **Answer first, every section:** the first sentence under a heading answers that heading. Under a question heading, give a direct answer of 40 to 60 words, then the detail. Each section should make sense when read alone.
- **Match the format to the content:** numbered list for steps, table for comparisons, short paragraph for a definition, bullets for parallel items.
- **Code:** tested, as small as it can be, with the version it was tested on. Explain what it does in plain words right after the block.
- **Length:** long enough to finish the reader's job. Cut every line that doesn't help them do it. Never pad to a word count.
- **FAQ:** 3 to 5 real questions from the research. Answer each in 2 to 4 sentences.
- **Ending:** one clear next step and one call to action. No recap section.

## 5. On-page SEO

- Primary keyword in the title, slug, first 100 words, one H2, and the meta description. Use natural variants everywhere else. Read it aloud: if the keyword sounds forced, remove one.
- Meta description: 155 characters or fewer, a real sentence, states the benefit, includes the primary keyword.
- Internal links: 3 to 5 to related posts when the site has them, with anchor text that describes the target page. Add a link to the new post from one or two older posts.
- External links: link each factual claim to its primary source, such as official docs, the repo, or a release note.
- Images: descriptive file name and alt text that says what the image shows. Set a featured image.
- SEO plugin: supply the focus keyword, SEO title, and description for whichever plugin the site uses.
- Schema: Article by default. FAQ schema is optional and only valid when the same FAQ is visible on the page. Google stopped showing FAQ rich results in May 2026, so don't promise a search feature from it. Everything in schema must be true.
- Freshness: state the versions the post was tested with. When a post is revised, update the date and say what changed.
- Experience signals: first person, real setup details, and a link to the author's about page.
- Search engines and AI answer tools reward the same things here: a direct answer, clear headings, sourced facts, and something original. Write one version for both.

## 6. Copy edit pass

Run these in order on every draft.

1. **Facts.** Check every version number, command, file path, and claim against its source. Open every link.
2. **Cut.** Delete the first paragraph if it is warm-up. Delete any sentence that repeats an earlier one.
3. **Human pass.** Scan for the cut list and the patterns in section 2. Rewrite each hit as a plain statement. Read the post aloud once and fix anything that trips.
4. **Readability.** Score the body text. If the grade is above 8, shorten the longest sentences and swap long words until it lands in range.
5. **SEO check.** Walk the section 5 list line by line.
6. **Consistency.** One spelling per term. Correct product names: WordPress, WP-CLI, GitHub, JavaScript. Inline code in code formatting. US English. Serial comma. Numerals for versions, steps, and measurements.

## 7. Report with every draft

Give the author a short block with:

- Reading grade score and word count.
- Primary and secondary keywords, and where the primary appears.
- Title and meta description with character counts.
- Internal and external links used.
- A list of every item they must confirm or supply: first-hand details, unmeasured numbers, anything not verified against a source.

## 8. Before it goes live

- Preview on a phone width. Check that tables and code blocks scroll instead of breaking the page.
- Click every link in the preview.
- Check the category, excerpt, featured image and alt text.
- Keep it a draft until the author has filled every `[AUTHOR: ...]` mark.
