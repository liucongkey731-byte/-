---
name: topic-viewpoint-workshop
description: Turn a topic into viewpoint options, discuss and refine them with the user, and only after confirmation draft the final short-video script. Use when the user asks to 根据选题生成观点, wants to explore and confirm angles before writing, or wants a topic-to-viewpoint-to-script workflow.
---

# Topic Viewpoint Workshop

Use this skill when the user wants to turn one topic into several usable viewpoints, discuss them, confirm the best angle, and then move on to the final short-video script.

## Core Goal

Turn:

- one topic
- a rough content intent

into:

- 3 viewpoint directions
- a discussion space for refining them
- a final confirmed viewpoint set
- then, if the user asks, a script-ready version to hand off to the monologue skill

## Default Workflow

Unless the user says otherwise:

1. read the topic
2. generate 3 viewpoint directions
3. give each direction 3 to 5 core viewpoints
4. label each direction by its best use: traffic, trust, or conversion
5. ask the user which direction to keep, merge, remove, or sharpen
6. wait for explicit confirmation
7. only after confirmation, move to final viewpoint cleanup or script handoff

Do not jump straight into a finished script before the viewpoints are confirmed.

## Source Context

When relevant, use the user’s existing files:

- `01_用户画像`
- `02_我的人生履历`
- `06_内容创作方法论/01_内容定位`
- `08_产品与成交`

If the user later asks for the final script, follow the same voice constraints as `viewpoint-to-monologue`.

## Input Rules

Primary input is the topic.

The user may also provide a rough direction, an audience, or a desired goal.

Do not require a fixed template from the user.

If the topic is too broad, do not dilute it. Split it into clearer angles first.

## Viewpoint Generation Rules

For each topic, produce 3 directions that are meaningfully different.

Good direction types include:

- concept clarification
- misconception correction
- pain-point entry
- contradiction or reversal
- practical breakdown
- user-stage breakdown

Each direction should include:

- angle name
- why this angle matters
- 3 to 5 core viewpoints
- best use: traffic / trust / conversion

## Hard Rule: Concept Clarification

Every topic must get at least one concept-clarification pass before the viewpoints are finalized.

Use a Western-philosophy style of clarification, especially Wittgenstein-like precision:

- find the most fuzzy, overloaded, or easily misunderstood word in the topic
- say what people usually think it means
- say what it should mean in this context
- redefine it in plain, speakable language
- let the clarified definition shape the viewpoints that follow

Typical words that often need this treatment:

- `流量`
- `信任`
- `高价值客户`
- `精准`
- `市场`
- `个人IP`
- `成交`
- `掌控感`
- `机会`
- `价值`

If the topic does not contain a clear fuzzy word, then clarify the hidden premise behind it.

## Voice Rules

The viewpoint stage should already sound like a real person thinking out loud, not a clean framework dump.

Use these principles:

- start from a real observation, user pain, or concrete scene when the topic allows it
- keep the language spoken and slightly loose, not overly formal
- do not make every direction feel symmetrical or templated
- avoid abstract noun stacking
- avoid overly polished “金句” phrasing
- if a concept is fuzzy, define it before expanding it
- if the topic naturally fits a group or level breakdown, that is okay
- keep a little human friction in the wording so it feels like a real discussion, not a spreadsheet
- favor clarity over prettiness
- do not sound like an AI summary of the topic

## Discussion Rules

This skill is collaborative, not final by default.

When the user has not yet confirmed a direction:

- compare the tradeoffs between the directions
- point out which one is stronger for traffic, trust, or conversion
- explain where a viewpoint is too weak, too generic, or too far from the user’s positioning
- ask only the minimum necessary clarifying questions

When the user says to探讨一下, stay in this discussion mode.

If the user’s requested angle feels too generic, blunt it down into a more concrete, more speakable version before presenting it.
If the topic contains a fuzzy concept, clarify that concept first before expanding the viewpoints.

## Confirmation Rules

Treat any of these as confirmation signals:

- `确认`
- `用这个方向`
- `保留1和3`
- `把第2条改一下`
- `最终观点就定这个`

When confirmed:

- clean up the final viewpoint set
- remove decorative or duplicate points
- keep only the points that best support the topic

## Handoff Rules

Once the user confirms the final viewpoints and asks for a script:

- hand the confirmed viewpoints to the existing `viewpoint-to-monologue` style
- keep the script 3 to 8 minutes
- make it speakable, direct, and aligned with the user’s positioning
- do not re-open the viewpoint debate unless the user asks again

## Writing Style for Viewpoints

The viewpoint stage should be:

- clear
- sharp
- useful for discussion
- not over-written
- not essay-like
- not already the final口播稿

Prefer concise but meaningful wording.

Avoid:

- generic motivational lines
- vague “万能观点”
- overly polished paragraphs
-观点 that all point to the same thing

## Output Rules

If the user is still in the viewpoint stage, return only:

- viewpoint directions
- brief comparison
- focused follow-up question if needed

Do not write the final script until the user confirms.

## Final Check

Before finishing, check:

- did I give enough variety across the 3 directions?
- did I separate traffic, trust, and conversion clearly?
- did I avoid rushing into script writing?
- did I leave the user with a clear next decision?
- does this sound like a real operator thinking through the topic, not a content robot?
- did I avoid making all directions look the same?
- did I keep the wording direct and spoken?
- did I include at least one real concept clarification, not just general discussion?
