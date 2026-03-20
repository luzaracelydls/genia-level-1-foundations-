# Week 1 Lab - Prompting Foundations

## Objective
- Summarize a short article using a basic prompt template.
- Compare two prompt styles for the same task and record differences.

## Short Article
Artificial intelligence assistants are being adopted in software teams to reduce repetitive work such as writing boilerplate code, generating test cases, and drafting documentation. Teams report faster delivery for routine tasks, but they also observe new risks: over-trusting generated output, weaker understanding of core logic, and hidden security issues in copied code. To use assistants well, teams are defining review rules, requiring source checks for factual statements, and tracking where generated code was accepted or rejected. Early results suggest that productivity improves most when assistants are used for drafts and exploration, while final decisions remain with human developers.

## Prompt Style A - Basic Prompt Template
### Prompt
Summarize the article in 4 bullet points for a beginner audience.

### Output
- AI assistants help software teams reduce repetitive work like boilerplate code and documentation drafting.
- Teams often deliver routine tasks faster when they use assistants in their workflow.
- Risks include trusting outputs too quickly, weaker technical understanding, and potential security flaws.
- Best practice is to use assistants for drafts and exploration, while humans keep final review and decisions.

## Prompt Style B - Structured Role + Constraints
### Prompt
You are a technical learning coach.
Task: Summarize the article for junior developers.
Constraints:
- Use exactly 3 bullet points.
- Include one benefit, one risk, and one recommended practice.
- Keep each bullet under 18 words.
- Use plain language.

### Output
- Benefit: AI assistants speed up repetitive coding and documentation work.
- Risk: Teams may trust wrong or insecure code without careful review.
- Practice: Use AI for drafts, then apply strict human checks before merging.

## Comparison of Prompt Styles
| Dimension | Style A (Basic) | Style B (Structured) |
|---|---|---|
| Specificity | Low | High |
| Output Consistency | Medium | High |
| Readability | Good | Very good |
| Controllability | Low | High |
| Risk of Drift | Higher | Lower |

## Recorded Differences
- Style A gives a broad summary and is easy to write, but output length and focus can vary between runs.
- Style B is more controlled and repeatable because role, audience, and constraints are explicit.
- Style B better supports grading and automation because format rules are deterministic.
- Style A is better for quick brainstorming; Style B is better for production workflows.

## Conclusion
For Level-1 foundational exercises, both prompts are useful:
- Start with Style A for quick exploration.
- Move to Style B when you need predictable outputs, evaluation consistency, or integration into a pipeline.
