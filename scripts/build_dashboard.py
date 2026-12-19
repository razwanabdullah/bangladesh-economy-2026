"""Builds dashboard/index.html: embeds the three CSVs into the page template (dashboard/page.html).
Run from the repository root: python scripts/build_dashboard.py dashboard/index.html"""
import csv,json,re,sys
import os
D=os.path.join(os.path.dirname(__file__),'..')+'/'
def rows(p): return list(csv.DictReader(open(D+p)))
data={'ind':rows('data/indicators.csv'),'fc':rows('data/forecasts_fy27.csv'),'ratings':rows('data/credit_ratings.csv')}
page=open(D+'dashboard/page.html').read()
page=re.sub(r'<meta name="dash-[^>]*>\n','',page)
tokens='''
:root{--font-anthropic-sans:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;--font-anthropic-serif:"Source Serif 4",Georgia,serif;
--color-fg:#191919;--color-fg-muted:#5f6368;--color-bg:#ffffff;--color-panel:#ffffff;--color-border-line:#e6e8eb;--color-ok:#0a8a4a;--color-warn:#b26b00;--color-bad:#c62828;
--cds-font-size-caption:12px;--cds-font-size-body:14px;--cds-font-size-heading:19px;--cds-font-size-title:30px;--cds-font-weight-medium:600;
--cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:14px;--cds-gap-lg:22px;--cds-gap-xl:32px;--cds-pad-md:12px;--cds-pad-lg:18px;--cds-pad-xl:28px;--cds-radius:12px;
--cds-chart-muted:#9aa4b2;--cds-chart-grid:#eef0f3;--cds-chart-axis:#c9ced6;--cds-chart-reference:#7a828e;--cds-text-secondary:#5f6368;
--cds-surface-popover:#ffffff;--cds-border:#dfe2e6;--cds-shadow-popover:0 6px 24px rgba(0,0,0,.12);}
@media (prefers-color-scheme:dark){:root{--color-fg:#ececec;--color-fg-muted:#a6abb3;--color-bg:#111317;--color-panel:#181b20;--color-border-line:#2a2f37;--cds-chart-grid:#23272e;--cds-chart-axis:#3a404a;--cds-text-secondary:#a6abb3;--cds-surface-popover:#1f2329;--cds-border:#333943;--color-ok:#3ccf87;--color-bad:#ff6b6b;--color-warn:#f2a600}}
html,body{margin:0;background:var(--color-bg)}
#dash-root{max-width:1180px;margin:0 auto;padding:24px 20px 48px}
.bd-src{margin-top:16px} .bd-src a{color:inherit}
'''
shim = r'''
(function(){
const DATA=%s;
const calcs={},draws={};
const colors=['#257DE0','#F47230','#00B894','#F2A600','#EE7FAC','#6A4CE2'];
function vis(el){return !el.closest('[hidden]');}
function run(name){(draws[name]||[]).length;document.querySelectorAll('[data-draw="'+name+'"]').forEach(el=>{if(vis(el)&&draws[name])try{draws[name](el)}catch(e){console.error(e)}});}
function all(){Object.keys(draws).forEach(run);}
window.dash={
 colors,
 data(id){if(DATA[id])return {status:'ok',data:DATA[id]};if(calcs[id])return {status:'ok',data:calcs[id]};return {status:'missing',data:[]};},
 calc(id,o){calcs[id]=o.fn(...o.inputs.map(i=>DATA[i]));},
 draw(name,fn){if(fn){draws[name]=fn;queueMicrotask(()=>run(name));}else run(name);},
 onData(fn){fn();}, setLink(id){history.replaceState(null,'','#'+id);}, params(){return {};}
};
let w=innerWidth;addEventListener('resize',()=>{if(Math.abs(innerWidth-w)>4){w=innerWidth;all();}});
new MutationObserver(m=>{if(m.some(x=>x.attributeName==='hidden'&&!x.target.hidden))all();}).observe(document.documentElement,{attributes:true,subtree:true,attributeFilter:['hidden']});
})();
''' % json.dumps(data)
# sources list
srcs=sorted({r['source_url'] for k in ('ind','fc','ratings') for r in data[k]})
srchtml='<details class="bd-note bd-src"><summary>All source links ('+str(len(srcs))+')</summary><ul class="bd-list">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{re.sub(r"^https?://(www\.)?","",u)[:90]}</a></li>' for u in srcs)+'</ul></details>'
page=page.replace('<p class="bd-foot">', srchtml+'\n  <p class="bd-foot">')
page=page.replace('Every row\'s source link is in Sources beside the page.','Every figure links to its source in the list at the foot of this page.')
title='Bangladesh economy 2026: review and FY27 outlook'
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Razwan Abdullah</title>
<meta name="description" content="Interactive dashboard of Bangladesh's economy in 2026: growth, inflation, remittances, reserves, banking, the FY27 budget and forecasts for FY27. Public data, every figure sourced.">
<meta property="og:title" content="{title}"><meta property="og:image" content="https://razwanabdullah.github.io/projects/bdecon-overview.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Source+Serif+4:wght@400&display=swap" rel="stylesheet">
<style>{tokens}</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>
<script>{shim}</script>
</head><body><div id="dash-root">
{page}
</div></body></html>'''
out=sys.argv[1]; open(out,'w').write(html); print(out,len(html))
