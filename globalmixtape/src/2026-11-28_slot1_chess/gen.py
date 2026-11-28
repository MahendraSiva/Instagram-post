import os
B="/home/claude/build"
F="node_modules/@fontsource"
css=f"""
@font-face{{font-family:DMS;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2)}}
@font-face{{font-family:DMS;font-style:italic;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2)}}
@font-face{{font-family:Osw;font-weight:700;src:url({F}/oswald/files/oswald-latin-700-normal.woff2)}}
@font-face{{font-family:Osw;font-weight:500;src:url({F}/oswald/files/oswald-latin-500-normal.woff2)}}
@font-face{{font-family:JB;font-weight:500;src:url({F}/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2)}}
@font-face{{font-family:Int;font-weight:500;src:url({F}/inter/files/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Int;font-weight:700;src:url({F}/inter/files/inter-latin-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:#0e3b2c;font-family:Int;color:#f4ecd8;position:relative}}
.paper{{position:absolute;inset:34px;background:#f4ecd8;border-radius:6px;color:#0e3b2c;overflow:hidden;
 background-image:radial-gradient(rgba(14,59,44,.05) 1px,transparent 1px);background-size:14px 14px}}
.checker{{position:absolute;left:0;right:0;height:44px;
 background:repeating-conic-gradient(#0e3b2c 0 25%,#f4ecd8 0 50%) 0 0/44px 44px}}
.top{{top:0}} .bot{{bottom:0}}
.inner{{position:absolute;left:64px;right:64px;top:84px;bottom:84px}}
.tagrow{{display:flex;justify-content:space-between;align-items:center;font-family:JB;font-size:24px;letter-spacing:2px}}
.pill{{background:#c8392b;color:#fff;padding:8px 18px;border-radius:40px;font-family:Osw;font-weight:700;letter-spacing:3px;font-size:26px}}
.gold{{color:#b8860b}}
.h1{{font-family:DMS;font-size:104px;line-height:.98;letter-spacing:-1px}}
.h2{{font-family:DMS;font-size:76px;line-height:1.02}}
.kick{{font-family:Osw;font-weight:700;font-size:30px;letter-spacing:6px;text-transform:uppercase;color:#b8860b}}
.body{{font-size:30px;line-height:1.38}}
.brand{{position:absolute;left:64px;right:64px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-family:JB;font-size:22px;color:#0e3b2c}}
.brand .b{{display:flex;align-items:center;gap:12px;font-weight:500}}
.src{{font-size:20px;opacity:.8;max-width:640px;text-align:right}}
.counter{{font-family:Osw;font-weight:700;font-size:26px;letter-spacing:3px;background:#0e3b2c;color:#f4ecd8;padding:6px 16px;border-radius:4px}}
"""
icon='''<svg width="58" height="38" viewBox="0 0 58 38"><rect x="1.5" y="1.5" width="55" height="35" rx="5" fill="#0e3b2c"/><rect x="8" y="7" width="42" height="15" rx="3" fill="#f4ecd8"/>
<g fill="none" stroke="#0e3b2c" stroke-width="1.4"><circle cx="18" cy="14.5" r="5.5" fill="#7fc8a9"/><ellipse cx="18" cy="14.5" rx="2.3" ry="5.5"/><line x1="12.5" y1="14.5" x2="23.5" y2="14.5"/>
<circle cx="40" cy="14.5" r="5.5" fill="#7fc8a9"/><ellipse cx="40" cy="14.5" rx="2.3" ry="5.5"/><line x1="34.5" y1="14.5" x2="45.5" y2="14.5"/></g><path d="M14 36 l4-8 h22 l4 8" fill="#d4a72c"/></svg>'''
def brand(src=""):
    return f'<div class="brand"><div class="b">{icon}@theglobalmixtape</div><div class="src">{src}</div></div>'
def page(body,extra=""):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}{extra}</style></head><body><div class="paper"><div class="checker top"></div><div class="checker bot"></div>{body}</div></body></html>'

