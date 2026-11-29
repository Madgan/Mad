# rebuild 4 (after critic cycle 4): receipts on one clock, episode clocks, desktop margin
import re, sys
P = 'designer/index.html'; s = open(P, encoding='utf-8').read()
def sub(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: sys.exit('count %d != %d for: %s' % (c, n, old[:80]))
    s = s.replace(old, new)

# ---- 1. receipts: TICK 200; the PDF sent 0 / delivered 200 / read 400
sub("tick=3,tickT=[],TICK=260;", "tick=3,tickT=[],TICK=200;")
sub("two grey and \"delivered\" 260 ms later, two blue and \"read\" at 520 ms", "two grey and \"delivered\" 200 ms later, two blue and \"read\" at 400 ms")

# ---- 2. episode clocks: each night has its own sample times (asker, then his read receipt)
def sect(sid):
    a = s.index('<section id="%s"' % sid); b = s.index('</section>', a); return a, b
times = {'reports': ('23:12', '23:14'), 'import': ('21:04', '21:06'), 'pro': ('21:15', '21:17'), 'pricing': ('21:24', '21:25')}
for sid, (ask, rd) in times.items():
    a, b = sect(sid); t = s[a:b]
    assert t.count('<span class="mt" data-clock>23:02</span>') == 1, sid
    t = t.replace('<span class="mt" data-clock>23:02</span>', '<span class="mt">%s</span>' % ask)
    assert t.count('<span class="tm tn">23:41</span>') == 1, sid
    t = t.replace('<span class="tm tn">23:41</span>', '<span class="tm tn">%s</span>' % rd)
    s = s[:a] + t + s[b:]
# the plans receipt gets the delivered word, like the PDF
a, b = sect('pricing'); t = s[a:b]
old = '<span class="w-sent"><span class="zh">已发出</span><span class="en">Sent</span></span>'
assert t.count(old) == 1
t = t.replace(old, old + '<span class="w-deliv"><span class="zh">已送达</span><span class="en">Delivered</span></span>')
o2 = '<div class="msg out attach" data-state="read" data-beat="pricing">'
assert t.count(o2) == 1
t = t.replace(o2, '<div class="msg out attach" id="plans-msg" data-state="read" data-beat="pricing">')
s = s[:a] + t + s[b:]

# JS: drop the [data-clock] stamping and the four visibility timers; one clocked receipt (the plans) cuts the last line
sub("var stampEls=$$('[data-stamp]'),clockEls=$$('[data-clock]'),elapsedEl=$('.elapsed'),composer=$('.composer');",
    "var stampEls=$$('[data-stamp]'),elapsedEl=$('.elapsed'),composer=$('.composer');")
sub("  for(i=clockEls.length-1;i>=0;i--){r=clockEls[i].getBoundingClientRect();if(r.top<vh&&r.bottom>0){clockEls[i].textContent=hm(new Date());clockEls.splice(i,1)}}\n", "")
i0 = s.index("  /* the last line is cut as it comes on screen"); i1 = s.index("var ticking=false;")
s = s[:i0] + r"""}
/* The last line. It is cut on the frame the plans receipt turns read (below), never on its own. */
function elapsedCut(){
  if(!elapsedEl)return;var n=new Date(),sec=Math.max(1,Math.round((n-T_LOAD)/1000)),m=Math.floor(sec/60),s2=sec%60;
  elapsedEl.innerHTML='<span class="ck">'+hms(n)+'</span>'+B('你在这页待了 '+(m?m+' 分 ':'')+s2+' 秒。轮到你回了。','You have been on this page for '+(m?m+' min ':'')+s2+' s. Your turn to reply.');elapsedEl=null;
}
/* One more receipt on a clock: the plans. The report, the old files and the token stand at read from the first frame,
   with read times from their own night. The plans stand at one grey tick and "sent" until the file bar has been wholly
   on screen; then two grey and "delivered" 200 ms later, two blue and "read" at 400 ms, and on that same frame the last
   line is cut: he read your price, now your turn. A receipt already on or above the screen when the page opens, or gone
   past the top unseen, is read at once (and the line with it). Reduced motion and no script: read from the first frame. */
var plans=$('#plans-msg'),pst=$('.st',plans),pT=[],pDone=false;
function plansRead(){pDone=true;plans.setAttribute('data-state','read');elapsedCut()}
function receipts(){
  if(pDone||pT.length)return;
  var vh=window.innerHeight,r=pst.getBoundingClientRect();
  if(RM){if(r.top<vh&&r.bottom>0)plansRead();return}
  if(r.bottom<52||(BOOT&&r.top<vh)){plansRead();return}
  if(r.top>=52&&r.bottom<=vh)pT=[setTimeout(function(){plans.setAttribute('data-state','delivered')},TICK),setTimeout(plansRead,2*TICK)];
}
if(!RM)plans.setAttribute('data-state','sent');
""" + s[i1:]

# ---- 3. desktop margin at 1120 and up: a wider lane, the notes in the page's voice, each night's chip in the margin
def k(n):  # a px length measured on a 480 px lane, scaled to clamp(480px,40vw,580px)
    return 'clamp(%gpx,%.3fvw,%.1fpx)' % (n, n / 480 * 40, n * 580 / 480)
rows = {}
for sid in ['story', 'reports', 'import', 'pro', 'pricing']:
    m = re.search(r'  #%s \.notice\{--rows:([^}]*)\}' % sid, s); rows[sid] = m.group(1)
def scale_rows(v):
    return re.sub(r'(?<![\w.])(\d+)px', lambda m: k(int(m.group(1))), v)
wide = "\n".join('  #%s .notice{--rows:%s}' % (sid, scale_rows(v)) for sid, v in rows.items())
L = 'clamp(480px,40vw,580px)'
sub("""@media (min-width:1120px){
  .tc>.notice,.tail>.elapsed{font-size:18px;line-height:1.6}
  .tail>.elapsed{min-height:94px}""", """@media (min-width:1120px){
  /* rebuild 4: the lane widens with the screen so the product carries more of it; the margin speaks at the page's size,
     and each night's date chip stands in it, large, at the height of its cut */
  .tc,footer .col{grid-template-columns:minmax(0,1fr) minmax(0,%(L)s)}
  .stage{font-size:calc((%(L)s - 24px) / 33.4)}
  .story-stage{font-size:calc(%(L)s / 35.8)}
  .tc>.notice,.tail>.elapsed{font-size:clamp(21px,1.72vw,24px);line-height:1.45;font-weight:500;letter-spacing:-.005em}
  .nt,.tail>.elapsed{padding-right:max(0px,100%% - 22rem)}
  .nt .ck,.tail>.elapsed .ck{font-size:13px;font-weight:400;letter-spacing:0}
  .tail>.elapsed{min-height:120px}
  .date-chip{left:calc(50%% - min(1120px,100%% - 64px) / 2);top:46px;transform:none;padding:6px 20px 8px;border-radius:8px;font:700 clamp(34px,3vw,44px)/1.1 var(--f-page);letter-spacing:-.01em}
  .date-chip .en{font-size:.8em}
%(wide)s""" % {'L': L, 'wide': wide})
open(P, 'w', encoding='utf-8').write(s); print('ok')
