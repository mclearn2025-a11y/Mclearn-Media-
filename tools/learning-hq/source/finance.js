/* ===================== Financial Literacy division: free money tools and the aid finder =====================
   #finance     the division page: its courses, the free tools, the finder guide and the education-only notice.
   #moneytools  five calculators that run on this device: budget planner, savings goal, loan and interest,
                debt payoff (snowball or avalanche) and compound interest.
   #aidfinder   grant and scholarship finder guide: federal aid, Mississippi state aid, scholarships, grants for
                organizations and small businesses, scam warnings, an application checklist and essay practice.
   Rules (approved 2026-12-11): education only. No investment picks, no lending or loan matching, no bank
   connections, no individual tax or legal advice, no promises, no sponsored products, no credit repair.
   Tool numbers stay on this device in their own storage key (MONEY_KEY), outside S, so they are never synced,
   backed up, sent or shared. Every dated figure lives in FIN_FACTS with its as-of date and official source. */
I.finance = '<circle cx="12" cy="12" r="9"/><path d="M15 9.2c-.6-1-1.7-1.6-3-1.6-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.3-3 2.3-1.4 0-2.6-.7-3.1-1.7M12 6v1.6M12 16.7v1.4"/>';
I.moneytools = '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M16 15v3M8 18h6"/>';
I.aidfinder = '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/><path d="M22 9v6"/>';
NAV.push(['moneytools', 'Money tools'], ['aidfinder', 'Grant and scholarship finder']);

const FIN_NOTICE = 'Education, not financial advice. McLearn Media teaches how money works. It does not recommend specific investments, lenders or products, arrange loans, repair credit, or give tax or legal advice for your situation. Figures change: check the official source linked with each one before you act, and talk to a qualified professional about your own decisions.';
/* Dated figures used by the tools and pages. Checked 2026-12-11 by web search against official releases. */
const FIN_FACTS = {
  asOf:'December 11, 2026',
  fdic:['FDIC deposit insurance: $250,000 per depositor, per insured bank, per ownership category', 'https://www.fdic.gov/resources/deposit-insurance'],
  loans2627:['Federal Direct Loans first disbursed July 1, 2026 to June 30, 2027: 6.52% for undergraduates, 8.07% for graduate students, 9.07% for PLUS loans (fixed for the life of the loan)', 'https://studentaid.gov/understand-aid/types/loans/interest-rates'],
  pell2627:['Maximum Federal Pell Grant for 2026-27: $7,395, as published by college financial aid offices (confirm on StudentAid.gov)', 'https://studentaid.gov/understand-aid/types/grants/pell'],
  fafsa2728:['The 2027-28 FAFSA is open now at StudentAid.gov, for classes that start July 1, 2027 or later', 'https://studentaid.gov/h/apply-for-aid/fafsa']
};
const FIN_LINKS = [
  ['Consumer Financial Protection Bureau (CFPB): tools and answers', 'https://www.consumerfinance.gov/consumer-tools/', 'Free, plain-language help on budgeting, credit, loans, debt collection and complaints.'],
  ['MyMoney.gov: the U.S. Financial Literacy and Education Commission', 'https://www.mymoney.gov/', 'Federal money basics: earn, save and invest, protect, spend, borrow.'],
  ['AnnualCreditReport.com', 'https://www.annualcreditreport.com/', 'The only official site for free credit reports from Equifax, Experian and TransUnion.'],
  ['Investor.gov (SEC): compound interest and saving tools', 'https://www.investor.gov/financial-tools-calculators', 'Free calculators and investor education from the U.S. Securities and Exchange Commission.'],
  ['IRS: free tax help (VITA and TCE)', 'https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers', 'Free tax return preparation for people who qualify.'],
  ['StudentAid.gov: federal student aid', 'https://studentaid.gov/', 'The FAFSA, grants, loans, work-study and repayment, from the U.S. Department of Education.']
];

