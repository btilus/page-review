# Accessibility design checks

These checks review accessibility as part of design quality. They use the
rendered page and its design values. Keyboard, focus, and screen reader testing
are outside the page review.

Use the project's accessibility target when one is documented. Otherwise use
WCAG 2.2 AA as a proposed benchmark and label it as such.

| Check | What to look at |
| --- | --- |
| Text contrast | Measure the computed text color against its effective background. Account for transparency, overlays, and images. For WCAG AA, compare with **4.5:1** for ordinary text and **3:1** for large text (at least 18 pt regular or 14 pt bold). Check the computed size and weight before applying the large-text threshold. [WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) |
| Non-text contrast | Check control boundaries, state indicators, icons, and chart marks that carry meaning against adjacent colors. The AA minimum is **3:1**. [WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) |
| Color alone | Check that status, errors, warnings, and selection have a cue beyond color, such as text, an icon, or shape. [WCAG 1.4.1](https://www.w3.org/TR/WCAG22/#use-of-color) |
| Type size and readability | Record computed sizes for body text, metadata, and labels. Compare them with the project's type scale or minimum when one exists. WCAG sets no minimum pixel size, so report unusually small text as a readability concern unless a project requirement applies. Check line length and spacing on the widths reviewed. |
| Enlarged text | When you can change the browser's default text size, view the page at 200% as well as at the default. Look for text that stays small, gets cut off, or overlaps, and for spacing that squeezes the content on narrow layouts. Text sized in fixed pixels ignores that setting, although page zoom still enlarges it, so record which method you used. [WCAG 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) expects text to resize to 200% without losing content or function. Page zoom can meet it, so report text that ignores only the browser setting as a readability concern. |
| Labels and headings | Read the visible headings, link text, and button labels in order. Check that each one makes sense out of context, that repeated labels such as "View" or "Projects updated" can be told apart, and that the heading structure matches the visual hierarchy. |
| Field instructions and optional help | Is the information needed to answer available at the field, with optional detail clearly discoverable? Avoid deleting useful hints to shorten the page or making essential meaning hover-only. [WCAG 3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html) covers labels and instructions; [WCAG 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html) explains expectations for hover or focus content. These design prompts do not establish keyboard behavior or conformance without separate testing. |
| Target size | Check that touch targets on narrow layouts are large enough or well spaced. The AA minimum is **24 by 24 CSS px**, or equivalent spacing. [WCAG 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) |

Report only problems in the report, each with the element, the measured value,
the threshold, and its effect on the user. Put passing measurements and the
methods used in the research notes.

## Worked design findings

These measurements are hypothetical examples, not results from a reviewed page.
Use actual computed values and the applicable project target in a real review.
A design finding does not establish overall accessibility conformance.

### Ordinary text with insufficient contrast

Suppose a due-date label is 14 CSS px at regular weight and its measured effective
contrast is 3.2:1. Under the proposed WCAG AA benchmark, compare it with the 4.5:1
ordinary-text threshold, not the large-text threshold. Explain that the secondary
label is difficult to distinguish, and recommend a text/background token pairing
that meets the applicable threshold. Record the colors, transparency, size,
weight, and measurement method in the research notes.

### Status conveyed only by color

Suppose a booking list distinguishes confirmed and cancelled entries using only
green and red dots. Recommend visible status text or another unambiguous cue
alongside the color. Name which entries and decisions depend on that distinction.
A message shown only on hover would leave the meaning undisclosed in the initial view. Do not
claim that a screen reader announces the status unless it was separately tested.

### Small adjacent actions on a narrow screen

Suppose separate 18 by 18 CSS px edit and remove controls sit immediately beside
each other. Compare the observed target bounds and spacing with the applicable
target-size rule and its exceptions before reporting a failure. Recommend larger
or more separated targets where needed, preserving which item each action affects.
If the bounds or spacing cannot be measured from the available image, record the
measurement limit rather than inventing dimensions or a conformance result.
