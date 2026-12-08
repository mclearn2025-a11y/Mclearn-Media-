/* ===================== Price comparison line (prices.js) =====================
   ONE place to edit every price shown on course pages. Each course page shows one short line:
     "Typical paid prep for this exam: <typical>. McLearn: <our price>."
   To update a figure, edit the text below and rebuild. To hide a course's line, delete its entry.
   Rules: only use figures from a real source (keep the source in the comment beside it), never name
   other companies on the page, never say McLearn is accredited or equal to paid programs.

   McLEARN_PRICE: what McLearn charges. Today everything is free. When paid tiers start, change
   'default' (for example 'Included in Plus') and/or set one course in 'course' (for example
   praxis5358:'$9 a month, or included in Pro'). Nothing else needs to change. */
const PRICES_AS_OF = 'Dec 2026';
const MCLEARN_PRICE = { default: 'Free', course: {} };

const PREP_PRICES = {
  /* Praxis: ETS's own store lists its partner's 4-month course at $180 to $240 (praxis.ets.org/5900001100.html);
     a leading Praxis subscription is $49.99 a month (240tutoring.com/how-much-is-240-tutoring/). Checked Dec 2026. */
  praxis5358: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5412: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5362: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5355: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis_plt: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5752: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5205: 'about $50 a month, or $180 to $240 for a 4-month online course',
  /* Foundations of Reading 890: $49.99 a month (mometrix.com 890 courses), $49 a month (prepsaret.com),
     $35 for 30 days or $70 for 90 days (listed on uwm.edu/education/students/foundations-of-reading-test/). */
  for890: 'about $35 to $50 a month',
  /* ACT: self-paced $129 to $299 and live online $599 to $949 (prepmaven.com Kaplan ACT review, Sept 2026;
     brighterly.com/blog/best-act-prep-courses/, June 2026; topconsumerreviews.com ACT comparison). */
  act: 'about $130 to $300 for a self-paced online course, and about $600 to $950 for live online classes',
  /* Digital SAT: self-paced $199 to $299, live online $799 to $949 (kaptest.com/sat/best-sat-prep-courses, Oct 2026;
     thetestadvantage.com/blog/kaplan-vs-princeton-review-sat). */
  sat: 'about $200 to $300 for a self-paced online course, and about $800 to $950 for live online classes',
  /* WorkKeys / NCRC: community college prep classes, e.g. $375 (allegany.edu 2024 catalog) and $70 (waynecc.edu);
     some colleges offer it free (abtech.edu/NCRC). Test fees ($36 to $45) are separate. */
  workkeys: 'about $70 to $375 for a community college prep class (the test fee is separate)'
  /* The six McLearn Originals have no line: paid courses on these topics vary too widely for one honest figure. */
};

function priceLine(c){
  const typical = PREP_PRICES[c.id]; if (!typical) return '';
  const ours = MCLEARN_PRICE.course[c.id] || MCLEARN_PRICE.default;
  const what = c.division === 'academic' ? 'prep for this exam' : 'courses like this';
  return `<p class="pricecmp small" style="margin:12px 0;padding:10px 14px;border-left:4px solid var(--brand);background:var(--paper);border-radius:8px">
    <b>Typical paid ${what}:</b> ${esc(typical)}. <b>McLearn: ${esc(ours)}.</b>
    <span class="muted tiny">Prices found online as of ${esc(PRICES_AS_OF)}; they change often.</span></p>`;
}
const _coursePrice = V.course;
V.course = c => { const html = _coursePrice(c), line = priceLine(c); if (!line) return html;
  /* right after the course header card (its facts list closes it) */
  const f = html.indexOf('<dl class="facts">'), e = f < 0 ? -1 : html.indexOf('</dl></div>', f);
  return e < 0 ? html + line : html.slice(0, e + 11) + line + html.slice(e + 11); };

if (typeof ES === 'object' && typeof ES_PATTERNS === 'object') {
  Object.assign(ES, { 'Typical paid prep for this exam:': 'Precio típico de la preparación pagada para este examen:', 'McLearn: Free.': 'McLearn: gratis.' });
  ES_PATTERNS.push([/^Prices found online as of (.+); they change often\.$/, (m, a) => `Precios encontrados en internet en ${a.replace('Dec', 'dic.')}; cambian a menudo.`]);
}
