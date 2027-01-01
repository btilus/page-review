---
name: page-review
description: Review a specific website or application page, screen, or prototype for its purpose, its role in the user's journey, and the quality of its UX and UI. Use when asked whether a page is doing the right job, whether to keep, split, consolidate, or remove it, how well its design serves its users, or whether to use a page, tab, expandable section, or modal. Skip implementation-only requests and functional testing or QA.
---

# Page Review

Review the requested page as a product designer and strategist would. Question its rationale, its strategy, and how well its UX and UI carry them out. Accept a URL, route, design preview, screenshot, or source reference. Identify the project from the request or workspace. Use available authorized access. Find the project's decisions, requirements, design records, and prior approved versions, and check that they apply to this page, audience, and state.

**This is not testing or QA.** Do not verify that features work, reconcile counts against their destinations, test saves or error handling, or run keyboard or screen reader tests. Look at the page, its realistic states and widths, and the pages around it so you can judge the experience. Following a link to see where the user lands is part of judging the journey. Confirming that the link or its data is correct is not. Open menus, forms, and guided steps to read what they ask and what they say will happen, because many of the costliest problems are inside them. Stop before anything that saves, sends, or charges, unless you know the page is a prototype with no real data. If you happen to notice a defect, mention it briefly as outside the scope of the review and keep going.

Keep the review read-only and propose changes in the report. Use project context when you have it. When the page and the project context disagree, say so. Either one could be wrong, or the two could describe different conditions. When context is thin, still classify the page, and say plainly how much rests on project records, on what you saw, and on assumption.

When a page varies by role, record, state, and width, do not try every combination. Start with the most common role and a typical record at a phone and a desktop width. Then change one thing at a time: the fullest and emptiest records, each other role, and the states where a mistake costs most, such as a closed account or a failed payment. List what you skipped in the research notes.

## Establish the page's job

Begin with what the user should be able to know, decide, or do at this point in the product journey. Use the [page role and related workspaces](references/journey-and-coverage.md) guide to set the breadth of the review. Draft the intended job before you inventory the current page, so the existing interface doesn't define the whole review. For a dashboard or home page, look across the workspaces it summarizes, including important signals it doesn't currently surface.

Map each distinct user outcome with the project's own names where they exist:

- **User story.** Who needs to understand, decide, or accomplish what, and why? Include an observable sign of success.
- **Capability.** What the application lets the user do in support of the story, named independently of where it appears.
- **Role and permission.** Who can see it and who can act, where that shapes the design.
- **Business rule.** A condition that changes what the user should see or be able to do.
- **Page and component.** Where the user sees or acts on it now, and where it should live.

A story can depend on several capabilities, and one capability can serve several stories. Label each classification as documented, observed, or assumed. Reconstructed stories are hypotheses until project evidence supports them.

## Decide whether the page earns its place

Use the stories and their success conditions to identify the purposes the page serves. Count user outcomes. A control, section, or required system step may support a purpose without being one.

- **No supported purpose.** Recommend retiring the page or moving its useful material to an existing home. Name what to account for before removal, such as navigation and incoming links.
- **One purpose.** Compare the page with its most natural existing home. Keep it when its own space, entry point, or return path helps the user.
- **Several purposes.** Compare keeping them together with splitting them. Keep them together when users need the same context, compare information, or move between them in one task. Consider a separate page when users arrive with a distinct intent or need a substantial workspace.

When an uncertain classification could change this decision, choose the interpretation the evidence best supports, recommend on that basis, and say what evidence would change the recommendation. Put the competing interpretation in the research notes.

## Compare what the page does with what it should do

For each purpose, state the intended outcome from the brief, user research, requirements, or accepted stories and rules. Compare it with what the page offers the same role in the same state. Identify what is missing, what is present without a clear purpose, what deserves more or less prominence, and what belongs elsewhere. When sources disagree with each other or with the page, show both and say what would resolve it.

## Review how well the page serves each purpose

For each purpose you recommend keeping, walk the user's task from their expected entry to the decision or action that should follow. Use the [purpose review lenses](references/purpose-review-lenses.md) to find design choices that help or get in the way. Use the [review prompts](references/review-scenarios.md) when the page has a matching feature, such as a total people act on or a list people work through.

