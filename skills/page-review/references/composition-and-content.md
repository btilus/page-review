# Composition and content review

Start with the rendered page and its observed states. Trace down through its layout,
regions, component groups, and individual controls or display elements. Use the
project's component library and terminology where available. Use the five Atomic
Design levels as a fallback and cross-reference the project's equivalent levels.
A page may use a control directly, and a component can be shared across several
pages. Record a logical grouping as inferred when its actual component boundary
is unavailable.

| Level | Review unit | Example check |
| --- | --- | --- |
| Page | A specific screen with representative content, role, and state | Can the member understand the current balance and decide whether to pay? |
| Template | Layout of shared shell, slots, and content regions | Does the narrow layout keep the balance and relevant action ahead of secondary content? |
| Organism | A substantial functional region | Does the itemized statement keep its summary, grouping, and controls usable with a long list? |
| Molecule | A small group serving one job | Does an amount-and-due-date group still express the relationship when either value wraps? |
| Atom | An individual control or display element | Does the status label explain what the color means? Does a longer button label preserve the control's meaning and ease of access? |

Record applicable typography, color, and spacing tokens as properties of the
elements or their composition. Use a pointer to the registered component and
variant when known.

## Check contribution and visual priority

For each element in scope, identify its parent or location, what it contributes,
and which user purpose, requirement, or supporting job it serves. Useful
contributions include information, orientation, navigation, an action, feedback,
accessibility, and required notices. Spacing and other visual treatments can
contribute by making relationships or priorities clearer. Group repeated instances
with the same job, while inspecting materially different content and states.

Compare the current contribution with the job the element should serve. Ask
what the user should be able to learn or do at that moment. A clear link works
when the destination supplies essential evidence, permissions, or a longer
workflow. Consider a direct action when the element already gives the user the
information needed to decide, and the action's scope, consequence, and recovery
are clear. Check that the action is authorized for that role. An attention item
should make its next step clear even if the user must leave the page to take it.

Compare the element's actual visual emphasis and position with the importance and
timing of its contribution to the task. Check scale, order, proximity, and
contrast in the rendered page. Flag missing, redundant, or disproportionate
elements. Recommend whether to keep, rework, combine, move, reduce emphasis, or
remove. For an uncertain contribution, identify the evidence needed before
recommending removal.

Recommend the level where a fix belongs. Start by asking what rule let the
problem happen: one overlong item usually means the component has no structure
or length limit for any item. Fix only the content when it is a true one-off. Layout that puts secondary material first across similar pages may
belong to the template. A shared component change needs a check in representative
consuming layouts.

## Check wording and competing decoration

Use these prompts where the page contains the relevant content. Tie a proposed
removal to the user's task; minimal appearance alone is not sufficient evidence.

| Review area | Look for | Preserve or qualify |
| --- | --- | --- |
| Copy and labels | Repeated explanations, internal vocabulary, vague action names, and different terms for the same concept. Propose familiar, literal wording and specific action labels. | Required instructions, consequences, notices, and distinctions between concepts. Repetition can help in a long form or persistent summary. |
| Form guidance | A label followed by text that only repeats it. Separate the field's name from useful format or eligibility guidance. | Instructions needed to answer correctly. Optional explanation may use clearly labelled detail; essential help should not depend on hover. |
| Visual emphasis | Routine badges, repeated metrics, icons, dividers, or decorative treatments competing with the decision. | Orientation, audit context, comparison, brand identity, and exceptions the user needs to distinguish. An informational element can be useful without a direct action. |
| Emphasis across the page | So much bold, large, or accent-colored text that the most important item no longer stands out, or text sizes too close together to show levels. Look at the page as a whole as well as each element. Propose a small set of levels and say what each is for. | Counts of weights and sizes are supporting evidence, not a pass or fail threshold. A dense comparison may need uniform text. Use the project's type scale when one exists. |
| Repeated controls | The same worded control on every section, or several controls that open the same content. Consider a familiar icon in a consistent position with an accessible name, and one control per destination. | Keep words for unfamiliar, specific, or consequential actions. An icon still needs an adequate target and a name that says what it affects. |
| Information the user may not have | Required fields that ask for an exact date, reason, or contact the user may not know. Consider an optional field, an explicit "unknown" choice, or a follow-up. | Information that is truly required to act safely or legally. Show what stays incomplete, and do not fill the gap with a guess. |
| Action priority | Several equally prominent actions competing within one task. | Independent tasks can each need an action. Recommend priority for the actual task rather than counting filled buttons across the whole screen. |

