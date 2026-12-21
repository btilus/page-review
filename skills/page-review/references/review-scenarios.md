# Review prompts for common page features

Use a prompt when the page has the matching feature. Each prompt is a design
question to answer from the page, its realistic states, and the pages around it.
These are not functional tests. Report a finding once, under the section of the
report it best explains.

| When the page has | Ask |
| --- | --- |
| A total, count, date, or status people act on | What does this value actually mean: which records, which period, which rule? Does the label tell the user enough to act correctly? Look for a nearby concept that sounds the same and means something different, such as an annual assessment versus the installment due today, or two counts of "projects" with different rules. |
| An entry from a reminder, invitation, shared link, or bookmark | Where does the user expect to land, and does the destination continue the task they started? If signing in or choosing a context comes in between, does the design keep the user's intended task in view? |
| A long list people sort, filter, or work through | Can the user reach the item they need and act on it without losing their place? Do controls stay near the content they affect? Does each item tell the user enough to choose it? |
| Actions, links, and read-only values that look alike | Before hovering or clicking, can the user tell what navigates, what changes something, what opens detail, and what only displays a value? |
| A layout that changes across widths | At narrow, middle, and wide widths, does the user still see the most important information and action first? Does secondary content push primary content out of view? |
| A redesign that replaces an accepted page | Where did each required section, action, and link from the accepted version go? Was anything dropped without a recorded decision? |
