# Family history research

**What this is:** how the Family Tree bot researches Jeff's family history. This page describes the method and what the bot can do. The family's names, dates and personal details are private and are left out.

The Family Tree bot traces Jeff's family lines back to the late 1800s in the Gulf South. It works like a careful genealogist: it follows published professional standards, records every search, and labels how sure each conclusion is instead of treating a promising match as proven.

## Method

### The Genealogical Proof Standard

Before the bot calls a family link "proven," it checks it against the five parts of the [Genealogical Proof Standard](https://dallasgenealogy.org/DGS_Docs/BP-SIG/2026/Best%20Practices-GPS.pdf):

1. Reasonably exhaustive research.
2. A complete and accurate citation for every fact.
3. Reliable evidence that is skillfully correlated and interpreted.
4. Contradictory evidence resolved.
5. A soundly reasoned, coherently written conclusion.

If any part fails, the link stays labeled "likely" or "unproven." Any conclusion can be reopened when new evidence turns up.

### Every source graded by evidence class

Each citation is tagged on three separate scales, following [Evidence Explained](https://www.evidenceexplained.com/content/quicklesson-2-sources-vs-information-vs-evidence-vs-proof):

| Scale | Classes |
|---|---|
| Source | Original or derivative |
| Information | Primary (firsthand) or secondary (secondhand) |
| Evidence | Direct, indirect or negative |

The label alone doesn't decide reliability. A derivative copy can be better than an original, and indirect evidence can outweigh direct evidence, so the bot weighs each record on its merits. For example, a city directory is a derivative compilation, and an obituary is usually secondhand information about a birth, written by survivors.

### The FAN / cluster method for same-name people

When two or more people share a similar name, age and area, the bot researches the person's **F**amily, **A**ssociates and **N**eighbors, known as the [FAN or cluster method](https://www.genealogyexplained.com/cluster-fan-club/). It builds the cluster from spouses, children, witnesses and neighbors in the same census listings, then checks which candidate's relatives and associates match that cluster. Records the person isn't named in directly often settle the question.

It also never copies other users' online trees. Trees are used only as leads, and two records are joined only when several details agree at once, such as birth year, place, spouse, children and occupation. A timeline for each person catches impossible ages.

### Indexes are pointers, not proof

Indexes and transcriptions made by volunteers or software contain errors, especially with handwriting. Every fact taken from an index or transcription is marked "index/transcription" and is upgraded only after the bot sees the record image or an original-level copy, such as a census sheet or certificate.

Spelling variants are searched systematically and logged, because older records weren't spelled consistently.

### Conflicts resolved in writing

When records disagree, the bot builds a conflict table with one row per candidate and columns for the key details and their sources. It explains why the records differ and which carries more weight, or says plainly that the question stays open. It doesn't pick the convenient record.

### A research log, including negative searches

Every search goes into a written research log with these columns: date, question, source and URL, search terms and spelling variants, result, and next step. The result is recorded as a hit, no hit, or blocked. A site that blocked access is logged as "not searched," never as "no record," because negative evidence only counts when the search was actually done. The log stops repeated searches and turns the work into a plan with a to-do list.

## Free record sources

FamilySearch blocks automated access from the bot's computer, so the bot found free sources that cover much of the same ground:

- **Louisiana:** the [Louisiana State Archives vital records indexes](https://www.sos.la.gov/archives/vital-records-index) for older births, deaths and Orleans Parish marriages.
- **New Orleans:** the [New Orleans Public Library / City Archives Obituary Index](https://nolacityarchives.org/genealogy-guide/obituary-index/), which covers newspaper obituaries and death notices from 1804 to 1972 and gives the paper, date and page, plus a later Times-Picayune index. The [Archdiocese of New Orleans](https://nolacatholic.org/genealogy) has free online sacramental-record indexes for 1718 to 1815.
- **Mississippi:** the [Mississippi Department of Archives and History](https://www.mdah.ms.gov/genealogy) genealogy holdings, including early death-record microfiche and county-record microfilm.
- **Newspapers:** [Chronicling America](https://www.loc.gov/collections/chronicling-america/) from the Library of Congress, with free full-text search of historic newspapers.
- **Census:** the free [1950 census](https://www.archives.gov/research/census/1950) from the National Archives, still the latest census released.
- **City directories:** digitized city directories on the Internet Archive.

## Steps that need a human

Some steps need a person, cost money, or contact someone. The bot doesn't do these on its own. It writes each one up as a proposal with the reason, the cost when known, and what the record could settle, and waits for Jeff's yes.

- **Phone lookups.** Some databases, such as FamilySearch's full-text search, need a signed-in session. The bot prepares a short list of exact searches, Jeff runs them on his phone and sends screenshots, and the bot logs and grades what comes back.
- **Paid record copies.** Ordering copies from an archive, a clerk's office or a church, or starting a paid trial, happens only after Jeff approves it. If a trial is approved, the bot adds a reminder to cancel before it bills.
- **Anything involving family members.** Contact with anyone is a draft that Jeff decides on and sends himself.

## Guardrails

- Private family details stay out of anything public.
- Living relatives are treated with extra care.
- Nothing is bought, ordered or sent without Jeff's yes.