## Review composition, elements, and content

Use the [composition and content review](references/composition-and-content.md) to break the page into its template, regions, component groups, and elements. For each element, ask what it offers now and what the user should be able to do there. Decide whether it needs better information, a clearer link, a direct action on the page, or removal. Then judge its visual priority, the balance of emphasis across the whole page, and how it holds up with realistic content. When the page shows one record at a time, compare a set of realistic records rather than one convenient example. Recommend the change at the layer that owns it. A problem found in one piece of content usually exposes a missing rule in the component or template that displays it, such as its structure, length limit, source field, or overflow behavior. Fix the rule and use the content as the example.

## Check what people see first

For each mobile state reviewed, record the following four judgments in the research notes. Use **pass**, **finding** or **unverified** for each, with a reason and a reference to the evidence. Mark an inapplicable check as such and explain why. A missing capture or an unrepresentative sample cannot support a pass. Report visible problems even when other evidence is missing.

1. **Priority today.** Name the person, their immediate need and the one action or fact that should stand out. Consider deadlines, seasonal work and what changes for a returning user. Compare the intended priority with what actually draws attention first. A visible link alone does not establish prominence.
2. **First screen.** Capture the entire initial viewport at the observed width and height with fixed navigation in place. Record the first usable action and the first useful record visible without scrolling. Flag routine guidance that pushes the user's work out of sight. With supplied images, use only what the frame establishes.
3. **Repeated emphasis.** Inspect at least two adjacent, realistically long records together in context. Compare headings, repeated text and the primary action. Record computed weights when available. Label visual estimates as such. Flag repeated emphasis that competes with the decision even when every component follows its style guide. Equal weights alone do not prove a problem.
4. **Meaning in context.** Read each sampled record together with its labels, values, dates and units. Include contrasting defaults and deliberate choices when available. Flag visible conflicts such as “once a week” beside “Daily”. Describe the ambiguity and leave verification of stored data to a separate engineering check.

When reviewing a revision, repeat the affected checks with the same role, records, timing and viewport. Keep matched captures and record any differences that limit comparison. Carry unresolved findings and material gaps into the report. Keep passing checks in the notes.

## Review accessibility as design quality

Use the [accessibility design checks](references/accessibility-checks.md). Cover contrast, type size, meaning carried by color alone, labels and headings, and target size, judged from the rendered page and its design values. Keyboard and screen reader testing are outside this review.

## Review interaction patterns and standards fit

Use the [interaction pattern baseline](references/interaction-patterns.md) for each placement choice, such as page, tab, expandable section, or modal. Compare the current pattern with the simplest one that serves the task.

Use the project's available design standards, such as navigation and screen specifications, a component library, content guidance, and an accessibility target. Check that each applies to the page and audience being reviewed. If no project standard is available, use the public sources in these guides as proposed review guidance and state the evidence limits. Label departures from documented project requirements separately from recommendations based on this skill's proposed baseline.

## Settle conflicts between recommendations

Sort the project's standards into principles, guardrails, and rules before weighing them. Projects use different names, so use the project's own and note the match.

- **Principles / Values.** What the product should be like. Using one takes judgment, and one can give way to another.
- **Guardrails / Invariants.** Firm limits that protect a principle and hold in every case. Report a design that breaks one as a failure, however well it does elsewhere. If a guardrail blocks something people need, recommend reconsidering the guardrail itself. Do not design around it.
- **Rules.** Specific decisions you can check with a yes or no. The organization decides **business rules**, such as when a payment is late. The product team decides **design rules**, such as every menu item opening a section. Neither can break a guardrail.

The [shared principles, guardrails, and rules](references/shared-standards.md) list the ones that apply to most applications. Use the project's own standards first. Fill gaps from the shared list, and label those as this skill's baseline rather than project requirements. If a guardrail seems to be missing from both, propose it and label it as a proposal.

Name the principle behind each rule you apply or recommend. If a rule serves no principle, question whether it is needed. Do not change a business rule through a design recommendation. Raise it as a question for the organization.

