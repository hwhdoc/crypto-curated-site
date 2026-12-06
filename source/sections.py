# ---- Section tree (single source of truth). Add sub-sub-sections via "children": [...] on any node.
# A node's content: list of blocks. Block kinds: ('hub', section_name, filter_fn) items from BITCOIN_HUB.md,
# ('cards', [dict(name,desc,url)]) hand-curated from cryptoverse files, ('experts', tag), ('html', str).
# Empty content => clean "Coming soon" stub.
def C(name,desc,url,caution=False): return dict(name=name,desc=desc,url=url,why='',caution=caution)
SOLX={l.split('**')[1].split(' (')[0] for l in section('Experts').split('#### Solana experts')[-1].splitlines() if l.startswith('- **')} if '#### Solana experts' in section('Experts') else set()
def exp_tags(it):
    l=next((x for x in H.splitlines() if x.startswith('- **'+it['name'][:25])),'')+' '+it['desc']
    t=set()
    if re.search(r'Bitcoin|BTC|Lightning|Saylor|sats',l): t.add('btc')
    if re.search(r'Ethereum|\bETH\b|EVM|Base\b|L2|rollup|EigenLayer',l): t.add('ethereum')
    if re.search(r'Solana',l) or it['name'].split(' (')[0] in SOLX: t.add('solana')
    if re.search(r'DeFi|lending|Aave|Morpho|Uniswap',l): t.add('defi')
    if re.search(r'NFT',l): t.add('nfts')
    if re.search(r'tokeniz|RWA|real-world',l,re.I): t.add('rwa')
    if re.search(r'stablecoin|USDC|USDT',l,re.I): t.add('stablecoins')
    return t
EXPERTS=items('Experts')
for it in EXPERTS: it['tags']=exp_tags(it)
def walletsel(f): return [i for i in items('Wallets / how to store') if f(i)]
btcw=walletsel(lambda i:'Safe' not in i['name'])
ethw=walletsel(lambda i:'Safe' in i['name'])
exch=items('Exchanges / how to buy')
dex=[i for i in exch if 'Uniswap' in i['name']]; cex=[i for i in exch if 'Uniswap' not in i['name']]
L1BASICS=items('Basics')
TOOLS_BTC=[C('mempool.space','Open-source Bitcoin explorer for the mempool, fees and blocks. The beginner “see the network” tool.','https://mempool.space/'),
 C('Clark Moody Bitcoin Dashboard','Free single-page snapshot of the Bitcoin network and economy. No account needed.','https://bitcoin.clarkmoody.com/dashboard/'),
 C('Glassnode','On-chain and market data studio used by research desks. Paid tiers exist.','https://glassnode.com/'),
 C('Checkonchain (James Check)','Bitcoin on-chain education newsletter, free and paid layers.','https://newsletter.checkonchain.com/')]
TOOLS_MULTI=[C('DefiLlama','Free public dashboard for DeFi TVL, fees and chain rankings.','https://defillama.com/'),
 C('Token Terminal','On-chain fundamentals: protocol fees, revenue and financial-statement-style metrics.','https://tokenterminal.com/'),
 C('Dune','Public SQL dashboards for on-chain data. Browsing community dashboards is free.','https://dune.com/')]
ZEST=[C('Zest Protocol','Bitcoin collateral vaults: deposit native BTC into a self-custodial vault on Bitcoin and borrow USDC. Early-stage; smart-contract risk.','https://x.com/TimDraper/status/2102776784433594874',True)]
COINCORNER=[C('CoinCorner Vault (with AnchorWatch)','Multi-sig, multi-jurisdiction BTC custody from a CoinCorner account; insurance underwritten via Lloyd’s (company claim).','https://www.coincorner.com/vault')]
DEFI_LEARN=[C('Morpho Midnight: fixed-rate borrowing','~20 min hands-on walkthrough by defi_milos (PickDeFi), incl. the DeFiSaver integration.','https://x.com/defi_milos/status/2092928488718151937',True),
 C('Derive: options basics and a hedge','Options UI, a call-spread example and a hedge idea, by defi_milos (PickDeFi). Options are advanced and risky.','https://x.com/defi_milos/status/2105266980966019455',True)]
DEFI_RESEARCH=[C('The DeFi Report (Michael Nadeau)','DeFi fundamentals research; free posts plus paid TDR Pro.','https://thedefireport.io/')]
RWA_NEWS=[C('Raoul Pal: “Everything Will Be a Token”','Long-form essay on tokenization of assets.','https://x.com/RaoulGMI/status/2102439934325891385'),
 C('CFTC Chairman Selig on on-chain markets','Regulator says rules are being upgraded for on-chain systems, tokenization and 24/7 trading. Direction, not final rules.','https://x.com/ChairmanSelig/status/2102824559376531537'),
 C('Coin Bureau: mass tokenization','How big tokenization could get, explained.','https://x.com/coinbureau/status/2103152482599989541')]