/* Key tax figures by tax year, checked 2026-12-11 against the IRS releases named in the note below. */
const FIN_TAX = [
  ['Standard deduction: single / joint / head of household', '$16,100 / $32,200 / $24,150', '$16,600 / $33,200 / $24,925'],
  ['Single filer brackets: 10% / 12% / 22% end at', '$12,400 / $50,400 / $105,700', '$12,800 / $52,025 / $109,125'],
  ['Top 37% rate starts above (single / joint)', '$640,600 / $768,700', '$661,375 / $793,650'],
  ['Child Tax Credit per child (refundable part)', '$2,200 ($1,700)', '$2,300 ($1,800)'],
  ['Earned Income Tax Credit maximum: 0 / 1 / 2 / 3+ children', '$664 / $4,427 / $7,316 / $8,231', '$685 / $4,573 / $7,552 / $8,496'],
  ['401(k) employee limit (catch-up 50+ / ages 60-63)', '$24,500 ($8,000 / $11,250)', '$25,500 ($8,500 / $11,750)'],
  ['IRA limit (catch-up 50+)', '$7,500 ($1,100)', '$7,500 ($1,100)'],
  ['SIMPLE IRA employee limit', '$17,000', '$17,500'],
  ['SEP and total defined contribution limit', '$72,000', '$75,000'],
  ['HSA limit: self-only / family', '$4,400 / $8,750', '$4,500 / $9,000'],
  ['Social Security wage base', '$184,500', '$192,300'],
  ['Section 179 expensing limit (phase-out starts)', '$2,560,000 ($4,090,000)', 'Not yet published'],
  ['Mississippi income tax on taxable income over $10,000', '4%', '3.75% (scheduled)'],
  ['Mississippi sales tax: general / groceries', '7% / 5%', '7% / 5%']
];
const FIN_TAX_NOTE = 'Tax year 2026 is the return most people file by April 15, 2027. Tax year 2027 figures come from IRS Revenue Procedure 2026-35 and Notice 2026-66 (November 2026) and apply to returns filed in 2028. Checked ' + 'December 11, 2026' + '. Always confirm on IRS.gov or dor.ms.gov before you act.';