When two principles pull in different directions, use this order. The higher level wins.

1. **Keep it true.** Meaning is clear, amounts can be explained, and history is kept.
2. **Don't let people miss something.** Problems and related consequences are visible.
3. **Help them finish the job.** The most common work is easiest, and unusual cases can still be settled.
4. **Make it easy to find and read.** Emphasis, brevity, sections, and layout.

Within a level, favor whatever helps the most common work. Follow the lower goal as far as the higher one allows. For example, repeat a short warning on every section even though the details have one home. Security, legal, and accessibility requirements are not part of this trade-off, and a project's own documented priorities replace this order. When a conflict shapes a recommendation, say which goal won and what it cost.

When a review adds or applies a new principle, check whether it changes an earlier one, and recommend rewording the earlier one rather than leaving both to disagree.

## Write two outputs

### The report, written for the person who asked

The report is for a person who wants insight and a punch list. An agent that needs the evidence will read the research notes. Write it as a narrative in plain language, with unnumbered headings and a single column. Use a table only for short values that gain meaning side by side.

Leave out build numbers, version numbers, revision IDs, source file paths, line numbers, and step-by-step descriptions of how you worked. Don't describe checks that passed. Mention something that works well only when it shapes a recommendation, such as a pattern to keep or extend. Don't state the obvious. Every paragraph should carry a finding, a judgment, or a recommendation.

Use these sections in this order:

- **What I reviewed.** One short paragraph to give the reader confidence that nothing important was missed: the page and its role, the user and state you reviewed, the related pages and workspaces you looked across, the widths you viewed, the project records you relied on, and anything you could not see that might change a conclusion. Link the research notes here.
- **Classification.** One short subheading per purpose, with one or two sentences: the user story, what the page offers for it, and whether it is documented, observed, or assumed. Name an assumption only when it could change a recommendation. Keep the derivation in the research notes.
- **Strategy.** Is the page doing the right job? Give the decision (keep, split, consolidate, or retire) and why. Say what is missing, what doesn't belong, and what deserves more or less prominence. Take a position. When a product decision is open, make it: recommend the answer, give the reason, and say what evidence would change it.
- **Execution.** How well does the page do that job? Give each finding a subheading that states the problem. Then explain in full what is wrong, where it is, why it is a problem, and its effect on the user. Include the specific example, wording, measurement, or comparison that makes the finding concrete. When the example is one piece of content, state the finding as the component or template behavior that allowed it, and use the content as the current case. Separate issues that need different fixes. Detail matters here: a general finding leaves the reader unsure whether the review caught the real problem.
- **Recommendations.** One numbered punch list, ordered by user impact. Each number is one change that can be made on its own. A shared rule that fixes several places counts as one change. For each, name the finding it fixes, the exact page, region, or element to change, and the proposed result, including concrete copy, placement, destination, or rule. Say what the change must preserve. Write each recommendation at the level of the fix: a component or template rule that handles every similar case, not a correction to one item. Fix a single piece of content only when it is genuinely a one-off. Label proposed copy and rules as proposals. Keep recommendation numbers stable when revising the same report.

The reader decides, and the report's job is to recommend. Never hand a question to someone else: no "the owner should decide", "confirm with", "to be settled", or "provisional". Where a question is open, give the recommended answer and what would change it. A business rule is the one exception: recommend an answer, and say that the organization decides it. Limits on what you could see belong in "What I reviewed" only when they could change a conclusion, and otherwise in the research notes.

Before delivery, reread the report as its reader. Each finding should say what is wrong, why, and what to do. Each recommendation should say what to change and where. Cut anything that describes your process, repeats a pass, states the obvious, or defers a decision.

### The research notes, written for an agent

Save the evidence beside the report as a research notes file. Include the environment, versions, sources and their applicability, the evidence label and source for each classification, measurements, the pages and states covered, links, and what remained unseen. When using suggested checks from an external source, record which apply, their project or source basis, and any contextual exceptions. Separate documented requirements, supported design recommendations, and stylistic preferences. Do not describe a practitioner's experience or a screenshot-based judgment as measured user research. The research notes can be as detailed as the evidence needs.
