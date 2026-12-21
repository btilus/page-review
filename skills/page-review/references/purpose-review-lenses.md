# How well the page serves its purpose

Review the experience from the relevant user's starting point. For each purpose,
use a concrete question the user brings, taken from the story's success
condition. For example, "Find out whether a colleague has a pending invitation
before deciding what to do next." When a page has several purposes, assess each
one and look for places where one makes another harder.

| Lens | What to examine |
| --- | --- |
| Visual hierarchy and attention | What draws attention first? Does it match what the user needs first at this point in the task? Check placement, scale, weight, contrast, and competing emphasis in the first view and after scrolling. |
| Layout and grouping | Are things the user compares or uses together shown together? Check proximity, alignment, spacing, and section order. Look for labels, totals, and actions separated from what they describe. |
| Content and readability | Can the user tell where they are, understand their options, and find the answer by scanning? Check headings, labels, copy length, and whether guidance appears where it's needed. |
| Task flow | Does the page give the user what they need to make the decision or take the next step? Is the next step clear, and does it lead somewhere that continues the task? Consider how the design handles empty, long, and exceptional content. |
| Accessibility | Can people perceive the cues the task depends on? Use the [accessibility design checks](accessibility-checks.md). |
| Responsive layout | At the widths the project supports, does the user still see essential information and the main action first? Check reading order, wrapping, and what gets pushed out of view. |
| Consistency | Do labels, controls, layouts, and states match the project's design system and nearby pages? Flag differences that would confuse the user. |

Use the lenses as prompts, not a checklist to report against. Report a
meaningful issue once, under the lens that best explains its impact. Don't treat
a predicted scanning path, a button style, or an amount of whitespace as a
universal rule. Compare emphasis with the user's need.

A screenshot shows placement, prominence, and clipping. User research shows
what people actually notice and how often they succeed. Say which kind of
evidence a claim about user behavior rests on.

For each meaningful issue, name the task and page area, what you saw, why it
matters to the user, and the proposed change. For example, if members need their
balance before deciding whether to pay, and the narrow layout puts the amount
below a promotion, move the amount and due date above the promotion.

## Worked review examples

The cases below are illustrative. In a real report, replace them with observed
page details and project evidence. Use the lenses to explain a problem, rather
than writing a separate finding for every lens that notices it.

### Decision page: compare service plans

Suppose a plan comparison separates each price from its included limits and puts
important exclusions inside optional detail. The user's task is to compare the
cost of the plans that meet their needs. Describe the missing comparison context
as one finding. Recommend grouping price, limits, and exclusions for each plan,
with secondary explanations available nearby. Preserve any project-required
pricing notices. Do not claim users chose the wrong plan without user evidence.

### Task page: invite a colleague

Suppose the screen gives equal emphasis to inviting one person and importing a
whole department, although the documented entry is a single-colleague request.
Explain how the competing action obscures the expected next step. Recommend
making the single invitation primary and giving bulk import a clearly separate
entry. If evidence instead shows bulk import is the main task for this audience,
that would change the emphasis recommendation.

### Detail page: decide what to do about an order

Suppose a narrow layout puts a long promotion ahead of the order's current state
and available next action. Explain which information is displaced and why it is
needed for the decision. Recommend a shared detail-page ordering rule that keeps
current state and relevant actions together before promotions. Treat clipping as
an observed layout issue; any prediction about time or success remains a
hypothesis until research supports it.

## Sources

- [Nielsen Norman Group on visual hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) and [its research on scanning patterns](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) inform the attention and layout lenses.
- [U.S. Web Design System design principles](https://designsystem.digital.gov/design-principles/) connect design decisions to user needs.