/* ---------- Division page: courses plus tools, finder and notice ---------- */
V.finance = () => divisionView('finance').replace(/<div class="grid"/, `<p class="note"><b>Education, not financial advice.</b> ${esc(FIN_NOTICE.replace(/^Education, not financial advice\. /, ''))}</p>
  <section class="sec band"><h2>Free money tools</h2><p class="muted">Five calculators that run on your device. Your numbers stay on this device, are never sent anywhere and are not part of your account sync.</p>
  <div class="row"><a class="btn" href="#moneytools">Open the money tools</a><a class="btn quiet" href="#aidfinder">Grant and scholarship finder</a></div></section>
  <h2 class="sec">Courses</h2><div class="grid"`) + (courses.some(c => c.division === 'finance') ? '' : '<p class="muted">The first Financial Literacy courses are being written now. The tools and the finder guide are ready to use.</p>')
  + `<section class="sec band"><h2>Key tax figures</h2><table class="mt"><caption>Education only. ${esc(FIN_TAX_NOTE)}</caption><thead><tr><th>Item</th><th>Tax year 2026</th><th>Tax year 2027</th></tr></thead><tbody>${FIN_TAX.map(r => `<tr>${r.map(x => `<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></section>`
  + `<section class="sec band"><h2>Official sources we use</h2><ul class="list">${FIN_LINKS.map(([t, u, d]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener"><b>${esc(t)}</b></a><br><span class="small muted">${esc(d)}</span></li>`).join('')}</ul></section>`;

/* Every Financial Literacy course page carries the same notice under its header. */
const _finCourse = V.course;
V.course = c => { const h = _finCourse(c); return c.division !== 'finance' ? h : h.replace(/(<div class="band chead">)/, `<p class="note small"><b>Education, not financial advice.</b> This course explains how money works with general U.S. information as of ${FIN_FACTS.asOf}. It does not recommend products or tell you what to do with your own money. <a href="#moneytools">Try the free money tools</a>.</p>$1`); };

/* ---------- Tool storage: this device only ---------- */
const MONEY_KEY = 'mclearn_money_tools_v1';
const MT = (() => { try { const o = JSON.parse(localStorage.getItem(MONEY_KEY) || '{}'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } })();
let mtTimer;
const mtSave = () => { clearTimeout(mtTimer); mtTimer = setTimeout(() => { try { localStorage.setItem(MONEY_KEY, JSON.stringify(MT)); } catch (e) {} }, 300); };
const usd = (n, cents) => (isFinite(n) ? n : 0).toLocaleString('en-US', {style:'currency', currency:'USD', minimumFractionDigits:cents ? 2 : 0, maximumFractionDigits:cents ? 2 : 0});
const mtNum = v => { const n = parseFloat(String(v == null ? '' : v).replace(/[$,%\s]/g, '')); return isFinite(n) ? n : 0; };
const mtVal = (tool, k, d) => (MT[tool] && MT[tool][k] != null ? MT[tool][k] : d);
const mtField = (tool, k, label, d, opt) => { opt = opt || {}; const id = `mt-${tool}-${k}`;
  return `<div><label for="${id}">${esc(label)}</label><input id="${id}" name="${esc(k)}" inputmode="decimal" autocomplete="off" value="${esc(mtVal(tool, k, d))}"${opt.ph ? ` placeholder="${esc(opt.ph)}"` : ''}>${opt.hint ? `<span class="tiny muted">${esc(opt.hint)}</span>` : ''}</div>`; };
const mtBar = (label, v, max, cls) => `<div class="mtbar"><span>${esc(label)}</span><span class="mtb"><i class="${cls || ''}" style="width:${Math.max(0, Math.min(100, max > 0 ? v / max * 100 : 0)).toFixed(1)}%"></i></span><b>${usd(v)}</b></div>`;

/* 1. Budget planner: monthly take-home pay against spending, with a 50/30/20 comparison. */
const BUD_ROWS = [['housing', 'Housing (rent or mortgage)', 'need'], ['utilities', 'Utilities (power, water, gas)', 'need'], ['food', 'Groceries', 'need'], ['transport', 'Transportation (car payment, gas, bus)', 'need'],
  ['insurance', 'Insurance (health, car, renters)', 'need'], ['debt', 'Minimum debt payments', 'need'], ['phone', 'Phone and internet', 'need'], ['child', 'Child care and school costs', 'need'],
  ['eatout', 'Eating out and treats', 'want'], ['fun', 'Fun, streaming and hobbies', 'want'], ['personal', 'Clothes and personal care', 'want'], ['giving', 'Giving and gifts', 'want'],
  ['saving', 'Savings and emergency fund', 'save'], ['extra', 'Extra debt payoff', 'save']];
function mtBudget(){ const v = MT.budget || {}, inc = mtNum(v.income), parts = {need:0, want:0, save:0};
  BUD_ROWS.forEach(([k, , g]) => { parts[g] += mtNum(v[k]); });
  const spent = parts.need + parts.want + parts.save, left = inc - spent, max = Math.max(inc, spent, 1);
  if (!inc && !spent) return '<p class="muted">Enter your monthly take-home pay and your costs to see your plan.</p>';
  return `<p class="big"><b>${left >= 0 ? usd(left) + ' left to assign' : usd(-left) + ' over your income'}</b></p>
    <p class="small muted">${left === 0 ? 'Every dollar has a job: this is a zero-based budget.' : left > 0 ? 'Give these dollars a job, such as savings or a goal, so they do not disappear.' : 'Your plan spends more than you bring home. Look first at the largest wants, then at needs you can lower.'}</p>
    ${mtBar('Take-home pay', inc, max, 'in')}${mtBar('Needs', parts.need, max)}${mtBar('Wants', parts.want, max, 'want')}${mtBar('Savings and extra debt payoff', parts.save, max, 'save')}
    ${inc > 0 ? `<table class="mt"><caption>Compared with the 50/30/20 guideline (a starting point, not a rule)</caption><thead><tr><th>Part</th><th>Your plan</th><th>50/30/20 guide</th></tr></thead><tbody>
      <tr><td>Needs</td><td>${Math.round(parts.need / inc * 100)}%</td><td>50% (${usd(inc * .5)})</td></tr><tr><td>Wants</td><td>${Math.round(parts.want / inc * 100)}%</td><td>30% (${usd(inc * .3)})</td></tr><tr><td>Savings and debt payoff</td><td>${Math.round(parts.save / inc * 100)}%</td><td>20% (${usd(inc * .2)})</td></tr></tbody></table>` : ''}`; }

/* 2. Savings goal: the monthly deposit that reaches a goal by a date, with optional interest. */
function mtGoal(){ const v = MT.goal || {}, goal = mtNum(v.goal), have = mtNum(v.have), n = Math.round(mtNum(v.months)), r = mtNum(v.rate) / 1200;
  if (!goal || n <= 0) return '<p class="muted">Enter a goal amount and the number of months to reach it.</p>';
  const grow = have * Math.pow(1 + r, n), need = Math.max(0, goal - grow), pmt = need <= 0 ? 0 : r > 0 ? need * r / (Math.pow(1 + r, n) - 1) : need / n;
  const weekly = pmt * 12 / 52;
  return `<p class="big"><b>${pmt <= 0 ? 'You are already on track' : usd(pmt, true) + ' a month'}</b></p>
    ${pmt > 0 ? `<p>That is about ${usd(weekly, true)} a week for ${n} month${n === 1 ? '' : 's'}. You would deposit ${usd(pmt * n)} and earn about ${usd(Math.max(0, goal - have - pmt * n))} in interest${r ? '' : ' (no interest entered)'}.</p>` : `<p>What you have now${r ? ', with interest,' : ''} reaches ${usd(grow)} by then.</p>`}
    <p class="small muted">Interest is figured monthly at the yearly rate you entered. Savings account rates change; an insured savings account protects your money up to the FDIC limit but does not lock in a rate.</p>`; }

/* 3. Loan and interest: payment, total interest and the effect of an extra monthly payment. */
function amort(P, apr, n, extra){ const r = apr / 1200, pay = r > 0 ? P * r / (1 - Math.pow(1 + r, -n)) : P / n; let bal = P, m = 0, int = 0; const yrs = [];
  while (bal > 0.005 && m < 1200) { m++; const i = bal * r; int += i; const prin = Math.min(bal, pay + (extra || 0) - i); bal -= prin;
    if (m % 12 === 0 || bal <= 0.005) yrs.push([Math.ceil(m / 12), int, Math.max(0, bal)]); if (pay + (extra || 0) <= i) break; }
  return {pay, months:m, interest:int, years:yrs}; }
function mtLoan(){ const v = MT.loan || {}, P = mtNum(v.amount), apr = mtNum(v.apr), n = Math.round(mtNum(v.years) * 12), extra = mtNum(v.extra);
  if (!P || n <= 0) return '<p class="muted">Enter the amount borrowed, the APR and the length of the loan.</p>';
  const a = amort(P, apr, n, 0), b = extra > 0 ? amort(P, apr, n, extra) : null;
  return `<p class="big"><b>${usd(a.pay, true)} a month</b></p><p>Over ${n} months you would pay ${usd(a.pay * n)} in all: ${usd(P)} borrowed plus <b>${usd(a.interest)} in interest</b>.</p>
    ${b ? `<p>Adding ${usd(extra)} a month pays it off in <b>${b.months} months</b> instead of ${n} and saves about <b>${usd(a.interest - b.interest)}</b> in interest.</p>` : ''}
    <table class="mt"><caption>Balance at the end of each year${b ? ' (with the extra payment)' : ''}</caption><thead><tr><th>Year</th><th>Interest paid so far</th><th>Balance left</th></tr></thead><tbody>${(b || a).years.slice(0, 30).map(([y, i, bal]) => `<tr><td>${y}</td><td>${usd(i)}</td><td>${usd(bal)}</td></tr>`).join('')}</tbody></table>
    <p class="small muted">Uses a standard fixed-rate payment. Real loans can add fees, and some charge interest differently, so the lender's disclosure (the Truth in Lending statement) is the official number.</p>`; }