CLIPBOARD_NEWS_HTML='''<div class="prose">
<h3>Bitcoin developers aim for post-quantum upgrade proposals by the end of January</h3>
<p>On Dec 3, 2026, nine long-time Bitcoin developers said they are making post-quantum signatures their top priority, and that they intend to have a set of proposals ready by the end of January 2027. The proposals would cover a new signature method designed to stand up to future quantum computers, how it would fit into Bitcoin Script, and at least one new type of Bitcoin address. They signed as individuals, not on behalf of any project, and said any change would still be reviewed in public and would depend on Bitcoin’s users, like any other proposal.</p>
<p>They were careful to add: “We are not aware of any concrete attacks, and have no non-public information, but feel the time to act is now.” Work on this had already been under way; they said this week’s news, including a U.S. government advisory on Dec 2, raised the priority and sped up the timeline. In a joint statement the same day, U.S. officials said recent discoveries “do not present an immediate and widespread threat.”</p>
<p><b>What to know</b></p>
<ul>
<li>Nobody reputable will email, text, or message you asking you to move coins to a “quantum-safe” wallet, or ask for your seed phrase, private keys, or 2FA codes.</li>
<li>If a wallet or exchange later has a real upgrade step, it will come through its official app or website — not an unsolicited link.</li>
</ul>
<p>Sources: <a href="https://groups.google.com/g/bitcoindev/c/5f2hUqD60ic" rel="noopener" target="_blank">Joint statement on the Bitcoin development mailing list</a> · <a href="https://decrypt.co/384548/morning-minute-bitcoin-core-developers-promise-quantum-proposals-by-end-of-january" rel="noopener" target="_blank">Decrypt</a> · <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/" rel="noopener" target="_blank">ONCD, NSA and CISA joint statement</a></p>
<h3>Thursday was Bitcoin’s largest capitulation day on record</h3>
<p>On Thursday, Dec 3, 2026, Bitcoin holders realized about $4 billion in losses, according to data platform Glassnode, as reported by CNBC. Glassnode called it Bitcoin’s “largest capitulation day ever,” above the previous peak of about $3.2 billion in June 2022. “Realized losses” means coins that moved on Thursday did so below the price those holders had paid — not the drop in Bitcoin’s overall market value. CNBC also reported that Friday morning Bitcoin traded below $50,000 for the first time in about two years, as markets reacted to this week’s cryptography news. This is a record of what happened, not a recommendation to buy or sell.</p>
<p>Sources: <a href="https://www.cnbc.com/2026/12/04/bitcoin-price-today-quantum-fears.html" rel="noopener" target="_blank">CNBC</a> (quoting Glassnode)</p>
<h3>Clipboard swapper hit 178 big websites</h3>
<p>On Nov 16, 2026, hackers slipped address-swapping code into Optimizely, a tool many large sites already use to test different versions of their pages. It ran on 178 organizations’ sites — not only crypto sites, but everyday ones like the BBC, Zoom and HSBC, plus Ledger. Once you had one of those tabs open, the code could swap a crypto address you copied from that page, or from somewhere else. The code has since been removed. Report URI counted about $7,000 reaching the attacker’s wallets; a later on-chain review put confirmed victim payments closer to $2,300.</p>
<p><b>How the trick works</b></p>
<ol>
<li>You copy a crypto address — from an affected page, or from somewhere else while that tab is still open.</li>
<li>The code quietly replaces it with the thief’s address.</li>
<li>You paste without noticing, and the money would go to the thief.</li>
</ol>
<p><b>What to do</b></p>
<ul>
<li>After you paste, check that the first and last few characters match the address you meant to copy.</li>
<li>For a big transfer, send a small test amount first.</li>
</ul>
<p>Sources: <a href="https://report-uri.ghost.io/worlds-largest-brands-infected-with-malware-via-optimizely/" rel="noopener" target="_blank">Scott Helme, Report URI</a> · <a href="https://x.com/Scott_Helme/status/2122422157959471456" rel="noopener" target="_blank">Helme on X</a> · <a href="https://x.com/intangiblecoins/status/2122517237668196380" rel="noopener" target="_blank">Alex Thorn on X</a></p>
</div>'''
CLIPBOARD_NEWS_SOURCES=[C('Bitcoin development mailing list','Joint statement: nine developers intend to have post-quantum upgrade proposals ready by the end of January 2027.','https://groups.google.com/g/bitcoindev/c/5f2hUqD60ic'),
 C('Decrypt','Coverage of the developers’ January 2027 proposal timeline.','https://decrypt.co/384548/morning-minute-bitcoin-core-developers-promise-quantum-proposals-by-end-of-january'),
 C('ONCD, NSA and CISA','Joint statement that recent cryptography discoveries do not present an immediate and widespread threat.','https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/'),
 C('CNBC','Report that Glassnode called Dec 3 Bitcoin’s largest capitulation day ever, with about $4 billion in realized losses.','https://www.cnbc.com/2026/12/04/bitcoin-price-today-quantum-fears.html'),
 C('Scott Helme, Report URI','The write-up of the Optimizely supply-chain attack that put a clipboard swapper on 178 organizations\' sites.','https://report-uri.ghost.io/worlds-largest-brands-infected-with-malware-via-optimizely/'),
 C('Scott Helme on X','Original thread tracking the breach.','https://x.com/Scott_Helme/status/2122422157959471456'),
 C('Alex Thorn on X','On-chain follow-up of payments to the attacker\'s wallets.','https://x.com/intangiblecoins/status/2122517237668196380')]
