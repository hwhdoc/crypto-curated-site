import os
import re,html,json,os,shutil,datetime
H=open('/workspace/BITCOIN_HUB.md').read()
# ---- Soft-launch overrides (2026-10-19). Held items stay in BITCOIN_HUB.md; they just aren't published yet.
LAUNCH_EXCLUDE={'2718 Secured Yield Fund (2718.fund)',  # yield/performance claim for accredited-investor fund: hold for Bhavesh
 'People’s Reserve (Bitcoin Mortgage Reserve)',          # official homepage unverified (timed out): hold
 'Michael Saylor — inflation as a vector (not a scalar)'} # internal research note, no single verified source yet
LAUNCH_FIX={
 'Vijay Boyapati — The Bullish Case for Bitcoin':('Vijay Boyapati — The Bullish Case for Bitcoin','Essay and book on why Bitcoin could become money, plus his revisited interview on Onramp.','https://www.bullishcaseforbitcoin.com/'),
 'Alt Boyapati ep (optional)':('Vijay Boyapati on Bitcoin for Millennials (BFM244)','Interview episode: “Bitcoin was discovered, not invented.”','https://podcasts.apple.com/gb/podcast/bitcoin-was-discovered-not-invented-it-has-no-equal/id1705737112?i=1000758248611'),
 'Cory Klippsten walking video (Bitcoin folder)':('Cory Klippsten walking video','“BITCOIN IS A PONZI SCHEME!” walking essay on X.','https://x.com/CorySwan/status/2092911758226964979'),
}
CONCEPT_SRC={'Hot':'https://bitcoin.org/en/secure-your-wallet','Cold':'https://bitcoin.org/en/secure-your-wallet','Hardware':'https://bitcoin.org/en/secure-your-wallet','Software':'https://bitcoin.org/en/choose-your-wallet','Custodial (exchange)':'https://bitcoin.org/en/secure-your-wallet','Exchange custody reminder':'https://bitcoin.org/en/secure-your-wallet','Safe ≠ neobank':'https://safe.global/'}
URL_FIX={'https://blockworks.com/newsletter/empire':'https://blockworks.com/category/empire-newsletter','https://landing.coingecko.com/daily-newsletter/':'https://www.coingecko.com/'}  # dead/timeout links found 2026-10-19
RISKY=re.compile(r'(?i)\$[A-Z]{2,}|\btoken\b|yield|leverage|perps|options|borrow|lend|memecoin|trading terminal|prediction market')
def section(t):
    m=re.search(r'^### '+re.escape(t)+r'.*?\n(.*?)(?=^### )',H,re.S|re.M); return m.group(1) if m else ''
def items(t):
    out=[]
    for line in section(t).splitlines():
        m=re.match(r'- \*\*(.+?)\*\*\s*[—-]\s*(.*)',line)
        if not m: continue
        name,rest=m.groups()
        desc=re.split(r'\s(?:Why:|Source:)',rest)[0].strip()
        why=re.search(r'Why:\s*(.*?)(?=\sSource:|$)',rest); why=why.group(1).strip() if why else ''
        src=re.search(r'Sources?:[^h]{0,20}(https?://\S+)',rest) or re.search(r'(https?://[^\s)\]]+)',rest); src=src.group(1).rstrip('.,);') if src else ''
        caution='Caution' in rest or 'high risk' in rest
        name=re.sub(r'\*','',name); desc=re.sub(r'\*\*?','',desc)
        if name in LAUNCH_EXCLUDE: continue
        name,desc,src=LAUNCH_FIX.get(name,(name,desc,src)) if name in LAUNCH_FIX else (name,desc,src or CONCEPT_SRC.get(name,''))
        desc=re.split(r'\s(?:Added:|Hats|Same person|Prefer his|Optional alt)',desc)[0]
        src=URL_FIX.get(src,src)
        desc=desc.replace(' this pass',' when last checked'); name=name.replace(' (optional)','')
        desc=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'\1',desc)
        desc=' '.join(x for x in re.split(r'(?<=[.;])\s+',desc) if not re.search(r'(?i)he said|file [A-Z]|filed|seed|mishear|bhavesh|named dump|do not|\b(?:I|we)\b[^.]{0,25}\b(?:own|hold|bought|staked|stake|accumulat)|\bmy (?:bag|holdings?|portfolio|position|stack)|position size|I.m in\b|richmond',x)).strip(' ;·')
        if len(desc)>230: desc=desc[:227].rsplit(' ',1)[0]+'…'
        out.append(dict(name=name,desc=desc,why=re.sub(r'\*','',why),url=src,caution=caution))
    return out