Judge borders, chart marks, logos, typefaces, and decorative treatments against
applicable project guidance and their contribution. A practitioner's preferred
style is not an accessibility requirement or a reason to replace an accepted
component. Reuse an appropriate shared component, and identify sibling uses
that a change would affect.

## Check spacing, borders, and alignment

Look at how content, padding, borders, and margins work together. A useful
question is whether the user could still tell what belongs together if every
border were removed.

- **Grouping.** Is the gap inside a group clearly smaller than the gap between
  groups? Does space generally grow from label and value, to fields, to the
  container's padding, to the gap between containers?
- **Separation.** Is each divider, border, or tinted box needed, or would space
  do the job? Look for boxes inside boxes and separators that repeat each other.
- **Room inside edges.** Does anything touch or crowd an edge, including when text
  wraps? Check inside controls as well as cards. The text, icon, or arrow at each
  end of a button, field, or dropdown needs balanced room.
- **Alignment.** Do titles, values, dividers, and actions share consistent left
  and right lines across similar containers?
- **Consistency.** Do similar containers use the same spacing at each width? When
  source is available, look for a parent and child both adding the same gap.

When source is available, prefer relative units for text and spacing drawn from a
small fixed scale, with pixels for fine lines. Treat the unit as a likely cause to
name in a finding, and the visible effect as the finding itself.

Judge the rendered pixels. Declared padding can be equal while the result looks
uneven, because browsers draw some parts themselves, such as the arrow on a dropdown.
Zoom in on at least one of each control type at each width reviewed. Compare
values with the project's spacing scale when one exists. Dense tables and
deliberate groupings can justify tighter spacing, so report spacing when it
confuses the grouping, crowds content, or looks inconsistent.

## Check long forms and recorded choices

- **Length.** Does fixing one value mean working through a long form? Offer a short edit
  for one group, and keep the full form for changes made together.
- **Saving.** On a phone, can the user reach Save without scrolling past every field?
- **Fixed choices.** Is a status, permission, or consent a set of choices rather than free
  text? People type the same answer in different ways, and a record of consent needs one
  clear meaning. Include a choice for "not recorded."

## Check how the page uses a large screen

Look at the page on a large screen as well as a typical one, such as 1,920 and 2,560
pixels wide. Ask: "Would more width save this person scrolling, clicking, or remembering
something?"

- **Reading, notes, and simple forms.** A capped width is usually right, because long
  lines are harder to read.
- **Lists and tables with many columns.** Allow the width the columns need.
- **Comparing or troubleshooting.** Recommend showing related information side by side.

Unused space is not a problem by itself. Recommend using it only when it helps the work.
Extra width should show more, not stretch what is there: a label and its value that drift
apart are easier to misread. The page must still work at a typical width.

## Check how the design holds up with realistic content

For each element, consider the content it really receives. Use the live page,
representative data, and the project's screen specifications. This is a design
judgment about how the layout copes. It is not a test of the feature. Look for:

- Long content. A long title, note, or label in a narrow layout. Does it crowd
  out more important content or push the next action out of view? Should the
  element show a summary and leave the full text elsewhere?
- List length. Empty, one item, typical, and long. Does the design still tell
  the user what matters and how to reach the rest?
- Zero, missing, and exceptional content. Does the design tell the user the
  difference between "nothing to do" and "nothing known"? Does an exception
  stand out from routine content?
- Changing states. In the states available for review, do loading regions,
  selection styles, or revealed controls displace text or actions? Recommend
  reserved space or a stable component structure when movement obscures the task.
  Record unseen transitions as unknown; this review does not measure layout-shift
  performance or test asynchronous behavior.

Use content you can see on the live page as the example wherever possible, and
name it in the finding.

### Review a set of realistic records

A page that shows one record at a time, such as a profile, account, or order,
can look finished with one convenient example. Compare how the whole page holds
up across the records it will really show:

- **Fullest.** Every field and list populated, with several exceptions at once.
  Does the page still show what matters first, or do long regions bury it?
