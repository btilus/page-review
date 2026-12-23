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
| Repeated explanatory copy or decorative emphasis | What can be shortened or given less emphasis without losing a required instruction, a meaningful exception, or context the user needs? Use the composition guide's wording and decoration prompts. |
| Loading, empty, or changing states | Does the observed design distinguish the reason content is absent, keep important controls stable, and offer an action appropriate to the user's permissions? Record states you could not see. |
| A dialog that launches another task | Can the user complete the second task and return without losing context? Compare an in-place step or another workspace before recommending an additional modal layer. |
| A redesign that replaces an accepted page | Where did each required section, action, and link from the accepted version go? Was anything dropped without a recorded decision? |

## Turn a prompt into a recommendation

Choose only the prompts that match the page. For each, connect the user's intent,
what the design communicates, the resulting ambiguity or obstruction, and a
specific proposed change. The following cases are illustrative, not page evidence.

### A count whose label does not explain its scope

Suppose a dashboard shows "Projects: 12" while the linked workspace contains
active and archived projects. The design question is whether the label tells the
user which group the summary represents. Recommend a label such as "Active
projects" only when project evidence supports that meaning, along with a clear
destination for that group. Do not reconcile the records or declare the total
incorrect as part of this review.

### An invitation that loses the intended destination

Suppose the visible invitation flow leads to a generic workspace home, leaving the
recipient to find the item they were invited to review. Recommend preserving the
item's identity and next action through the sign-in or workspace-choice screens.
Inspect the available screens and journey, without submitting an invitation or
claiming the authentication logic was tested. Put inaccessible steps in the
research notes and mention them in the report only if they could change a conclusion.

### A list that becomes harder to work through

Suppose a long approval list separates filters from the rows and repeats a vague
"Open" action with no visible item context. Explain which decision the reader is
trying to make. Recommend keeping relevant filters near the list and making each
row's status and destination distinguishable. Describe sorting or return-position
behavior as a design recommendation unless it was observed; do not claim it
works from source inspection alone.
