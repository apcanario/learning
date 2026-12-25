<div class="report">
  <h2>Procedure</h2>
  <ol>
    <li>Before the first unit, a fresh agent reads the Crossref or issuing body's record of every entry of the seed bibliography, <code>courses/warehouse-automation/notes/bibliography.md</code>, and corrects or removes what does not match. No unit is written before that.</li>
    <li>One fresh writer per unit, in syllabus order, up to four units in one chat. The chat stages a packet for the writer: the unit's brief from this course's Briefs page, never reworded; the sourcing standard; the fictional case register, <code>courses/warehouse-automation/notes/case-facts.md</code>; the seed bibliography; and every unit of this course already filed. The course has no source units.</li>
    <li>The writer opens every reference before citing it and keeps a source log with the address opened, what was read and the date, grades every claim and tags every performance claim by its setting by WA1's keys, and reports three lists with the unit: facts it invented about the case, contradictions with a filed unit or with the brief of an unwritten one, and needs the syllabus does not meet.</li>
    <li>A fresh checker that has not seen the writing runs eight passes: every Sources entry against its publisher's or Crossref's record, every cited claim against its source, the grades and setting tags, the studies and transfers, the machines and layers, the suppliers and the case, the scope, safety, law and tone, and the deliverable and figures against the brief and the text. Its report is filed as <code>audits/warehouse-automation/fresh-check-&lt;code&gt;.md</code> before any fix; findings are applied as exact replacements.</li>
    <li>Anything found wrong in a filed unit goes into the next unit's prompt and is fixed there first; anything that bears on a unit not yet written is appended to <code>courses/warehouse-automation/notes/syllabus-flags.md</code> and printed in that unit's prompt. A flag that would change a brief not yet written is settled at the start of the next writing chat by a fresh agent and listed in that chat's reply for the Project's owner to veto; a writer never rewords a brief. The case register gains the facts a unit invented, with the unit's code.</li>
    <li>The unit is filed at <code>courses/warehouse-automation/&lt;code&gt;-&lt;slug&gt;.md</code> with the front matter of method.md §7; this data file is updated; the unit is committed before the next begins. A bundle is one branch and one pull request; Academy is published once, after the merge.</li>
    <li>A read by the Project's owner sits on a bundle boundary; starting the next writing chat is his go. There is no gate row.</li>
  </ol>
  <h2>Models</h2>
  <ul>
    <li><strong>Writing: Opus 5.5</strong> for every unit. The deliverable is written in the same context as its unit.</li>
    <li><strong>Fresh check: Opus 5.5</strong>, in a separate context.</li>
    <li><strong>Not Sonnet or Haiku</strong> for units or checks.</li>
  </ul>
</div>
<section class="howto edge" style="--hc:var(--orange)"><h2>Review rule</h2>
  <p>Every new unit gets its fresh check before filing: every reference against its record, every cited claim against its source, the deliverable against the brief, every figure against the text. Units written with live search (WA1, WA6, WA8, WA9, DD-WA1, DD-WA2) are re-checked for staleness six months after writing.</p>
</section>
