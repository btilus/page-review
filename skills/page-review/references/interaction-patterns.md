# Baseline for choosing where page interactions belong

This guide offers a proposed baseline for reviewing interaction choices. Use the project's applicable
requirements and approved patterns to judge alignment. The sources below inform
the design recommendations and describe expected web interaction behavior.

Start with a visible section on the current page. Ask what users need to see
together, what they must be able to find directly, and whether the current task
should pause. Compare the cost of hiding content, breaking context, creating
another destination, or interrupting the task.

| Pattern | Use when | Reconsider when |
| --- | --- | --- |
| Dedicated page | A distinct intent benefits from an independent destination or sustained workspace. People can recognize when to enter and how to return. | Users need to compare the content with the original page or repeatedly move between them to finish the same task. |
| Visible section with a heading | People need the content for the main task, read sections in order, or compare them. A long page can use in-page links to help readers jump. | The details are optional for many people, and staying visible makes the main task harder to scan. |
| In-page tabs | People switch between clearly named, related views in the same context and can work with one at a time. The default view helps the expected user. | People need to compare or read across views, find required content that is easy to miss, or follow a sequence. If each item is a destination, use navigation links even if they look like tabs. |
| Expandable detail or accordion | People selectively reveal optional help or detail without leaving their place. Use a disclosure for one item and consider an accordion for a set of related items. Allow multiple sections to stay open when the task calls for comparison. | It conceals required instructions, errors, or actions needed to proceed. Consider visible headings or a clear summary when hiding content creates more work. |
| Modal dialog | A brief decision or action belongs to the current task and needs the rest of the page to pause, such as confirming an irreversible change. Give the user a clear way to resolve or cancel it. | The task involves research, prolonged or multi-step work, comparison with the underlying page, or independent return. Prefer a visible section, an available non-modal pattern, or a dedicated page as the task warrants. |

A logical page, its URL, and its visual treatment are distinct. A section or
selected tab can have a deep link. A row of links styled as tabs can navigate
between separate pages. Choose semantics and history behavior based on what the
controls do. A direct link alone is weak evidence for a separate page if linking
to a section or view satisfies the user's need.

## What to look for

- **Pages and linked views.** Do the title and context tell the user where they
  are? Does the destination continue the task the user came with?
- **Tabs.** Do the labels make the choices clear? Is the default view the one
  most users need? Do all labels stay visible on a narrow layout?
- **Expandable areas.** Does the label predict what's inside? Is anything the
  user needs for the main task hidden inside?
- **Modals.** Is the dialog brief and tied to the current task? Are the main
  action and the way out both clear, including on a narrow layout?

## Review state, disclosure, and return paths

Review only states you can observe or have been given. Distinguish an empty
collection, no filter matches, unavailable data, insufficient access, and loading.
An add-item action fits only when adding is possible for this role and would
resolve that state. Hiding the whole region may remove useful orientation or
recovery guidance.

For long content, compare a useful summary with an obvious route to the full
material. Keep information needed for the current decision in view. Where people
return to a filtered list or share a selected view, consider a stable destination
that preserves that context. Do not recommend exposing secrets or sensitive
filter values in a URL. Describe unobserved persistence as a proposed behavior.

A row needs a visible indication of its destination before hover. A larger link
area may help when the row has one destination; rows with selection, edit, and
remove controls need distinguishable actions rather than one ambiguous target.
If a dialog starts another substantial task, compare an in-place step, a
non-modal surface, or a dedicated workspace before adding another modal layer.
Keep cancellation and the original task's context clear.

## Worked placement decisions

These cases illustrate the comparison, rather than prescribe a pattern for every
product. State the user's task and the evidence behind the recommended placement.

### Compare plans: visible sections rather than tabs

If people need to compare several plans at once, placing each plan in a different
tab hides the comparison. Recommend a visible comparison with consistent labels,
including a narrow-screen treatment that preserves the relationships. Tabs can
still fit independent settings views when users work in one view at a time.
The presence of several categories does not settle the choice by itself.

### Explain a field: optional detail rather than another page

If a brief explanation helps some users choose an answer, a clearly labelled
expandable detail can keep help near the field without interrupting the task.
Keep information required to answer correctly visible. Use a dedicated help page
when the material is substantial or serves an independent reference task; retain
a clear route back to the original context.

### Confirm a change: brief dialog or sustained workspace

A short confirmation may fit a modal when the user already understands the object
and consequence. If deciding requires reading a history, comparing alternatives,
or completing a substantial form, recommend a visible region or dedicated page
with the needed context. A dedicated page should make entry and return clear.
Judge the design; do not perform the destructive action to see whether it works.

## Sources

- [GOV.UK guidance on researching user needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs)
  supports grounding page purpose in observed user needs and validating inferred needs.
- [GOV.UK tabs](https://design-system.service.gov.uk/components/tabs/),
  [accordion](https://design-system.service.gov.uk/components/accordion/),
  and [details](https://design-system.service.gov.uk/components/details/) compare
  patterns that hide content with visible headings and in-page links.
- [USWDS in-page navigation](https://designsystem.digital.gov/components/in-page-navigation/)
  and [modal guidance](https://designsystem.digital.gov/components/modal/) cover
  navigating long pages and the cost of interrupting a task.
- The W3C WAI-ARIA Authoring Practices describe expected semantics and keyboard
  behavior for [tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/),
  [disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/),
  [accordions](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/),
  and [modal dialog patterns](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).
  Use the project's applicable accessibility target for conformance findings.
- [Nielsen Norman Group on progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/)
  explains how to defer secondary options while keeping frequent tasks and the
  path to additional detail discoverable.