e=html.escape
NAV=[('btc.html','BTC'),('ethereum.html','Ethereum'),('solana.html','Solana'),('defi.html','DeFi'),('nfts.html','NFTs'),('rwa.html','RWA'),('stablecoins.html','Stablecoins'),('learn.html','Learn'),('experts.html','Experts'),('conferences.html','Conferences')]
FOOT=NAV+[('tools.html','Tools & Products'),('exchanges.html','Exchanges')]
REFS={
 'Coinbase':'https://coinbase.com/join/X22F2AZ',
 'Crypto.com':'https://crypto.com/app/esbd3wj4wj',
}  # Kraken referral link to come later (see referral-links.md)
def page(fn,title,desc,body):
    nav=''.join(f'<a href="/{h if h!="index.html" else ""}" class="{"on" if h==fn else ""}">{l}</a>' for h,l in NAV)
    fn=fn
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · Crypto Curated</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow"><link rel="canonical" href="https://cryptocurated.com/{"" if fn in ("index.html","") else fn[:-5]}">
<meta property="og:title" content="{e(title)} · Crypto Curated"><meta property="og:description" content="{e(desc)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"></head><body>
<header class="top"><div class="wrap bar"><a href="/" class="brand"><span class="logo" title="Logo placeholder">CC</span><span>Crypto <b>Curated</b></span></a>
<button class="menu" id="menu" aria-label="Menu">☰</button><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap fgrid"><div><div class="brand"><span class="logo">CC</span><span>Crypto <b>Curated</b></span></div><p>Crypto, hand-picked. Curated by Dr. Bhavesh Patel.</p></div>
<div><h4>Explore</h4><div class="fcols">{''.join(f'<a href="/{h[:-5]}">{l}</a>' for h,l in FOOT)}</div></div>
<div><h4>Follow</h4><a href="https://x.com/kidneycryptodoc" rel="noopener">X · @kidneycryptodoc</a><a href="https://hwhgems.com" rel="noopener">Healthy, Wealthy, Happy</a></div></div>
<div class="wrap legal"><p><b>Education only. Not financial or investment advice. DYOR.</b> I am not a licensed financial professional. Crypto is volatile and can go to zero. I may own some of the assets discussed on this site. Nothing here is a recommendation to buy or sell; this is education, not investment advice. See the full <a href="/disclaimer">Disclaimer</a>.</p>
<p><b>Disclosure:</b> some links on the Exchanges page may be referral links; if you sign up through one, we may earn a reward at no cost to you. Referral links are always labeled. Listing is not endorsement.</p><p><a href="/terms">Terms</a> · <a href="/disclaimer">Disclaimer</a></p><p class="copy">© 2026 Bhavesh Patel. All rights reserved. No copying, translation or republishing without written permission.</p></div></footer>
<script src="/app.js" defer></script></body></html>'''
def card(it,tag='',extra=''):
    s=(it['name']+' '+it['desc']+' '+tag).lower()
    link=f'<a class="go" href="{e(it["url"])}" rel="noopener" target="_blank">Visit ↗</a>' if it['url'] else ''
    cau='<span class="pill warn">High risk</span>' if it.get('caution') else ''
    if it.get('caution') or RISKY.search(it['name']+' '+it['desc']): extra=extra+'<p class="muted small">Not investment advice. DYOR. Crypto can go to zero.</p>'
    return f'<article class="card" data-s="{e(s)}" data-t="{e(tag)}"><div class="ct"><h3>{e(it["name"])}</h3>{cau}</div><p>{e(it["desc"])}</p>{extra}{link}</article>'
def finder(tags,ph):
    chips='<button class="chip on" data-t="all">All</button>'+''.join(f'<button class="chip" data-t="{e(t)}">{e(t)}</button>' for t in tags)
    return f'<div class="finder"><input id="q" type="search" placeholder="{ph}" aria-label="Search"><div class="chips">{chips}</div><span id="count" class="muted"></span></div>'
EMPTY='<p id="empty" class="emptyst" hidden>Nothing matches that search. Try a name like “Bitcoin” or “Laura Shin”.</p>'
def hero(k,t,s): return f'<section class="phero"><div class="wrap"><span class="kick">{k}</span><h1>{t}</h1><p>{s}</p></div></section>'
pages={}
# HOME
pages['index.html']=lambda: page('index.html','Crypto, hand-picked','Hand-picked crypto experts, tools and beginner basics. No hype.',f'''
<section class="hero"><div class="wrap hgrid"><div><span class="kick">Crypto, hand-picked</span><h1>Cut the noise.<br><span class="grad">Learn crypto from the best.</span></h1>
<p class="lead">A curated shelf of trusted experts, tools, and plain-English basics, picked by a doctor who learned it the hard way. No hype, no coin tips.</p>
<div class="ctas"><a class="btn" href="/learn">Start with the basics</a><a class="btn ghost" href="/experts">Meet the experts</a></div></div>
<div class="hcard"><div class="logo big">CC</div><p class="muted small">Logo coming soon</p><ul class="stats"><li><b>{len(items("Experts"))}+</b>experts</li><li><b>{len(items("Products / tools"))+len(items("Wallets / how to store"))}+</b>tools</li><li><b>0</b>coin tips</li></ul></div></div></section>
{HOME_SECTIONS}
<section class="wrap principles"><h2>How we pick</h2><div class="pgrid"><div><b>Education over charts.</b><p>We list people who explain, not people who shill.</p></div><div><b>Verified links.</b><p>Official sites only. Look-alike domains get people robbed.</p></div><div><b>No holdings talk.</b><p>We teach how things work. We never share what we own or how much.</p></div></div></section>''')
# LEARN
steps=[('What is a blockchain?','A shared public record that thousands of computers agree on. No single bank keeps the book, so no one can quietly change it.','https://bitcoin.org/en/how-it-works'),
('What is Bitcoin?','Digital money that runs on its own network with no central issuer. You can send it to anyone, anywhere, without asking permission.','https://bitcoin.org/en/faq'),
('Why people value it','Only about 21 million will ever exist. New supply halves roughly every 4 years. Whoever holds the keys controls the coins.','https://bitcoin.org/en/faq'),
('See it move','A live 3D view of wallets, the mempool, mining and blocks. Great if you learn by seeing.','https://visualizebitcoin.org/'),
('Exchange vs. wallet','An exchange is where you buy. A wallet is where you keep. Coins left on an exchange are an IOU from that company.',''),
('Your seed phrase is the money','12 or 24 words that can restore your wallet anywhere. Write them on paper or metal. Never type, photograph, or save them to iCloud/Google.',''),
('Start small, test first','Send a tiny test amount before any real transfer. Double-check the address on screen every time.',''),
('Spot the scams','No real support person asks for your seed. "Guaranteed returns" are a red flag. Bookmark official sites; scammers buy look-alike ads.','')]
st=''.join(f'<li class="step"><span class="n">{i+1}</span><div><h3>{e(a)}</h3><p>{e(b)}</p>{f"<a class=go href={e(c)} target=_blank rel=noopener>Read more ↗</a>" if c else ""}</div></li>' for i,(a,b,c) in enumerate(steps))
cold=[('Hardware wallet','Ledger, Trezor, Keystone, Coldcard','Best for larger amounts. Buy direct from the maker only, never resellers or marketplaces.'),
('Spare-phone vault','AirGap Vault on a brand-new phone','Good for smaller savings, only if the phone stays offline forever and the seed lives on paper/metal.'),
('Multisig','e.g. 2-of-3 keys across brands','For serious money: no single device or mistake can lose it all.'),
('Passkey / smart wallets','Convenient app wallets','Online, so not cold storage. Different risks.')]
cw=''.join(f'<div class="opt"><h4>{e(a)}</h4><span class="muted small">{e(b)}</span><p>{e(c)}</p></div>' for a,b,c in cold)
sec=''.join(card(i) for i in items('Security')[:6])
pages['learn.html']=page('learn.html','Learn crypto: basics first','Plain-English crypto basics for beginners.',hero('Learn','Basics first.','Many people skip these and pay for it later. Eight short steps, in order.')+f'''
<section class="wrap"><ol class="steps">{st}</ol></section>
<section class="wrap band"><h2>Keeping it safe: cold storage options</h2><p class="muted">Lesson from Oct 2026: a tampered Ledger bought from a reseller leaked its owner’s seed. The chip wasn’t broken; the supply chain was.</p><div class="opts">{cw}</div>
<div class="callout"><b>If you try a phone vault:</b> new phone from Apple/Google/carrier → install AirGap Vault once → airplane mode, no SIM, backups off, never online again → seed on paper then metal → small test receive, test spend, test recovery before real money.</div></section>
<section class="wrap"><div class="callout"><b>Want more plain-English money and health lessons?</b> Our sister site <a href="https://hwhgems.com" rel="noopener">Healthy, Wealthy, Happy</a> covers the bigger picture. This Learn page stays focused on crypto.</div></section>
{f'<section class="wrap"><h2>Security reading</h2><div class="grid">{sec}</div></section>' if sec else ''}''')
# EXPERTS
ex=items('Experts')
def chain(it):
    l=next((x for x in H.splitlines() if x.startswith('- **'+it['name'])),'')
    for c in ['Solana','ETH','Bitcoin']:
        if re.search(r'guest · [^·]*'+c,l): return c
    return 'General'
def handle(n):
    m=re.search(r'\(@(\w+)\)',n); return m.group(1) if m else None
cards=''
for it in ex:
    h=handle(it['name']); c=chain(it)
    xtra=f'<a class="xh" href="https://x.com/{h}" target="_blank" rel="noopener">@{h}</a>' if h else ''
    it2=dict(it,name=re.sub(r'\s*\(@\w+\)','',it['name']))
    cards+=card(it2,c,xtra)
pages['experts.html']=page('experts.html','Experts worth following','Hand-picked crypto researchers, builders and educators.',hero('Experts',f'{len(ex)} voices worth your time.','Educators, researchers and builders. Who they are and why we follow them. Not endorsements of any coin.')+
f'<section class="wrap">{finder(["Bitcoin","ETH","Solana","General"],"Search experts, e.g. Lyn Alden")}<div class="grid">{cards}</div>{EMPTY}</section>')
# TOOLS
groups=[('Wallets','Wallets / how to store'),('Data & research','Products / tools'),('Newsletters','Newsletters'),('Podcasts & video','Podcasts / videos')]
tc='';tags=[]
for tag,sname in groups:
    its=items(sname)
    if not its: continue
    tags.append(tag); tc+=''.join(card(i,tag) for i in its)
pages['tools.html']=page('tools.html','Tools & products','Crypto wallets, dashboards, research, newsletters and podcasts.',hero('Tools & Products','The shelf.','Wallets, free dashboards, research desks, newsletters and shows. Paid tiers are labeled by the maker, not us.')+
f'<section class="wrap">{finder(tags,"Search tools, e.g. mempool")}<div class="grid">{tc}</div>{EMPTY}</section>')
# EXCHANGES
xc=''
missing=[]
DISC='<p class="muted small">Referral link: we may earn a referral commission if you sign up, at no extra cost to you.</p>'
for it in items('Exchanges / how to buy'):
    ref=REFS.get(it['name'])
    if ref:
        x=DISC+f'<a class="go ref" href="{e(ref)}" rel="sponsored noopener" target="_blank">Sign up (referral link) ↗</a>'
        if it['name']=='Crypto.com':
            x+='<p class="muted small">or enter referral code esbd3wj4wj in the app</p>'
        it=dict(it, url='')  # referral is the main button; do not also show an unlabeled Visit link
    else:
        missing.append(it['name']); x=''
    xc+=card(it,'',x)
pages['exchanges.html']=page('exchanges.html','Exchanges','US-relevant crypto exchanges and what to check before signing up.',hero('Exchanges','Where to buy.','A short list of established, US-relevant exchanges. Check your state, fees, and security before you sign up.')+f'''
<section class="wrap"><div class="disclose"><b>Referral disclosure.</b> Some links on this page may be referral links. If you sign up through one, we may get a reward at no extra cost to you. Referral links are always labeled “referral link.” A listing is not a recommendation. Not financial advice. DYOR.</div>
<div class="checks"><h3>Before you sign up</h3><ul><li>Type the official address yourself; don’t click ads.</li><li>Turn on an authenticator app (not SMS) for 2-factor.</li><li>Check it serves your state.</li><li>Move long-term savings to your own wallet.</li></ul></div>
<div class="grid">{xc}</div></section>''')

# LEGAL (Terms + Disclaimer) — added 2026-10-17, same format as hwhgems.com. Plain-English draft; lawyer review recommended.
def lp(h,body): return f'<section class="wrap prose">{body}</section>'
pages['terms.html']=page('terms.html','Terms of Use','Terms of use for Crypto Curated.',hero('Legal','Terms of Use','Please read these before using the site.')+lp('','''
<p>All content on this site is © 2026 Bhavesh Patel. You may read it and share links to it for personal, non-commercial use.</p>
<p><b>Education only.</b> Crypto Curated is an education site. Nothing on it is financial, investment, tax or legal advice. Please read the full <a href="/disclaimer">Disclaimer</a>.</p>
<p><b>No scraping.</b> You may not use bots, scrapers, crawlers or other automated tools to copy, collect or republish content from this site, and you may not use it to train or feed AI models, without written permission. Copied content may be reported and removed under the DMCA.</p>
<h2>Copyright and reuse</h2>
<p>All original material on this site, including the guides and explainers, the selection and arrangement of experts, tools, exchanges and resources, and all descriptions, summaries and commentary, is © 2026 Bhavesh Patel and protected by copyright. All rights reserved.</p>
<p>Without written permission, you may not copy, reproduce, translate into any language, republish or redistribute this content, in whole or in part, including as a copy of the curated lists, and you may not use it to train, fine-tune or feed AI systems, bots or scrapers.</p>
<p><b>Brief quotes are fine</b> if you credit Crypto Curated and link back to <a href="https://cryptocurated.com">cryptocurated.com</a>.</p>
<p>Names, logos and content of the third-party experts, projects, tools and exchanges we link to belong to their owners. A listing is not an endorsement.</p>
<p>To report misuse or ask for permission: contact details will be posted on this site soon.</p>
<h2>Changes</h2><p>These terms may change at any time. Continuing to use the site means you accept the current version.</p>
'''))
pages['disclaimer.html']=page('disclaimer.html','Disclaimer','Education only. Not financial or investment advice.',hero('Legal','Disclaimer','Education only. Not financial or investment advice. Last updated October 17, 2026.')+lp('','''
<h2>1. Education only</h2><p>Crypto Curated, including this website and any posts or messages we publish (the "Content"), is for general education only. It explains how crypto works and points to experts, tools and resources picked by the curator. It is a learning shelf, not a trading service.</p>
<h2>2. Not financial or investment advice</h2><p>Nothing in the Content is financial, investment, tax, accounting or legal advice, or a recommendation or offer to buy, sell or hold any cryptocurrency, token, security or other asset. There are no coin tips, price targets or signals here.</p>
<h2>3. Not a financial professional</h2><p>The curator is not a licensed financial adviser, broker, dealer, accountant or attorney. Talk with a qualified, licensed professional who knows your situation before making any financial, tax or legal decision.</p>
<h2>4. Crypto is volatile and can go to zero</h2><p>Cryptocurrencies and other digital assets are highly volatile, may be lightly regulated, and can lose all of their value. You can also lose funds through scams, hacks, lost keys, smart-contract bugs or exchange failures. Past performance does not predict future results. Never invest more than you can afford to lose.</p>
<h2>5. Do your own research</h2><p>Do your own research (DYOR) and verify everything yourself before you act. Type official website addresses yourself; look-alike sites and fake support accounts are common.</p>
<h2>6. Holdings and conflicts</h2><p><b>I may own some of the assets discussed on this site. Nothing here is a recommendation to buy or sell; this is education, not investment advice.</b> The curator, his family or his businesses may own, buy or sell assets mentioned in the Content, before or after it is published. For privacy and safety we do not disclose specific holdings, amounts or positions, so you should assume a conflict may exist. Referral or affiliate links, if any, are always labeled. A listing is not an endorsement.</p>
<h2>7. No guarantee of accuracy</h2><p>Crypto changes fast. Prices, fees, features, yields, rules and availability mentioned may be out of date or wrong. We do not guarantee that the Content is accurate, complete or current.</p>
<h2>8. Third-party links</h2><p>Many items link to third-party websites, experts, apps, wallets and exchanges. We do not control them, are not responsible for them, and do not endorse their opinions, products or security. Using them is at your own risk and under their terms.</p>
<h2>9. Your decisions are your own</h2><p>You are solely responsible for your decisions and for how you use the Content. Any reliance on it is at your own risk.</p>
<h2>10. No warranty and limitation of liability</h2><p>The Content is provided "as is" and "as available," without warranties of any kind. To the fullest extent the law allows, the curator and Crypto Curated are not liable for any loss or damage, including financial loss or lost profits, arising from your use of or reliance on the Content or any linked site.</p>
<h2>11. Personal views</h2><p>Views are the curator's own and do not represent any employer, hospital, practice or other organization.</p>
<h2>12. Age</h2><p>This site is intended for adults 18 and older.</p>
<h2>13. Changes</h2><p>We may update this disclaimer and the <a href="/terms">Terms</a> at any time by posting a new version here.</p>
'''))
exec(open('sections.py').read())
exec(open('learn_pages.py').read())
exec(open('conferences.py').read())
shutil.rmtree('dist',ignore_errors=True);os.makedirs('dist')
for k,v in pages.items():
    v=re.sub(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="https://cryptocurated.com/'+('' if k=='index.html' else k[:-5])+'">',v)
    os.makedirs(os.path.dirname('dist/'+k) or 'dist',exist_ok=True); open('dist/'+k,'w').write(v)
open('dist/404.html','w').write(re.sub(r'<meta name="robots"[^>]*><link rel="canonical"[^>]*>','<meta name="robots" content="noindex">',page('','Page not found','',hero('404','Page not found.','That page isn’t on the shelf. <a href="/">Go home</a>.'))))
shutil.copy('style.css','dist/style.css')
open('dist/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#7c3aed"/><stop offset="1" stop-color="#f59e0b"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#g)"/><text x="32" y="42" font-family="Arial" font-weight="900" font-size="26" text-anchor="middle" fill="#fff">CC</text></svg>')
AIB=['GPTBot','ChatGPT-User','OAI-SearchBot','CCBot','ClaudeBot','anthropic-ai','Google-Extended','Applebot-Extended','PerplexityBot','Bytespider','Amazonbot','meta-externalagent','FacebookBot','Diffbot','cohere-ai','Omgilibot','ImagesiftBot','AhrefsBot','SemrushBot','MJ12bot','DotBot']
open('dist/robots.txt','w').write(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'robots.prod.txt')).read())  # 2026-10-21: AI search bots allowed, training bots blocked (Bhavesh OK)
shutil.copy('app.js.src','dist/app.js')
d=datetime.date.today().isoformat()
open('dist/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://cryptocurated.com/{"" if k=="index.html" else k[:-5]}</loc><lastmod>{d}</lastmod></url>' for k in pages)+'</urlset>\n')
open('dist/_headers','w').write("/*\n  Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; form-action 'none'; base-uri 'none'; frame-ancestors 'none'\n  Strict-Transport-Security: max-age=31536000\n  X-Frame-Options: DENY\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n")
print('exchanges missing referral:',missing); print({k:len(v) for k,v in pages.items()}, 'experts',len(ex))
