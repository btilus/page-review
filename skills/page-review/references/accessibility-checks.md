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
| Labels and headings | Read the visible headings, link text, and button labels in order. Check that each one makes sense out of context, that repeated labels such as "View" or "Projects updated" can be told apart, and that the heading structure matches the visual hierarchy. |
| Target size | Check that touch targets on narrow layouts are large enough or well spaced. The AA minimum is **24 by 24 CSS px**, or equivalent spacing. [WCAG 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) |

Report only problems in the report, each with the element, the measured value,
the threshold, and its effect on the user. Put passing measurements and the
methods used in the research notes.
