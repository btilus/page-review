# Shared principles, guardrails, and rules

These standards apply to most applications. Use them as the starting point when a
project has none of its own, and to spot gaps when it does. A project's documented
standards come first. When you rely on one from this list, label it as this skill's
baseline rather than a project requirement.

Teams use different names for the same things, so each heading here pairs two common
ones.

| Name | What it is | Can it give way? |
| --- | --- | --- |
| **Principles / Values** | What the product should be like. Using one takes judgment. | Yes, to a principle at a higher level. |
| **Guardrails / Invariants** | Firm limits that protect a principle. | No. The team has to change the guardrail itself. |
| **Business rules** | How the organization works. | Yes. The organization can change them, within the guardrails. |
| **Design rules** | How the screens behave. | Yes. The product team can change them, within the guardrails. |

## Guardrails / Invariants

A design that breaks one of these fails, however well it does elsewhere.

| Guardrail | Principle it protects |
| --- | --- |
| Never charge or commit someone without their authorization. | Account for every amount |
| Never allocate more than was received, whether that is money, stock, or time. | Account for every amount |
| Never erase history silently. When privacy or law requires deletion, keep a record that it happened. | Keep the history |

Judge these from the design: whether the authorization step, the limit, or the history is
there. A page review doesn't prove that the system enforces them, so say so.

## Principles / Values

Each principle has a question to ask of the page. When two conflict, the higher level
wins, and the lower one still applies as far as it can.

### Level 1: keep it true

| Principle | Ask |
| --- | --- |
| Meaning is never ambiguous. | Could someone misread this? |
| Keep the history. | Can we explain how it got this way? |
| Account for every amount. | Could someone explain this number to the person it affects? |

### Level 2: don't let people miss something

| Principle | Ask |
| --- | --- |
| Important things find you. | In five seconds, is it clear what this is, where it stands, and what needs attention? |
| Prompt for related decisions, don't assume them. | Does the person know what else this affects? |

### Level 3: help them finish the job

| Principle | Ask |
| --- | --- |
| Serve the person, not the database. | Does everything here earn its place? |
| Design around the work people do most. | Is the most prominent action the one people use most? |
| If you can see it, there's a next step. | Can the person fix it here, open the right place, or hand it off, and get back? |
| Give each job its own space. | Can people do this job without unrelated things in the way? |
| Enter it once. | Does anyone have to do this twice, or wait for another system to catch up? |
| Don't demand what people don't know. | Can someone finish with only what they have? |
| Trust the expert when the case doesn't fit. | Can the right person still settle a case nobody planned for? |
| Design for real records. | Does it still work when the data is full, empty, or messy? |

### Level 4: make it easy to find and read

| Principle | Ask |
| --- | --- |
| Emphasis is scarce. | Does the most important thing stand out first? |
| Say it once, briefly. | Can anything go without losing meaning? |
| Summary first, detail in its own section. | Do people need this for most of their work? |
| Break a full page into named sections. | Can someone tell from the menu where to look? |
| Put things at the level they belong to. | If I switch sections, should this still be here? |
| Speak the user's language. | Would the people who use this say it this way? |
| Let the work set the width. | Would a wider screen save scrolling, clicking, or remembering? |

## Design rules

You can check each of these with a yes or no. They are defaults: a project can choose
differently, but look for the reason. The other guides explain how to apply them.

| Rule | Principle it serves |
| --- | --- |
| An amount says what it is for, which period it covers, and which fees it includes. | Account for every amount |
| A count matches the list it opens, or the page explains the difference. | Meaning is never ambiguous |
| Space inside a group is smaller than the space between groups. | Meaning is never ambiguous |
| Controls that do different jobs don't look the same. | Meaning is never ambiguous |
| A button's words match what it opens. | Meaning is never ambiguous |
| Parts of the page never disagree about the same thing. | Meaning is never ambiguous |
| A status, permission, or consent is a fixed choice, not free text. | Meaning is never ambiguous |
| Ending something is separate from deleting a mistake. | Keep the history |
| A saved change shows who made it and when. | Keep the history |
| A problem inside a closed section shows without opening it. | Important things find you |
| Before a change is saved, the page says what else it affects. | Prompt for related decisions, don't assume them |
| A change that would leave something costly running asks for a decision about it. | Prompt for related decisions, don't assume them |
| Actions that repeat across sections stay in the same place, even when one is missing. | Design around the work people do most |
| Coming back from another page returns the person to where they left. | If you can see it, there's a next step |
| A person who can't fix a problem can hand it to someone who can. | If you can see it, there's a next step |
| A field people may not be able to answer has a way to say so. | Don't demand what people don't know |
| Going outside the usual rules asks for a reason and records it. | Trust the expert when the case doesn't fit |
| A group of actions has at most one primary button. | Emphasis is scarce |
| A repeated control can be an icon, with an accessible name. Unfamiliar or consequential actions keep their words. | Say it once, briefly |
| Every menu item opens a section. A button leaves the page. | Break a full page into named sections |
| Section names stay visible at every width. | Break a full page into named sections |
| The page works on a phone and on a typical desktop, and uses a large screen when that helps the work. | Let the work set the width |

## Business rules

There is no shared list of these, because they belong to each organization. Collect the
ones that affect the page, such as when a payment counts as late, who can approve a
refund, or how long a record is kept. Name the principle each one serves. If the design
seems to need a different rule, raise it as a question for the organization.

## Keep the lists useful

- Classify a new standard in this order. If it must hold in every case, it is a guardrail.
  If you can check it with a yes or no, it is a rule. If it takes judgment, it is a
  principle.
- Every guardrail and rule names the principle it serves. Question one that can't.
- When you add a principle, check whether it changes an earlier one.
- Report only the standards that shaped a finding. The full list is a prompt, not a
  scorecard, unless the person asks for a score.
- Accessibility, security, and legal requirements sit outside these lists and are never
  traded away.