/* 4. Debt payoff: snowball (smallest balance first) against avalanche (highest rate first), with rollover. */
function payoffPlan(debts, extra, method){ const ds = debts.map(d => ({...d})), budget = ds.reduce((n, d) => n + d.min, 0) + extra; let m = 0, int = 0; const order = [];
  while (ds.some(d => d.bal > 0.005) && m < 600) { m++;
    ds.forEach(d => { if (d.bal > 0) { const i = d.bal * d.apr / 1200; d.bal += i; int += i; } });
    let pool = budget;
    ds.forEach(d => { if (d.bal > 0) { const p = Math.min(d.min, d.bal, pool); d.bal -= p; pool -= p; } });
    const targets = ds.filter(d => d.bal > 0.005).sort(method === 'snowball' ? (a, b) => a.bal - b.bal : (a, b) => b.apr - a.apr || a.bal - b.bal);
    for (const t of targets) { if (pool <= 0) break; const p = Math.min(pool, t.bal); t.bal -= p; pool -= p; }
    ds.forEach(d => { if (d.bal <= 0.005 && !d.done) { d.done = true; order.push([d.name, m]); } }); }
  return {months:m, interest:int, order, stuck:ds.some(d => d.bal > 0.005)}; }
function mtDebt(){ const v = MT.debt || {}, extra = mtNum(v.extra), debts = [];
  for (let i = 1; i <= 5; i++) { const bal = mtNum(v['b' + i]); if (bal > 0) debts.push({name:String(v['n' + i] || 'Debt ' + i).slice(0, 40), bal, apr:mtNum(v['r' + i]), min:mtNum(v['m' + i])}); }
  if (!debts.length) return '<p class="muted">Enter at least one debt: its balance, APR and minimum payment.</p>';
  const low = debts.filter(d => d.min <= d.bal * d.apr / 1200);
  if (low.length) return `<p class="note">The minimum payment on ${low.map(d => esc(d.name)).join(', ')} does not cover the monthly interest, so the balance would never go down. Check the minimum on your statement.</p>`;
  const s = payoffPlan(debts, extra, 'snowball'), a = payoffPlan(debts, extra, 'avalanche'), yrs = m => `${m} months (${(m / 12).toFixed(1)} years)`;
  const col = (t, r, note) => `<div class="band"><h3>${t}</h3><p class="small muted">${note}</p>${r.stuck ? '<p>Not paid off within 50 years at these payments.</p>' : `<p>Debt-free in <b>${yrs(r.months)}</b></p><p>Total interest: <b>${usd(r.interest)}</b></p><ol class="small">${r.order.map(([n, m]) => `<li>${esc(n)}: paid off in month ${m}</li>`).join('')}</ol>`}</div>`;
  const diff = s.interest - a.interest;
  return `<p>Monthly amount toward debt: <b>${usd(debts.reduce((n, d) => n + d.min, 0) + extra)}</b> (all minimums plus ${usd(extra)} extra). When a debt is paid off, its payment rolls to the next one.</p>
    <div class="grid two">${col('Snowball', s, 'Smallest balance first: quick wins that keep you going.')}${col('Avalanche', a, 'Highest interest rate first: the least interest paid.')}</div>
    <p>${Math.abs(diff) < 1 ? 'Both methods cost about the same here.' : `The avalanche saves about <b>${usd(diff)}</b> in interest; the snowball pays off your first debt sooner. Either one works if you keep going.`}</p>
    <p class="small muted">Assumes fixed rates, no new charges and on-time payments. Credit card interest is usually figured daily, so real totals differ a little.</p>`; }

