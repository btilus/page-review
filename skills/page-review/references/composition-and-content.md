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

Use content you can see on the live page as the example wherever possible, and
name it in the finding.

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

## Sources

- [Brad Frost's Atomic Design methodology](https://atomicdesign.bradfrost.com/chapter-2/) defines the levels and uses representative content and variations to test the composition.
- Use any available project component library, screen specification, content
  guidance, or interface checklist to locate documented limits, variants, and
  edge cases. If those records are unavailable, label inferred rules and proposed
  limits; do not present them as project requirements.