STABLE_PROD=[C('Lightspark Cards','Stablecoin-backed card issuance infrastructure in partnership with Visa (Lightspark, CEO David Marcus).','https://docs.lightspark.com/')]
def S(id,title,*blocks,intro='',children=None): return dict(id=id,title=title,blocks=list(blocks),intro=intro,children=children or [])
TREE=[
 dict(id='btc',title='BTC',name='Bitcoin',color='t4',blurb='The original. Basics, wallets, exchanges, and Bitcoin-native tools.',subs=[
  S('overview','Overview / Layer 1',('cards',L1BASICS),intro='Bitcoin is the base layer (Layer 1): digital money with no central issuer and a fixed ~21M supply.'),
  S('layer2','Layer 2s',intro='Lightning and other layers built on top of Bitcoin for faster, cheaper payments.'),
  S('exchanges','Exchanges',('html','<p class="muted">Where to buy. Full list with checks and the referral disclosure is on the <a href="/exchanges">Exchanges page</a>.</p>'),('cards',cex)),
  S('wallets','Wallets',('html','<p class="muted">The seed phrase <b>is</b> the money. Buy hardware only direct from the maker.</p>'),('cards',btcw),('cards',COINCORNER)),
  S('lending','Lending & Borrowing',('cards',ZEST),intro='Borrowing against BTC can get you liquidated if the price drops. Advanced, high risk.'),
  S('experts','Experts',('experts','btc')),
  S('tools','Tools',('cards',TOOLS_BTC)),
  S('news','News',('html',CLIPBOARD_NEWS_HTML),('cards',CLIPBOARD_NEWS_SOURCES)),
 ]),
 dict(id='ethereum',title='Ethereum',name='Ethereum',color='t1',blurb='Smart contracts, Layer 2s, and the EVM world.',subs=[
  S('overview','Overview'),S('layer2','Layer 2s'),S('wallets','Wallets',('cards',ethw)),
  S('staking','Staking'),S('experts','Experts',('experts','ethereum')),S('tools','Tools',('cards',[TOOLS_MULTI[0],TOOLS_MULTI[2]])),S('news','News')]),
 dict(id='solana',title='Solana',name='Solana',color='t2',blurb='High-speed chain: ecosystem, wallets, and the people building it.',subs=[
  S('overview','Overview'),S('wallets','Wallets'),S('defi','DeFi on Solana'),S('experts','Experts',('experts','solana')),S('tools','Tools'),S('news','News')]),
 dict(id='defi',title='DeFi',name='DeFi',color='t3',blurb='Lending, borrowing, swaps and options without a bank. Advanced.',subs=[
  S('overview','Overview',intro='DeFi = financial apps run by code on blockchains. No support desk, so mistakes are final. Start tiny.'),
  S('lending','Lending & Borrowing',('cards',[DEFI_LEARN[0]])),S('dex','DEXs (swaps)',('cards',dex)),
  S('options','Options & Derivatives',('cards',[DEFI_LEARN[1]])),S('experts','Experts',('experts','defi')),
  S('tools','Tools & Research',('cards',TOOLS_MULTI+DEFI_RESEARCH)),S('news','News')]),
 dict(id='nfts',title='NFTs',name='NFTs',color='t2',blurb='Digital ownership, collectibles and what is left after the hype.',subs=[
  S('overview','Overview'),S('marketplaces','Marketplaces'),S('experts','Experts',('experts','nfts')),S('news','News')]),
 dict(id='rwa',title='RWA',name='Real-World Assets',color='t4',blurb='Tokenized treasuries, stocks and real estate on-chain.',subs=[
  S('overview','Overview'),S('treasuries','Tokenized Treasuries'),S('experts','Experts',('experts','rwa')),S('news','News',('cards',RWA_NEWS))]),
 dict(id='stablecoins',title='Stablecoins',name='Stablecoins',color='t3',blurb='Dollar-pegged tokens: how they work and where they are used.',subs=[
  S('overview','Overview'),S('products','Cards & Payments',('cards',STABLE_PROD)),S('experts','Experts',('experts','stablecoins')),S('news','News')]),
]
def xcard(it):
    h=handle(it['name']); xtra=f'<a class="xh" href="https://x.com/{h}" target="_blank" rel="noopener">@{h}</a>' if h else ''
    return card(dict(it,name=re.sub(r'\s*\(@\w+\)','',it['name'])),'',xtra)