king=lambda fill,stroke: f'''<g fill="{fill}" stroke="{stroke}" stroke-width="5" stroke-linejoin="round">
<path d="M-8 -150 h16 v18 h18 v16 h-18 v14 h-16 v-14 h-18 v-16 h18z"/>
<path d="M-46 -96 q46 -26 92 0 l-10 40 h-72z"/>
<path d="M-34 -56 h68 l14 120 h-96z"/>
<rect x="-62" y="64" width="124" height="22" rx="6"/><rect x="-74" y="86" width="148" height="26" rx="8"/></g>'''

# Slide 1
s1=f'''<div class="inner">
<div class="tagrow"><span class="pill">TRENDING NOW</span><span>SAT 28 NOV 2026</span></div>
<div class="kick" style="margin-top:44px">World Chess Championship</div>
<div class="h1" style="margin-top:14px">The world title<br>is <i style="color:#c8392b">dead level.</i></div>
<div style="margin-top:40px;display:flex;align-items:center;justify-content:center;gap:0">
 <svg width="230" height="260" viewBox="-150 -170 300 300">{king("#f4ecd8","#0e3b2c")}</svg>
 <div style="background:#0e3b2c;color:#f4ecd8;border-radius:18px;padding:22px 34px;text-align:center;border:6px solid #d4a72c;box-shadow:0 10px 0 #0a2a1f">
  <div style="font-family:JB;font-size:22px;letter-spacing:3px;color:#d4a72c">AFTER 3 OF 14 GAMES</div>
  <div style="font-family:Osw;font-weight:700;font-size:128px;line-height:1;white-space:nowrap">1.5<span style="color:#d4a72c">–</span>1.5</div>
  <div style="font-family:Osw;font-weight:500;font-size:26px;letter-spacing:4px">GUKESH &nbsp;·&nbsp; SINDAROV</div>
 </div>
 <svg width="230" height="260" viewBox="-150 -170 300 300">{king("#0e3b2c","#0e3b2c")}<path d="M-20 -40 h40" stroke="#f4ecd8" stroke-width="4"/></svg>
</div>
<div class="body" style="margin-top:38px;font-size:34px;text-align:center">Two 20-year-olds. <b>$2.5 million.</b> One crown.<br>And <b style="color:#c8392b">Game 4 is TODAY.</b></div>
<div style="margin-top:34px;text-align:center"><span style="font-family:Osw;font-weight:700;font-size:40px;letter-spacing:6px;background:#d4a72c;color:#0e3b2c;padding:10px 30px;border-radius:8px">SWIPE ➜</span></div>
</div>{brand("1/5")}'''

def card(name,flag,lines,piece_fill):
    li="".join(f'<div style="display:flex;gap:14px;margin-top:16px"><span style="color:#c8392b;font-weight:700">♟</span><span>{l}</span></div>' for l in lines)
    return f'''<div style="flex:1;background:#fffaf0;border:4px solid #0e3b2c;border-radius:14px;padding:28px 28px 30px;box-shadow:8px 8px 0 #0e3b2c">
<div style="display:flex;align-items:center;gap:18px"><svg width="90" height="110" viewBox="-80 -160 160 280">{king(piece_fill,"#0e3b2c")}</svg>
<div><div style="display:flex;height:16px;width:120px;border-radius:3px;overflow:hidden;border:2px solid #0e3b2c">{flag}</div>
<div style="font-family:DMS;font-size:54px;line-height:1.05;margin-top:8px">{name}</div></div></div>
<div class="body" style="font-size:28px;line-height:1.32;margin-top:8px">{li}</div></div>'''
ind='<span style="flex:1;background:#ff9933"></span><span style="flex:1;background:#fff"></span><span style="flex:1;background:#138808"></span>'
uzb='<span style="flex:1;background:#0099b5"></span><span style="flex:1;background:#fff;border-top:2px solid #ce1126;border-bottom:2px solid #ce1126"></span><span style="flex:1;background:#1eb53a"></span>'
s2=f'''<div class="inner">
<div class="tagrow"><span class="counter">2/5</span><span>THE PLAYERS</span></div>
<div class="h2" style="margin-top:34px">Champion vs<br><i>challenger</i></div>
<div style="display:flex;gap:30px;margin-top:40px">
{card("Gukesh D",ind,["India · age 20","Defending world champion","Won the crown in 2024 vs Ding Liren","From Chennai, India’s chess capital"],"#f4ecd8")}
{card("Javokhir<br>Sindarov",uzb,["Uzbekistan · age 20","World No. 4, rated 2782","Won the 2025 World Cup","Won the 2026 Candidates, 10/14"],"#0e3b2c")}
</div>
<div class="body" style="margin-top:40px;background:#0e3b2c;color:#f4ecd8;padding:22px 28px;border-radius:12px;font-size:28px">🌏 <b style="color:#d4a72c">Why the world cares:</b> a title match between two players born just months apart, in 2005 and 2006.</div><svg width="884" height="121" viewBox="0 0 952 130" style="display:block;margin-top:36px"><rect x="0" y="0" width="119" height="119" fill="#d4a72c"/><rect x="119" y="0" width="119" height="119" fill="#0e3b2c"/><rect x="238" y="0" width="119" height="119" fill="#d4a72c"/><rect x="357" y="0" width="119" height="119" fill="#0e3b2c"/><rect x="476" y="0" width="119" height="119" fill="#d4a72c"/><rect x="595" y="0" width="119" height="119" fill="#0e3b2c"/><rect x="714" y="0" width="119" height="119" fill="#d4a72c"/><rect x="833" y="0" width="119" height="119" fill="#0e3b2c"/>
<text x="59" y="92" font-size="80" text-anchor="middle" fill="#0e3b2c">♙</text><text x="416" y="92" font-size="80" text-anchor="middle" fill="#0e3b2c">♔</text><text x="535" y="92" font-size="80" text-anchor="middle" fill="#f4ecd8">♚</text><text x="892" y="92" font-size="80" text-anchor="middle" fill="#0e3b2c">♟</text></svg>
</div>{brand()}'''

