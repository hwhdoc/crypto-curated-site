# Learn sub-pages (added 2026-10-19). Exec'd by build.py after sections.py.
def src(label,url): return f'<a href="{url}" rel="noopener">{label}</a>'
IC3_23='https://www.ic3.gov/PSA/2023/PSA230811'; IC3_24='https://www.ic3.gov/PSA/2024/PSA240624'; IC3_25='https://www.ic3.gov/PSA/2025/psa250813'
IC3_I25='https://www.ic3.gov/PSA/2025/PSA250418'; IC3_I26='https://www.ic3.gov/PSA/2026/PSA260720'; IC3_R='https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf'
FTC='https://consumer.ftc.gov/articles/refund-and-recovery-scams'; FTC26='https://consumer.ftc.gov/consumer-alerts/2026/08/have-you-lost-money-scam-watch-scammers-who-say-they-can-help'
FTC22='https://consumer.ftc.gov/consumer-alerts/2022/11/worried-about-crypto-exchange-losses-dont-pay-money-help-recovering-money'; FTCW='https://consumer.ftc.gov/articles/what-do-if-you-were-scammed'
CFTC='https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/RecoveryFrauds.html'; SEC='https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/investor-33'
SECC='https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0'
FINRA='https://www.finra.org/investors/insights/recovery-scams'; DOJ='https://www.justice.gov/criminal-mlars/remission'; DOJ1='https://www.justice.gov/opa/pr/justice-department-announces-compensation-process-onecoin-fraud-victims-funds-recovered'
body=hero('🎓 Crypto Education','Lost crypto to a scam? Watch out for the second scam.','“We can get it back” is almost always scam #2. Here’s what the FBI, FTC and CFTC say, and the free steps that actually help.')+f'''
<section class="wrap prose">
<p><b>Someone on X asked this week:</b> <i>“Does anyone know any genuine crypto loss recovery services? Hard to know who to trust.”</i> It’s a fair question. It’s also exactly the moment scammers wait for.</p>
<p>Lose money in crypto, and the ads, DMs and “success stories” from “recovery experts” start showing up, all offering to trace your coins and get them back. The FBI, the FTC and the CFTC all say the same thing: <b>nearly every one of these offers is a second scam</b>, aimed at people who just lost money while they’re upset and hoping for good news.</p>
<p><b>How big is this?</b> In its 2025 report, the FBI’s crime complaint center (IC3) logged <b>10,516 recovery-scam complaints and about $1.4 billion in reported losses</b>. The FBI notes that figure can include money lost in the first scam. ({src('IC3 2025 report',IC3_R)})</p>

<h2>How the “recovery” scam works</h2>
<div class="callout">You lose money in scam #1 → your name lands on a “victim list” (scammers buy and sell these) → a “recovery expert”, “law firm” or even a fake “FBI/IC3 agent” reaches out, or you find their ad → they know details about your loss, so they seem real → “pay a small fee / tax / retainer first” → you pay → more fees appear → they vanish → scam #2 complete.</div>
<p>The FTC describes it exactly this way: scammers trade lists of people who already lost money (a “sucker list”), then pose as a government agency, a consumer group or a law firm. ({src('FTC',FTC)})</p>
<p><b>Plain-text equation (simplified):</b> <code>Total lost = scam #1 + every “fee” paid to the “recovery” company</code><br><b>Example:</b> you lose $20,000 to a fake investing app. A “recovery firm” asks for $1,500 up front, then $3,000 more in “release taxes.” Now the loss is $24,500, and none of it comes back. <i>(Made-up numbers, for illustration only.)</i></p>

<h2>7 red flags (if you see even one, stop)</h2>
<ol>
<li><b>They contacted you first</b>, or you found them through an ad, a comment or a sponsored search result. The FTC says nobody legitimate reaches out with this kind of offer. ({src('FTC',FTC22)})</li>
<li><b>They want money up front</b>: a “retainer,” “processing fee,” “tax” or “verification deposit.” ({src('FTC',FTC26)})</li>
<li><b>They want payment in crypto, gift cards or a wire.</b> Per the FTC, only scammers insist on these. ({src('FTC',FTC)})</li>
<li><b>They claim to work with the FBI, IC3, the CFPB or a “government partner.”</b> The FBI says no law firms are official partners of US government agencies, and law enforcement never charges a fee to investigate. ({src('FBI 2024',IC3_24)}, {src('FBI 2025',IC3_25)})</li>
<li><b>They move you to WhatsApp or Telegram</b>, or into a group chat with “bank processors.” ({src('FBI 2025',IC3_25)}, {src('CFTC',CFTC)})</li>
<li><b>They won’t show a law license or do a video call</b>, or they use a Gmail or Yahoo address. ({src('FBI 2025',IC3_25)}, {src('CFTC',CFTC)})</li>
<li><b>They promise or guarantee results.</b> ({src('FINRA',FINRA)})</li>
</ol>
<p>Also know this: <b>IC3 never contacts victims</b> by phone, email, social media or chat, and it never sends people to a paid recovery company. Fake “IC3” profiles and even AI deepfake videos of FBI leaders are out there. ({src('FBI 2025',IC3_I25)}, {src('FBI 2026',IC3_I26)})</p>

<h2>Why a private company can’t really “recover” it</h2>
<ul>
<li>Crypto sent to a scammer usually can’t be reversed the way a card charge can. ({src('FTC',FTCW)})</li>
<li><b>Private recovery companies can’t issue seizure orders.</b> Exchanges freeze accounts only under their own rules or when a court or law enforcement makes them. ({src('FBI 2023',IC3_23)})</li>
<li>So real tracing that leads to frozen or seized funds goes through <b>law enforcement and the courts</b>, not a company you paid online.</li>
</ul>
<p><b>Analogy:</b> if a burglar takes your TV, a stranger who knocks the next day and says “Pay me $500 and I’ll get it back” isn’t a detective. The real path is the police report.</p>

<h2>What actually helps (free steps, in order)</h2>
<ol>
<li><b>Act fast with the place the money left from.</b> If you sent crypto from an exchange or a crypto ATM, contact that company right away, tell them it was a fraud, and ask them to stop or reverse it. If you paid by card, bank transfer or an app, call that company too. ({src('FTC',FTCW)})</li>
<li><b>Report it to IC3.</b> Type <b>www.ic3.gov</b> into your browser yourself, and don’t click a sponsored search result. Include dates, amounts, wallet addresses, transaction IDs, website names and every message. If you’re 60 or older, the DOJ Elder Justice Hotline, <b>1-833-FRAUD-11 (1-833-372-8311)</b>, can help you file. ({src('FBI',IC3_I26)})</li>
<li><b>Report it to the FTC</b> at <b>ReportFraud.ftc.gov</b>, and to your state attorney general. Investment-type scam? You can also file with the SEC, the CFTC or FINRA, all free. The SEC notes that many paid “asset recovery” firms only send a complaint you could file yourself for free. ({src('FTC',FTC)}, {src('SEC',SEC)}, {src('FINRA',FINRA)})</li>
<li><b>Keep a record of everything:</b> screenshots, wallet addresses, transaction IDs, emails, chats, call logs, and any “recovery” contacts. ({src('FBI 2023',IC3_23)}, {src('FBI 2025',IC3_25)})</li>
<li><b>Lock down.</b> <b>Never share your seed phrase</b> (the secret backup words for a wallet) or private keys with anyone, including “support” or “recovery” agents. Change passwords and turn on two-factor login. ({src('SEC',SECC)}, {src('FTC',FTCW)})</li>
<li><b>Treat every “we can help” contact after that as a scam.</b> Look up the agency’s number yourself and call it. Don’t use a number or link they sent you. ({src('FTC',FTC)}, {src('CFTC',CFTC)})</li>
</ol>

<h2>Is there any legitimate way to get money back? Yes, three, and none starts with a stranger’s DM</h2>
<ol>
<li><b>Law enforcement action from your report.</b> The FBI’s Operation Level Up uses complaint data to find and warn crypto-scam victims. It has notified more than 8,000 victims and saved them over $500 million, and in some cases wires were reversed and funds returned. ({src('IC3 2025 report',IC3_R)})</li>
<li><b>Government “remission” funds.</b> When the Justice Department seizes money from a fraud, victims can file a free claim to share in it. DOJ lists every case on its own site and <b>never charges a fee</b>. If anyone asks for one, it’s a fraud. Example: in 2026, DOJ opened a claims process for victims of the OneCoin fake-crypto scheme, with more than $40 million available. Check only at justice.gov/criminal-mlars/remission. ({src('DOJ',DOJ)}, {src('DOJ press release',DOJ1)})</li>
<li><b>A real lawyer you find yourself</b> (civil lawsuit). The FBI notes victims can pursue civil litigation. Find the lawyer through your state bar, check their license, and meet them on video. Never use a “crypto recovery law firm” that contacted you. ({src('FBI 2023',IC3_23)}, {src('FBI 2025',IC3_25)})</li>
</ol>
<p><b>Honest bottom line:</b> with crypto, the money often can’t be recovered. Reporting it is still worth it, because it’s free, it can lead to frozen or seized funds, and it protects the next person. ({src('CFTC',CFTC)})</p>
<div class="callout"><b>One-line memory:</b><br><code>Real help = free + you start it + .gov</code><br><code>Fake help = fee + they contacted you + secrecy app</code></div>
<p class="muted small">No private “recovery” company is listed here on purpose. No official source endorses one, and the FBI, FTC, CFTC, SEC and FINRA all warn against paying them. Sources checked October 19, 2026.</p>
<p><b>Education only. Not legal or investment advice. DYOR.</b> <a href="/learn">← Back to Learn</a></p>
</section>'''
pages['learn/crypto-recovery-scams.html']=page('learn.html','Crypto recovery scams: who can really help after a loss','Lost crypto to a scam? Most “recovery services” are a second scam. Red flags, free steps, and the 3 legit ways money sometimes comes back.',body)
# Link from the Learn index
_lk='<section class="wrap"><div class="callout"><b>🎓 Safety guide:</b> Lost crypto to a scam? Read <a href="/learn/crypto-recovery-scams">Watch out for the second scam: “We can get it back”</a>, with red flags, free steps, and who can really help.</div></section>\n<section class="wrap band"><h2>Keeping it safe'
assert '<section class="wrap band"><h2>Keeping it safe' in pages['learn.html']
pages['learn.html']=pages['learn.html'].replace('<section class="wrap band"><h2>Keeping it safe',_lk,1)