/* 5. Compound interest: a starting amount plus monthly deposits, growing at a steady example rate. */
function mtGrow(){ const v = MT.grow || {}, start = mtNum(v.start), add = mtNum(v.add), r = mtNum(v.rate) / 1200, yrs = Math.min(70, Math.round(mtNum(v.years)));
  if ((!start && !add) || yrs <= 0) return '<p class="muted">Enter a starting amount or a monthly deposit, a yearly rate and a number of years.</p>';
  let bal = start; const rows = [];
  for (let m = 1; m <= yrs * 12; m++) { bal = bal * (1 + r) + add; if (m % 12 === 0) rows.push([m / 12, start + add * m, bal]); }
  const put = start + add * yrs * 12, max = bal || 1, step = Math.max(1, Math.ceil(rows.length / 10));
  return `<p class="big"><b>${usd(bal)}</b> after ${yrs} year${yrs === 1 ? '' : 's'}</p><p>You put in ${usd(put)}; growth adds about <b>${usd(bal - put)}</b>.</p>
    <div class="mtchart" role="img" aria-label="Balance grows from ${usd(start)} to ${usd(bal)} over ${yrs} years">${rows.filter((x, i) => i % step === step - 1 || i === rows.length - 1).map(([y, p, b]) => `<div class="mtcol"><span class="mtc"><i style="height:${(b / max * 100).toFixed(1)}%"></i><i class="put" style="height:${(p / max * 100).toFixed(1)}%"></i></span><small>Yr ${y}</small></div>`).join('')}</div>
    <p class="tiny muted">Dark: your deposits. Light: total balance including growth.</p>
    <table class="mt"><caption>Year by year</caption><thead><tr><th>Year</th><th>Deposited</th><th>Balance</th></tr></thead><tbody>${rows.filter((x, i) => i < 5 || i % 5 === 4 || i === rows.length - 1).map(([y, p, b]) => `<tr><td>${y}</td><td>${usd(p)}</td><td>${usd(b)}</td></tr>`).join('')}</tbody></table>
    <p class="small muted">An example at a steady rate, figured monthly. It is not a prediction. Real investments go up and down, can lose money, and past returns do not promise future ones. Insured savings accounts do not lose value but usually earn less.</p>`; }