def row(k,v):
    return f'<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px dotted #0e3b2c;padding:15px 0"><span style="font-family:Osw;font-weight:500;font-size:30px;letter-spacing:3px">{k}</span><span style="font-family:DMS;font-size:44px;text-align:right">{v}</span></div>'
s3=f'''<div class="inner">
<div class="tagrow"><span class="counter">3/5</span><span>THE MATCH CARD</span></div>
<div class="h2" style="margin-top:34px">How the crown<br>is <i>won</i></div>
<div style="margin-top:26px">
{row("WHERE","Geneva, Switzerland")}
{row("WHEN","24 Nov – 12 Dec 2026")}
{row("GAMES","14 classical")}
{row("TO WIN","First to 7.5 points")}
{row("CLOCK","2 hrs for 40 moves")}
{row("PRIZE FUND","$2.5 million")}
{row("PER WIN","$200,000 bonus")}
</div>
<div class="body" style="margin-top:28px;font-size:27px">No agreed draws before move 40, so nobody can shake hands early.</div>
</div>{brand()}'''

def g(n,date,res,note,col):
    return f'''<div style="display:flex;align-items:center;gap:26px;margin-top:22px">
<div style="width:120px;height:120px;border-radius:50%;background:{col};color:#f4ecd8;display:flex;flex-direction:column;align-items:center;justify-content:center;border:5px solid #0e3b2c;flex:none">
<span style="font-family:JB;font-size:18px">GAME</span><span style="font-family:Osw;font-weight:700;font-size:54px;line-height:1">{n}</span></div>
<div><div style="font-family:JB;font-size:22px;letter-spacing:2px;color:#b8860b">{date}</div><div style="font-family:DMS;font-size:46px;line-height:1.05">{res}</div><div style="font-size:26px;margin-top:4px">{note}</div></div></div>'''
s4=f'''<div class="inner">
<div class="tagrow"><span class="counter">4/5</span><span>SO FAR</span></div>
<div class="h2" style="margin-top:34px">Nobody has<br>blinked <i>yet</i></div>
<div style="margin-top:20px">
{g("1–2","24–25 NOV","One point each","Honours even after the first two games","#0e3b2c")}
{g("3","THU 26 NOV","Draw in 60 moves","A sharp Berlin Defence; Sindarov got low on time","#0e3b2c")}
{g("4","TODAY · SAT 28 NOV","Gukesh has White","Back at the board after Friday’s rest day","#c8392b")}
</div>
<div style="margin-top:34px;background:#d4a72c;border-radius:14px;padding:22px 26px;border:4px solid #0e3b2c">
<div style="font-family:Osw;font-weight:700;font-size:30px;letter-spacing:4px">GAME 4 STARTS</div>
<div style="display:flex;justify-content:space-between;margin-top:10px;font-family:JB;font-size:28px">
<span>Geneva 15:00</span><span>London 14:00</span><span>India 19:30</span><span>NYC 09:00</span></div></div><svg width="440" height="196" viewBox="0 0 560 250" style="display:block;margin:28px auto 0">
<rect x="20" y="60" width="520" height="170" rx="22" fill="#0e3b2c"/><rect x="120" y="36" width="60" height="30" rx="6" fill="#c8392b"/><rect x="380" y="46" width="60" height="18" rx="6" fill="#d4a72c"/>
<circle cx="150" cy="145" r="66" fill="#f4ecd8" stroke="#d4a72c" stroke-width="8"/><circle cx="410" cy="145" r="66" fill="#f4ecd8" stroke="#d4a72c" stroke-width="8"/>
<g stroke="#0e3b2c" stroke-width="6" stroke-linecap="round"><line x1="150" y1="145" x2="150" y2="98"/><line x1="150" y1="145" x2="184" y2="160"/><line x1="410" y1="145" x2="410" y2="96"/><line x1="410" y1="145" x2="380" y2="120"/></g>
<path d="M190 102 l12 -14" stroke="#c8392b" stroke-width="5"/><text x="280" y="152" font-family="Osw" font-weight="700" font-size="34" fill="#d4a72c" text-anchor="middle">VS</text></svg>
</div>{brand()}'''