- **Typical.** The amount of information most records have.
- **Emptiest.** Little beyond a name. Does the page still help, or is it mostly
  empty headings?
- **Different kind.** A record the page also serves with other needs, such as a
  business on a page designed for people. Do labels and regions still apply?

Use representative or clearly fictional records. Base "typical" on project data
when it is available, and label it as assumed when it is not. Record any variation
you could not see. Recommend limits, ordering, and rules for hiding regions that
work across the set.

## Worked examples at different layers

These illustrative cases show how to locate the rule that owns a finding. Use the
real component boundaries when they are available; otherwise label the boundary
as inferred.

### Template: primary information follows secondary content

Suppose several narrow detail pages place promotional or help regions ahead of
the page's main status and next action. Recommend changing the template's region
order. Use one observed page as the concrete example, and name the representative
consuming pages to inspect during implementation. Moving one content item would
leave the shared ordering problem intact.

### Component group: list rows lose their action

Suppose a long document title pushes the row's status and action outside a narrow
viewport. Recommend a row structure that gives the title room to wrap while
keeping status and action visible and associated with the same document. Specify
what remains available when the title is shortened. Renaming that one document
would not address other realistic titles.

### Element group: an amount loses its meaning

Suppose an amount, due date, and period label separate when the layout wraps. The
amount may remain legible while the relationship becomes unclear. Recommend a
grouping and wrapping rule that keeps the amount's label and period with it.
Record the relevant type and spacing properties in the research notes. If the
shared component already supports that grouping and only one page omits it, put
the fix in that page's use of the component.

### Whole page: emphasis stops showing priority

Suppose an account page sets headings, field values, links, and every history
entry in similar heavy text, and the overdue amount uses the same treatment.
Recommend a page-wide rule that reserves the strongest treatment for the facts
the user needs first and sets routine values in regular text. Making the overdue
amount heavier still would leave the competition in place.

### Whole record: a layout that only suits one example

Suppose a supplier profile looks balanced with two contacts and one open issue.
With fifteen contacts and six issues, the payment status moves far below the
first view. Recommend a limit for each summarized list, a clear route to the
rest, and an order that keeps payment status near the top. Shortening that one
supplier's list would not help the next one.

### Control: a dropdown arrow crowds its border

Suppose a filter dropdown has 15px of room before its text and 4px after its arrow,
although its declared padding is equal on both sides. The control looks unfinished
and the arrow reads as cut off. Recommend a shared dropdown rule that balances
the rendered space at both ends, and name the other dropdowns it affects. Adding
padding to that one filter may not move an arrow the browser draws.

### Form guidance: remove repetition while retaining the rule

Suppose a supplier form repeats its field names in helper sentences, while the required
country prefix for a tax identifier is also shown below the field. Remove the
redundant sentences, retain the prefix instruction near the identifier, and name
the shared field guidance rule. Hiding every helper sentence in optional detail would
hide information needed to complete the task.

### Status: distinguish noise from operational context

Suppose every row has a bright routine-state badge, while a stale reading has
no visible age. Reduce routine emphasis and make the stale state distinguishable.
Retain the reading's timestamp when operators use it to judge whether the value
is current. Do not remove it solely because it is not clickable.

## Sources

- [Brad Frost's Atomic Design methodology](https://atomicdesign.bradfrost.com/chapter-2/) defines the levels and uses representative content and variations to test the composition.
- Use any available project component library, screen specification, content
  guidance, or interface checklist to locate documented limits, variants, and
  edge cases. If those records are unavailable, label inferred rules and proposed
  limits; do not present them as project requirements.
- [GOV.UK button guidance](https://design-system.service.gov.uk/components/button/)
  supports descriptive action labels and clear primary-action emphasis.
- [GOV.UK text input guidance](https://design-system.service.gov.uk/components/text-input/)
  distinguishes labels from useful short hints.
- [web.dev on layout shifts](https://web.dev/articles/cls) explains why
  reserving space can keep content and controls from moving unexpectedly.
- [UI review prompts from @gwevans6](https://x.com/gwevans6/status/2135441238375489556),
  published December 22, 2026, are practitioner input for these questions.
  The post's account of its own session analysis is not independently verified
  user research. Apply supported principles in context rather than treating its
  stylistic restrictions as universal rules.