const MT_TOOLS = [
  ['budget', 'Budget planner', 'Plan a month of take-home pay so every dollar has a job.', () => `<div class="mtgrid">${mtField('budget', 'income', 'Monthly take-home pay', '', {hint:'After taxes and deductions'})}${BUD_ROWS.map(([k, l]) => mtField('budget', k, l, '')).join('')}</div>`, mtBudget],
  ['goal', 'Savings goal', 'Find the monthly deposit that reaches a goal, such as an emergency fund or a car.', () => `<div class="mtgrid">${mtField('goal', 'goal', 'Goal amount', '1000')}${mtField('goal', 'have', 'Saved so far', '0')}${mtField('goal', 'months', 'Months to reach it', '10')}${mtField('goal', 'rate', 'Yearly interest rate (%)', '0', {hint:'Optional. Leave 0 for a plain savings jar.'})}</div>`, mtGoal],
  ['loan', 'Loan and interest', 'See a loan payment, the total interest and what an extra payment saves.', () => `<div class="mtgrid">${mtField('loan', 'amount', 'Amount borrowed', '15000')}${mtField('loan', 'apr', 'APR (%)', '7.5')}${mtField('loan', 'years', 'Length in years', '5')}${mtField('loan', 'extra', 'Extra payment each month', '0', {hint:'Optional'})}</div>`, mtLoan],
  ['debt', 'Debt payoff planner', 'Compare the snowball and avalanche methods for up to five debts.', () => `<table class="mt mtin"><thead><tr><th>Debt name</th><th>Balance</th><th>APR %</th><th>Minimum payment</th></tr></thead><tbody>${[1, 2, 3, 4, 5].map(i => `<tr>${[['n', 'Name'], ['b', 'Balance'], ['r', 'APR percent'], ['m', 'Minimum payment']].map(([k, l]) => `<td><label class="sr" for="mt-debt-${k}${i}">Debt ${i} ${l}</label><input id="mt-debt-${k}${i}" name="${k}${i}" ${k === 'n' ? '' : 'inputmode="decimal" '}autocomplete="off" value="${esc(mtVal('debt', k + i, ''))}" placeholder="${k === 'n' ? 'Debt ' + i : ''}"></td>`).join('')}</tr>`).join('')}</tbody></table>
    <div class="mtgrid">${mtField('debt', 'extra', 'Extra amount each month', '50')}</div>`, mtDebt],
  ['grow', 'Compound interest', 'Watch how saving early and steadily grows over time.', () => `<div class="mtgrid">${mtField('grow', 'start', 'Starting amount', '500')}${mtField('grow', 'add', 'Monthly deposit', '100')}${mtField('grow', 'rate', 'Yearly rate (%)', '5', {hint:'An example rate, not a promise'})}${mtField('grow', 'years', 'Years', '30')}</div>`, mtGrow]
];
V.moneytools = () => `<p><a href="#finance" class="small">${esc(DIV.finance.name)}</a></p><h1 tabindex="-1">Free money tools</h1>
  <p class="muted reading">Five calculators for everyday money decisions. They run entirely on this device: your numbers are never sent anywhere, are not part of your account sync or backup, and you can clear them at any time.</p>
  <p class="note small">${esc(FIN_NOTICE)}</p>
  <nav class="row" aria-label="Money tools">${MT_TOOLS.map(([k, t]) => `<a class="btn quiet" href="#mt-${k}" data-act="mtJump" data-k="${k}">${esc(t)}</a>`).join('')}</nav>
  ${MT_TOOLS.map(([k, t, d, form, out]) => `<section class="sec band" id="mt-${k}" aria-labelledby="mth-${k}"><h2 id="mth-${k}">${esc(t)}</h2><p class="muted">${esc(d)}</p>
    <form data-mt="${k}" onsubmit="return false">${form()}</form><div class="mtout" id="mto-${k}" aria-live="polite">${out()}</div></section>`).join('')}
  <section class="sec band"><h2>Your numbers</h2><p class="muted">Saved only in this browser, under the money tools. Erase them here; nothing else in the app changes.</p><button class="btn ghost" data-act="mtClear">Clear my numbers</button></section>
  <p class="small muted">Learn the ideas behind each tool in the Financial Literacy courses. Official calculators: <a href="https://www.investor.gov/financial-tools-calculators" target="_blank" rel="noopener">Investor.gov</a>, <a href="https://studentaid.gov/loan-simulator/" target="_blank" rel="noopener">StudentAid.gov Loan Simulator</a>, <a href="https://www.consumerfinance.gov/consumer-tools/" target="_blank" rel="noopener">CFPB consumer tools</a>.</p>`;
A.mtJump = b => { const el = document.getElementById('mt-' + b.dataset.k); if (el) { el.scrollIntoView({behavior:'smooth', block:'start'}); const f = el.querySelector('input'); if (f) f.focus({preventScroll:true}); } };
A.mtClear = () => ask('Erase every number saved in the money tools on this device?', () => { Object.keys(MT).forEach(k => delete MT[k]); try { localStorage.removeItem(MONEY_KEY); } catch (e) {} redraw(); toast('Money tool numbers cleared.'); }, 'Clear my numbers');
document.addEventListener('input', e => { const f = e.target.closest && e.target.closest('form[data-mt]'); if (!f || !e.target.name) return;
  const k = f.dataset.mt; MT[k] = MT[k] || {}; MT[k][e.target.name] = String(e.target.value).slice(0, 60); mtSave();
  const t = MT_TOOLS.find(x => x[0] === k), o = document.getElementById('mto-' + k); if (t && o) o.innerHTML = t[4](); });