def step(t,s):
    return f'<div style="display:flex;align-items:center;gap:18px;margin-top:14px"><span style="font-family:Osw;font-weight:700;font-size:28px;background:#0e3b2c;color:#d4a72c;padding:8px 14px;border-radius:6px;min-width:150px;text-align:center">{t}</span><span style="font-size:28px">{s}</span></div>'
s5=f'''<div class="inner">
<div class="tagrow"><span class="counter">5/5</span><span>IF IT ENDS 7–7</span></div>
<div class="h2" style="margin-top:34px">Then it gets<br><i style="color:#c8392b">fast.</i></div>
<div style="margin-top:22px">
{step("RAPID","4 games · 15 min + 10 sec")}
{step("RAPID","2 games · 10 min + 5 sec")}
{step("BLITZ","2 games · 3 min + 2 sec")}
{step("SUDDEN","Blitz until someone wins")}
</div>
<div style="margin-top:36px;text-align:center;border:5px solid #0e3b2c;border-radius:16px;padding:26px;background:#fffaf0">
<div style="font-family:DMS;font-size:62px;line-height:1.05">Who lifts the crown<br>on 12 December?</div>
<div style="font-size:30px;margin-top:12px">Comment <b>♔ Gukesh</b> or <b>♚ Sindarov</b></div></div>
<div style="margin-top:30px;text-align:center;font-family:Osw;font-weight:700;font-size:34px;letter-spacing:3px">FOLLOW <span style="color:#c8392b">@THEGLOBALMIXTAPE</span> FOR MORE</div><svg viewBox="0 0 300 150" style="display:block;margin:24px auto 0" height="120" width="240"><path d="M30 130 L20 40 L90 90 L150 20 L210 90 L280 40 L270 130 Z" fill="#d4a72c" stroke="#0e3b2c" stroke-width="7" stroke-linejoin="round"/>
<circle cx="20" cy="40" r="12" fill="#c8392b" stroke="#0e3b2c" stroke-width="5"/><circle cx="150" cy="20" r="12" fill="#c8392b" stroke="#0e3b2c" stroke-width="5"/><circle cx="280" cy="40" r="12" fill="#c8392b" stroke="#0e3b2c" stroke-width="5"/>
<rect x="28" y="118" width="244" height="22" fill="#0e3b2c"/></svg>
<div style="position:absolute;bottom:56px;left:0;right:0;text-align:center;font-family:JB;font-size:20px">Sources: FIDE match regulations · PTI via Outlook India, 27 Nov 2026</div>
</div>{brand()}'''
for i,s in enumerate([s1,s2,s3,s4,s5],1):
    open(f"{B}/slide{i}.html","w").write(page(s))
