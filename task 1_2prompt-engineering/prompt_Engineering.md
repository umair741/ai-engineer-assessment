# Task 1.2 — Advanced Prompt Engineering Challenge

The idea here is simple — take a vague, weak prompt and rewrite it so the AI actually understands what you want. I used techniques like Role Assignment, Few-Shot examples, Chain-of-Thought, and Negative Constraints depending on what each prompt needed.

---

## Prompt 1 — Social Media Post

**Weak version:**
```
Write a social media post for our new shoe brand.
```

This gives the AI zero direction. It doesn't know the brand, the tone, the platform, or what kind of post you want. The output is always going to be generic.

**Rewritten:**
```
Role: You're a social media marketer for a sneaker brand called Aero-Stride.

Brand voice examples:
1. "Built for the grind. 🛠️ Steel-toe safety meets cloud-like comfort. Shop the Pro-Series."
2. "Run the city. 🏙️ Reflective mesh for night runs, carbon plates for speed. Order now."

Now write an Instagram caption for our new Ultra-lightweight shoe with Zero-Gravity foam.

Rules:
- Max 50 words
- Max 3 emojis
- No generic words like "awesome" or "best"
- Focus on the pain point: heavy shoes that slow you down
```

**Techniques used:** Role Assignment, Few-Shot, Negative Constraints

**Why this works:** The few-shot examples set the tone better than any description could. Negative constraints stop the AI from writing the usual fluff. The pain point focus makes the output actually relevant.

**Before vs After output:**

| Before | After |
|--------|-------|
| "Introducing our amazing new shoe! Comfortable, stylish, and perfect for everyday wear. Shop now!" | "Heavy shoes slowing you down? 🪶 Zero-Gravity foam makes every mile feel like the first. This is what lightweight actually feels like. Link in bio." |

---

## Prompt 2 — Ad Copy

**Weak version:**
```
Make our ad copy more creative.
```

"More creative" means nothing to an AI. Creative how? Funnier? More emotional? Shorter? You'll get something random every time.

**Rewritten:**
```
Role: You're a copywriter writing an ad for SilencePro headphones (noise-cancelling).

Follow this structure: [Hook] → [Pivot] → [Solution]
Example: "The world is loud. But your focus shouldn't suffer. SilencePro — block the chaos."

Steps:
1. Pick a relatable distraction remote workers face (barking dog, loud neighbours, etc.)
2. Use that as your hook
3. Position silence as the solution

Rules:
- Max 30 words
- No "buy now" in the headline
- Don't mention price
```

**Techniques used:** Role Assignment, Chain-of-Thought, Few-Shot Pattern, Negative Constraints

**Why this works:** The [Hook → Pivot → Solution] structure gives the AI a proven framework instead of just saying "be creative." Chain-of-Thought makes it think about a real scenario first, so the output feels more grounded.

---

## Prompt 3 — Campaign Brief Summary

**Weak version:**
```
Summarize this campaign brief.
```

The AI will summarize everything equally — the important stuff, the irrelevant stuff, all of it. No structure, no priority.

**Rewritten:**
```
Role: You're a Project Manager summarizing a campaign brief for the CEO.

Steps:
1. Pull out the main revenue goal
2. Find the top 2 risks that could delay the launch
3. Write a 3-sentence summary — plain language, no jargon

Rules:
- Max 100 words
- Skip anything that doesn't have a deadline
- No technical terms or internal slang

[Paste brief here]
```

**Techniques used:** Role Assignment, Chain-of-Thought, Formatting Constraints

**Why this works:** Without the steps, the AI just rewrites the brief in shorter form. The CoT instructions force it to extract what actually matters — goals and risks. The CEO framing keeps the language clean and to the point.

---

## Quick Summary

| Prompt | Problem | Fix |
|--------|---------|-----|
| Social media post | No brand context or constraints | Role + Few-Shot + Negative Constraints |
| Ad copy | "Creative" is too vague | CoT + Pattern + Role |
| Brief summary | No priority, no structure | CoT + Role + Formatting |