/* ---------- Grant and scholarship finder guide ---------- */
const AID_FED = [
  ['Fill out the FAFSA', FIN_FACTS.fafsa2728[0] + '. It is free: never pay a website to file it. Many states, colleges and scholarships use it too, so file even if you think you will not qualify.', 'https://studentaid.gov/h/apply-for-aid/fafsa'],
  ['Federal Pell Grant', 'Need-based money for undergraduates that does not have to be repaid. ' + FIN_FACTS.pell2627[0] + '.', FIN_FACTS.pell2627[1]],
  ['Federal Work-Study and FSEOG', 'Part-time jobs and extra grant money given by participating colleges from limited funds, so filing early helps.', 'https://studentaid.gov/understand-aid/types'],
  ['Federal student loans (borrow last, not first)', FIN_FACTS.loans2627[0] + '. Loans must be repaid. Use grants, scholarships and work first.', FIN_FACTS.loans2627[1]]
];
const AID_MS = [
  ['Mississippi Office of Student Financial Aid', 'The official home of Mississippi state aid. One application covers the state programs. Check the current year\'s rules and deadlines here before you apply.', 'https://www.msfinancialaid.org/'],
  ['HELP grant (Higher Education Legislative Plan)', 'Covers tuition and required fees at a Mississippi public college or university, up to 8 semesters, for students with financial need. Requirements listed for 2027-28 include a 2.5 high school GPA, a 20 ACT (superscores accepted) or the SAT equivalent, a FAFSA showing Pell eligibility, Mississippi residency, family income limits and full-time enrollment. Application deadline March 31, 2027; documents by April 30, 2027. You must apply within one year of high school graduation.', 'https://www.msfinancialaid.org/'],
  ['MTAG (Mississippi Tuition Assistance Grant)', 'Up to $500 a year for freshmen and sophomores and up to $1,000 a year for juniors and seniors, for full-time students who are not eligible for the maximum Pell Grant. Listed requirements include a 2.5 GPA and a 15 ACT (or SAT equivalent). The deadline has been September 15.', 'https://www.msfinancialaid.org/'],
  ['MESG (Mississippi Eminent Scholars Grant)', 'Up to $2,500 a year (not more than tuition and required fees) for high achievers: generally a 3.5 GPA and a 29 ACT (or SAT equivalent, or National Merit Semifinalist or Finalist). The deadline has been September 15.', 'https://www.msfinancialaid.org/']
];
const AID_SCH = [
  ['CareerOneStop Scholarship Finder (U.S. Department of Labor)', 'Free search of thousands of scholarships, fellowships and grants, filtered by your level and state.', 'https://www.careeronestop.org/toolkit/training/find-scholarships.aspx'],
  ['BigFuture Scholarship Search (College Board)', 'Free scholarship search and planning tools for students.', 'https://bigfuture.collegeboard.org/scholarships'],
  ['Your college\'s financial aid office', 'Ask about institutional scholarships, deadlines and whether one application covers them all.', 'https://studentaid.gov/understand-aid/types/scholarships'],
  ['Close to home', 'High school counselor, community foundations, churches, civic clubs, employers (yours or a parent\'s), unions and local businesses. Local awards have fewer applicants.', 'https://studentaid.gov/understand-aid/types/scholarships']
];
const AID_ORG = [
  ['Grants.gov', 'The official place to find and apply for federal grants. Most of these grants go to organizations such as nonprofits, schools, tribes and governments, not to individuals for personal bills.', 'https://www.grants.gov/'],
  ['SBA: grants for businesses', 'The SBA explains that it does not give grants to start or grow a typical business. Federal business grants are mostly for research and development (SBIR and STTR) or for nonprofits that help small businesses.', 'https://www.sba.gov/funding-programs/grants'],
  ['Mississippi Small Business Development Center (SBDC)', 'Free, confidential business advising in Mississippi, including help finding funding programs.', 'https://www.mssbdc.org/'],
  ['Mississippi Development Authority', 'State economic development programs and small business resources.', 'https://mississippi.org/']
];
const AID_SCAMS = ['You have to pay to apply, to get a "guaranteed" scholarship, or to "unlock" a grant.', 'Someone calls or messages to say you won a government grant you never applied for.', 'They ask for your bank account, card number or Social Security number to "deposit" your award.', 'They pressure you to act today or promise you will qualify.', 'A website charges to file the FAFSA. The real FAFSA at StudentAid.gov is free.'];
const AID_STEPS = [
  ['ssn', 'Create your StudentAid.gov account (and a parent\'s, if a parent must contribute)'], ['tax', 'Gather tax returns, W-2s and records of savings for the FAFSA'], ['fafsa', 'Submit the FAFSA as early as you can'],
  ['state', 'Apply for Mississippi state aid (or your state\'s) before its deadline'], ['list', 'List 10 scholarships with their deadlines and requirements'], ['rec', 'Ask two people for recommendation letters, at least three weeks ahead'],
  ['essay', 'Draft a core essay you can adapt for several applications'], ['resume', 'Write a one-page activities and work resume'], ['offer', 'Compare financial aid offers: grants and scholarships first, then work, then loans'],
  ['renew', 'Put renewal rules on your calendar (GPA, credit hours, refiling the FAFSA each year)']
];
const AID_PROMPTS = ['Describe a challenge you faced and what you learned from it.', 'What is a problem in your community, and what have you done or would you do about it?', 'Why have you chosen your field of study or career goal?', 'Tell about a person who influenced you and how.', 'How will this scholarship help you reach your goals?'];
const aidList = l => `<ul class="list">${l.map(([t, d, u]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener"><b>${esc(t)}</b></a><br><span class="small">${esc(d)}</span></li>`).join('')}</ul>`;
V.aidfinder = () => { const ck = (MT.aid && MT.aid.done) || {}, n = AID_STEPS.filter(([k]) => ck[k]).length, ess = (MT.aid && MT.aid.essay) || '', pi = Math.abs(+(MT.aid && MT.aid.p) || 0) % AID_PROMPTS.length;
  return `<p><a href="#finance" class="small">${esc(DIV.finance.name)}</a></p><h1 tabindex="-1">Grant and scholarship finder</h1>
  <p class="muted reading">A step-by-step guide to free money for college and training, with official links only. McLearn Media does not run, rank or sell any award, and no one can promise you will qualify.</p>
  <p class="note small">Award amounts, rules and deadlines change every year. The figures here were checked on ${FIN_FACTS.asOf} from official and college sources; always confirm on the official site before you apply.</p>
  <section class="sec band"><h2>1. Federal aid: start with the FAFSA</h2>${aidList(AID_FED)}</section>
  <section class="sec band"><h2>2. Mississippi state aid</h2>${aidList(AID_MS)}<p class="small muted">The state has warned that award amounts can be reduced if program funding runs short, and Mississippi generally awards one state grant per student per term. Living in another state? Search your state's higher education agency on <a href="https://studentaid.gov/understand-aid/types/grants" target="_blank" rel="noopener">StudentAid.gov</a>.</p></section>
  <section class="sec band"><h2>3. Scholarships</h2>${aidList(AID_SCH)}</section>
  <section class="sec band"><h2>4. Grants for organizations and small businesses</h2>${aidList(AID_ORG)}<p class="small">Want to see a real grant search organized? The <a href="https://mclearn-grants.mclearn2025.workers.dev/" target="_blank" rel="noopener">McLearn Grant Portal<span class="sr"> (opens in a new tab)</span></a> is McLearn Media's own grant tracker, built around its own projects. It labels each grant by how well it was checked, drafts proposals and lists the steps to get ready, such as a free SAM.gov registration. Its listings were checked on October 17, 2026, so always open the funder's page before you apply.</p></section>
  <section class="sec band"><h2>Warning signs of a scam</h2><ul>${AID_SCAMS.map(s => `<li>${esc(s)}</li>`).join('')}</ul>
    <p class="small">Learn more from the <a href="https://consumer.ftc.gov/articles/how-avoid-scholarship-and-financial-aid-scams" target="_blank" rel="noopener">FTC on scholarship scams</a> and <a href="https://consumer.ftc.gov/articles/government-grant-scams" target="_blank" rel="noopener">government grant scams</a>. Report one at <a href="https://reportfraud.ftc.gov/" target="_blank" rel="noopener">ReportFraud.ftc.gov</a>.</p></section>
  <section class="sec band"><h2>My application checklist</h2><p class="muted">${n} of ${AID_STEPS.length} done. Saved only on this device.</p>
    <ul class="list">${AID_STEPS.map(([k, t]) => `<li><label class="chk"><input type="checkbox" data-act="aidStep" data-k="${k}"${ck[k] ? ' checked' : ''}> ${esc(t)}</label></li>`).join('')}</ul></section>
  <section class="sec band"><h2>Scholarship essay practice</h2><p class="muted">Many scholarships ask one of these. Draft in 250 to 500 words, then check it against the list below.</p>
    <p><b>Prompt:</b> ${esc(AID_PROMPTS[pi])} <button class="btn quiet small" data-act="aidPrompt">Another prompt</button></p>
    <label for="aidEssay">Your draft (saved on this device)</label><textarea id="aidEssay" rows="9" data-aidessay="1">${esc(ess)}</textarea><p class="small muted" id="aidWc">${(ess.match(/\S+/g) || []).length} words</p>
    <ul class="small"><li>Does the first sentence pull the reader into a real moment?</li><li>Does it answer the exact prompt, with one clear point?</li><li>Do specific details (names, numbers, actions) show who you are?</li><li>Does it end with what you learned or will do next?</li><li>Is it within the word limit, with no spelling errors? Read it aloud once.</li></ul></section>`; };
A.aidStep = t => { MT.aid = MT.aid || {}; MT.aid.done = MT.aid.done || {}; MT.aid.done[t.dataset.k] = t.checked; mtSave(); redraw(); };
A.aidPrompt = () => { MT.aid = MT.aid || {}; MT.aid.p = ((+MT.aid.p || 0) + 1) % AID_PROMPTS.length; mtSave(); redraw(); };
document.addEventListener('input', e => { if (!e.target.dataset || !e.target.dataset.aidessay) return; MT.aid = MT.aid || {}; MT.aid.essay = String(e.target.value).slice(0, 8000); mtSave();
  const w = document.getElementById('aidWc'); if (w) w.textContent = (MT.aid.essay.match(/\S+/g) || []).length + ' words'; });
