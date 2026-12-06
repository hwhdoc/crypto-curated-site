# Conferences page (soft launch 2026-10-19). Source of truth: /workspace/CRYPTO_CONFERENCES.md "Confirmed" section only.
# Rolling list: an event drops off automatically once its end date has passed (rebuild = refresh).
import datetime as _dt
_C=open('/workspace/CRYPTO_CONFERENCES.md').read()
_conf=_C.split('## Confirmed',1)[1].split('\n---',1)[0]
_MON={m:i+1 for i,m in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December'])}
def _end(d):
    yrs=re.findall(r'20\d\d',d); y=int(yrs[-1])
    ms=[(m,_MON[m]) for m in _MON if m in d]; mo=max(ms,key=lambda x:d.rfind(x[0]))[1]
    tail=d[d.rfind([m for m in _MON if _MON[m]==mo][0]):]
    days=[int(x) for x in re.findall(r'\b(\d{1,2})\b',tail.replace(str(y),''))]
    return _dt.date(y,mo,days[-1] if days else 28)
CONFS=[]
for blk in re.split(r'\n### \d+\. ',_conf)[1:]:
    g=lambda k:(re.search(r'\*\*'+k+r':\*\*\s*(.+)',blk) or [None,''])[1].strip()
    name=blk.splitlines()[0].split(' — ')[0].strip()
    dates,city,link,tag=g('Dates'),g('City'),g('Official link'),g('Chain tag')
    if not (dates and link): continue
    end=_end(dates)
    if end<_dt.date.today(): continue
    CONFS.append(dict(name=name,dates=dates,city=city,url=link,tag=tag.title() if tag!='general' else 'General',end=end))
CONFS.sort(key=lambda c:c['end'])
_cc=''.join(f'<article class="card" data-s="{e((c["name"]+" "+c["city"]+" "+c["tag"]).lower())}" data-t="{e(c["tag"])}"><div class="ct"><h3>{e(c["name"])}</h3><span class="pill">{e(c["tag"])}</span></div><p><b>{e(c["dates"])}</b><br>{e(c["city"])}</p><a class="go" href="{e(c["url"])}" rel="noopener" target="_blank">Official site ↗</a></article>' for c in CONFS)
_tags=sorted({c['tag'] for c in CONFS})
pages['conferences.html']=page('conferences.html','Crypto conferences','Upcoming crypto conferences with dates confirmed on the organizer’s own site.',hero('Conferences',f'{len(CONFS)} upcoming conferences.','Only events whose dates are posted on the organizer’s own site. Finished events come off the list. Always check the official page before you book; dates and venues can change.')+
 f'<section class="wrap">{finder(_tags,"Search, e.g. Bitcoin or Token2049")}<div class="grid">{_cc}</div>{EMPTY}<p class="muted small">Listing is not an endorsement or a paid placement. Last checked against official pages: {e(re.search(r"Checked:\s*([0-9-]+)",_C).group(1))}.</p></section>')