def render_blocks(n):
    out=''
    for b in n['blocks']:
        if b[0]=='cards' and b[1]: out+='<div class="grid">'+''.join(card(i) for i in b[1])+'</div>'
        elif b[0]=='experts':
            ex=[i for i in EXPERTS if b[1] in i['tags']]
            if ex: out+=f'<p class="muted">{len(ex)} people. See all on the <a href="/experts">Experts page</a>.</p><div class="grid">'+''.join(xcard(i) for i in ex)+'</div>'
        elif b[0]=='html': out+=b[1]
    return out
def has_content(n): return bool(render_blocks(n).replace('<p class="muted">','').strip()) and any(b[0]!='html' and (b[1] if b[0]=='cards' else [i for i in EXPERTS if b[1] in i['tags']]) for b in n['blocks'])
def stub(): return '<div class="soon"><span>🛠️</span><div><b>Coming soon.</b><p>We’re still hand-picking this shelf. Nothing listed until it’s verified.</p></div></div>'
def node_html(n,sec,depth=2):
    body=(f'<p class="lead2">{e(n["intro"])}</p>' if n['intro'] else '')+(render_blocks(n) if has_content(n) else (render_blocks(n) if any(b[0]=='html' for b in n['blocks']) and False else '')+stub())
    kids=''.join(node_html(c,sec,min(depth+1,4)) for c in n['children'])
    return f'<section class="sub" id="{sec}-{n["id"]}"><h{depth}>{e(n["title"])}</h{depth}>{body}{kids}</section>'
def side_links(nodes,sec,lvl=0):
    return '<ul>'+''.join(f'<li><a href="#{sec}-{n["id"]}">{e(n["title"])}{"" if has_content(n) else " <small>soon</small>"}</a>{side_links(n["children"],sec,lvl+1) if n["children"] else ""}</li>' for n in nodes)+'</ul>'
def side_opts(nodes,sec,lvl=0):
    return ''.join(f'<option value="#{sec}-{n["id"]}">{"— "*lvl}{e(n["title"])}</option>'+side_opts(n['children'],sec,lvl+1) for n in nodes)
for sc in TREE:
    fn=sc['id']+'.html'; sid=sc['id']
    body=hero(sc['title'],e(sc['name']),e(sc['blurb']))+f'''<div class="wrap layout"><aside class="side"><label class="sidesel"><span>Jump to section</span><select onchange="location.hash=this.value">{side_opts(sc['subs'],sid)}</select></label>
<nav class="sidenav" aria-label="{e(sc['name'])} sections"><b>{e(sc['name'])}</b>{side_links(sc['subs'],sid)}</nav></aside><div class="content">{''.join(node_html(n,sid) for n in sc['subs'])}</div></div>'''
    pages[fn]=page(fn,sc['name'],f'Hand-picked {sc["name"]} resources: '+', '.join(n['title'] for n in sc['subs'])+'.',body)
def count(sc): return sum(has_content(n) for n in sc['subs'])
HOME_SECTIONS='<section class="wrap"><h2>Explore by topic</h2><div class="tiles secs">'+''.join(f'<a class="tile {sc["color"]}" href="/{sc["id"]}"><span>{e(sc["title"])}</span><h3>{e(sc["name"])}</h3><p>{e(sc["blurb"])}</p><small class="cnt">{count(sc)} of {len(sc["subs"])} shelves stocked</small></a>' for sc in TREE)+'<a class="tile t1" href="/learn"><span>Start here</span><h3>Learn the basics</h3><p>Eight short steps before you buy anything.</p></a></div></section>'
pages['index.html']=pages['index.html']()
