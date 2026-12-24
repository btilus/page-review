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

## Decide when a task needs its own space

Keep a task on the page while the surrounding information helps the user do it. Give it
a dedicated view or page when that information gets in the way. Consider one when any of
these is true:

- **More to see.** The task needs information the page doesn't show, such as several
  years, two records, or two versions side by side.
- **Connected changes.** The changes affect each other, so the user would review them
  together before saving.
- **Wider effects.** The task changes more than the item on the page, such as standing,
  money, or another person's record.

The number of fields doesn't decide it. A long form can stay on the page, and a
one-click status change can need a guided step. When a task moves out, check that the
user keeps the context they still need and has a clear way back. Check too that an expert
can settle a case the design didn't plan for, with a warning and a record of the reason.

## Break a full page into named sections

When a page holds several distinct topics, compare a visible in-page menu of sections
with a stack of cards that expand. Sections often suit a page people return to for
different reasons, because each one has room to show its content in full.

- Do the section names match what people come looking for? Test each with an errand.
- Is what people need on every visit visible outside the menu or in the first section?
- Does a problem in a closed section show without opening it?
- Does each section use the number of columns its content needs, rather than one fixed
  layout?
- On a narrow screen, does the menu stay visible and show that more sections exist?
- Does every menu item behave the same way? Each one should open a section. An item that
  leaves the page breaks that expectation, even with an icon. Recommend a section that
  answers the common question, with a button to the other page.

Keep a short page whole, and keep content together when people compare it. An expandable
area still suits a small amount of optional detail.

## Put things at the level they belong to

Place information, problems, conversations, and actions with whatever they apply to: the
whole record, one section, or one item. Ask: "If I switch sections, should this still be
here?"

- Applying everywhere isn't enough to earn space above the sections. It must also be
  needed often, or be costly to miss.
- Prefer a short signal at the top with the detail below, such as the most urgent problem
  and a count that opens the full list.
- Keep a conversation attached to the item it is about, and check that people can reach
  it without losing their place.
- Check how much height the shared area takes on a narrow screen.

## Lead with the work people do most

Name the most prominent action, then ask whether it is the one people use most here. Look
for evidence, such as usage data, support requests, or what the people who do the work
say. If there is none, say that the main action is an assumption. An action that applies
everywhere but is seldom used can sit in a menu.

## Share a screen across roles, or separate it

Share the screen when people work on the same thing. Hide it when they have no job there.

- **Same record, different authority.** Use one screen, with abilities set by permission.
- **Needs to know, but can't change it.** Show it read-only, with a way to hand it off.
- **No job there.** Leave it out of the navigation, such as organization settings.
- **Different job on the same data.** Use a separate screen.

Review the screen as each role. A shared screen has failed if one role's version feels
like a copy with buttons missing, or if someone can see a problem but has no next step.
If most of the screen changes by role, recommend separate screens. Hiding a control is not
access control: note that the server must enforce permissions, and don't claim that it
does from the page alone.

## Check what each control changes

For each control, name what it changes: the whole page, one section, or the
content inside a section. Then check that its position and appearance show that
reach.

- Do controls with different reach look like equals? A section switcher and a
  filter in matching dropdowns, side by side, hide which one contains the other.
- Is navigation above the content it switches, and is a filter beside the content
  it narrows?
- Can the user see the names of the other sections, at every width? A dropdown that
  shows only the current section doesn't tell a newcomer what else is there.

Test it with a concrete errand for each hidden destination: "I came here looking for
Notes. Where would I look?" A label can clarify a control, but it doesn't reveal the
options inside.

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

## Review problems, consequences, and removal

Judge these from the design and the states available. Do not carry out the change
to see what happens.

**Fixing a problem.** When the page shows a problem this user can resolve, look for
a clear next step beside it. Compare resolving it in place with sending the user
elsewhere. While the user works, check that the context and tools the task needs
stay available, and that the design shows what changed and what is still open.
A separate workspace fits when the fix needs substantial evidence or different
permissions. In that case, look for a route back.

**Related consequences.** When one change raises questions about something else,
look for a prompt at the point of decision. The design should name what will
change, what will stay the same, and what the user still needs to decide. Prefer
an explicit choice, with a way to defer when that is safe, over a silent change.
Limit prompts to consequences that matter for this decision. When a change would leave
something costly running, such as a scheduled charge, ask for a decision about it in the
same step. A sentence telling the user to deal with it separately is easy to miss.

**Labels and destinations.** Compare each button's words with the title and main action of
what it opens. A button that says "Review" and opens a form for ending something puts
people in the wrong task. Use the same verb in both places.

**Agreement across the page.** Look for two parts of the page that tell different stories
about the same thing, such as a warning beside a card that shows the same item as routine.

**Related records.** When the page names a person, company, or item that has its own page,
check that the user can open it and come back.

**Ending or deleting.** Check whether the design separates something that is no
longer current from something entered by mistake. Ending or archiving can keep
useful history, while deletion suits an error or a required erasure. Labels should
make the difference and the effect clear. Follow the project's retention and
privacy requirements where they apply.

## Worked placement decisions

These cases illustrate the comparison, rather than prescribe a pattern for every
product. State the user's task and the evidence behind the recommended placement.

### Compare plans: visible sections rather than tabs

If people need to compare several plans at once, placing each plan in a different
tab hides the comparison. Recommend a visible comparison with consistent labels,
including a narrow-screen treatment that preserves the relationships. Tabs can
still fit independent settings views when users work in one view at a time.
The presence of several categories does not settle the choice by itself.

### Switch sections on a phone: visible tabs rather than a dropdown

Suppose a customer record shows six section tabs on a wide screen. On a phone they
become a dropdown reading "Timeline," beside a matching dropdown reading "Recent"
that only filters the timeline. Someone looking for Notes sees neither the word nor a
hint that sections exist. Recommend a tab strip that scrolls sideways and visibly
continues past the edge, with the filter moved beside the timeline's heading. Name
which sections start off screen, and check that the most needed ones do not.

### Edit a record: one view rather than a button on every card

Suppose a customer record has five cards, each with its own edit button. A customer who
moves also gives a new phone number and asks for mail instead of email. That takes two
separate edits on two cards. Recommend one edit view for the details that change together,
saved once, with the name and any call notes still visible. Keep a quick fix for a single
wrong value if that is common. Move closing the account to a guided step, because it
affects billing and access.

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

### Resolve a delivery problem: in place or in another workspace

Suppose a customer record shows a returned parcel, and the only action opens a
general issues page. If staff can confirm the address with details already on the
record, recommend a short review beside the problem that keeps the phone number and
order in view and then shows the result. If the fix needs carrier evidence and a
claims form, a dedicated workspace may fit better. Name the return path either way.

### End a relationship: ask about what it affects

Suppose staff can remove a company's main contact, and that person also receives its
invoices. Recommend asking who should receive invoices next, with a way to decide
later when that is safe. State that the person's own record is kept. Offer
deletion separately for a contact added by mistake.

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
