import os, html, json
for d in ["articles","category"]: os.makedirs(os.path.join("/workspace/pbsite",d), exist_ok=True)

OUT = "/workspace/pbsite"
BASE = "https://popbeacondaily.com"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ffffff;color:#1c1a22;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;line-height:1.55}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}
.wrap{max-width:1060px;margin:0 auto;padding:0 18px}
header.site{border-bottom:1px solid #f3e2ef;background:rgba(255,255,255,.96);position:sticky;top:0;z-index:50}
.head-in{display:flex;align-items:center;justify-content:space-between;padding:12px 18px;max-width:1060px;margin:0 auto}
.brand{display:flex;align-items:center;gap:10px}
.brand img{height:40px;width:auto}
.brand span{font-weight:800;letter-spacing:.5px;font-size:1.05rem;color:#1c1a22}
.brand span b{color:#ff2e88}
.follow{background:#ff2e88;color:#fff;font-weight:700;font-size:.85rem;padding:8px 16px;border-radius:999px}
.follow:hover{background:#e01f74}
nav.main{border-bottom:1px solid #f3e2ef}
nav.main .wrap{display:flex;gap:4px;overflow-x:auto;white-space:nowrap;padding:0 18px}
nav.main a{padding:12px 12px;color:#6f6d7a;font-weight:600;font-size:.9rem}
nav.main a:hover,nav.main a.on{color:#ff2e88}
.rail{font-size:1.15rem;margin:26px 0 16px;color:#1c1a22;border-left:4px solid #ff2e88;padding-left:10px}
.hero{display:grid;grid-template-columns:1.15fr 1fr;gap:20px;background:#fff5fa;border:1px solid #ffd6ea;border-radius:16px;overflow:hidden;margin-bottom:26px}
.hero img{width:100%;height:100%;object-fit:cover;min-height:280px}
.hero .hx{padding:22px;display:flex;flex-direction:column;gap:10px;justify-content:center}
.chip{display:inline-block;background:#ff2e88;color:#fff;font-size:.7rem;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:999px;align-self:flex-start}
.chip.solid{align-self:flex-start}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px}
.card{background:#fff;border:1px solid #f3e2ef;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;transition:box-shadow .2s ease,transform .2s ease}
.card:hover{box-shadow:0 8px 24px rgba(255,46,136,.14);transform:translateY(-2px)}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover}
.card .c-in{padding:14px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h3{font-size:1rem;line-height:1.35;color:#1c1a22}
.card p{color:#6f6d7a;font-size:.85rem;flex:1}
time{color:#9a98a6;font-size:.75rem}
.hero h3{font-size:1.5rem;line-height:1.25;color:#1c1a22}
.hero p{color:#3d3b47;font-size:.95rem}
.band{margin:34px 0 10px;background:linear-gradient(135deg,#fff0f8,#ffe4f2);border:1px solid #ffd6ea;border-radius:16px;padding:26px;text-align:center}
.band h2{color:#1c1a22;margin-bottom:6px}
.band p{color:#6f6d7a;max-width:520px;margin:0 auto 14px}
.btn{display:inline-block;background:#ff2e88;color:#fff;font-weight:700;padding:10px 22px;border-radius:999px}
.btn:hover{background:#e01f74}
footer.site{border-top:1px solid #f3e2ef;margin-top:44px;padding:26px 0 40px;color:#9a98a6;font-size:.85rem}
.f-links{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-bottom:10px}
.f-links a{color:#6f6d7a;font-weight:600}
.f-links a:hover{color:#ff2e88}
.f-note{text-align:center;max-width:560px;margin:0 auto;line-height:1.6}
article.art{max-width:720px;margin:0 auto;padding:30px 18px 20px}
article.art h1{font-size:1.9rem;line-height:1.25;margin:12px 0 8px;color:#1c1a22}
article.art .dek{color:#3d3b47;font-size:1.05rem;margin-bottom:10px}
.meta{color:#9a98a6;font-size:.85rem;margin-bottom:18px}
.meta b{color:#ff2e88}
article.art .aimg{width:100%;border-radius:14px;margin-bottom:20px}
article.art p.body{color:#3d3b47;font-size:1.02rem;margin-bottom:16px}
.followrow{display:flex;gap:10px;margin:24px 0}
.followrow a{border:1px solid #e9d8e6;color:#1c1a22;padding:9px 18px;border-radius:999px;font-weight:600;font-size:.85rem}
.followrow a:hover{border-color:#ff2e88;color:#ff2e88}
h3.more{margin:30px 0 14px;border-left:4px solid #ff2e88;padding-left:10px}
.pagehead{max-width:1060px;margin:0 auto;padding:30px 18px 4px}
.pagehead h1{font-size:1.6rem;color:#1c1a22}
.pagehead p{color:#6f6d7a;margin-top:4px}
.static{max-width:680px;margin:0 auto;padding:30px 18px}
.static h1{font-size:1.7rem;margin-bottom:14px;color:#1c1a22}
.static h2{font-size:1.05rem;margin:20px 0 6px;color:#1c1a22}
.static p{color:#3d3b47;margin-bottom:12px}
.static a{color:#ff2e88;font-weight:600}
.sbox{display:flex;gap:10px;max-width:520px;margin:20px auto}
.sbox input{flex:1;background:#fff;border:1px solid #e9d8e6;border-radius:999px;padding:12px 18px;color:#1c1a22;font-size:1rem;outline:none}
.sbox input:focus{border-color:#ff2e88}
@media(max-width:760px){
 .hero{grid-template-columns:1fr}
 .brand span{display:none}
 .follow{padding:7px 12px}
 article.art h1{font-size:1.45rem}
}
"""

def esc(s): return html.escape(s, quote=True)

ARTICLES = [
  dict(slug="jason-momoa-nakoa-wolf-looksmaxxing", title="Jason Momoa's son Nakoa-Wolf talks looksmaxxing, and dad is visibly confused",
  dek="The Dune: Part Three co-stars' Heart Breakfast clip has the internet picking sides.",
  cat="Culture", date="December 22, 2026", img="momoa.jpg", credit="via Yahoo Entertainment · photo: Wikimedia Commons", source_url="",
  body=["Jason Momoa looked completely lost when his 18-year-old son Nakoa-Wolf started talking looksmaxxing and aura farming during a Dune: Part Three promo interview. The father-son duo took the 'Rate or Slate' segment on UK's Heart Breakfast, and when internet slang came up, Nakoa-Wolf named Timothée Chalamet and Zendaya the biggest looksmaxxers in the Dune cast. Jason's response: 'I don't even know what looksmaxxing is, but this generation is just ridiculous the way they care about how they look.'",
   "The clip has since racked up nearly 2 million views on X, with viewers split between laughing at Jason's bewildered face and roasting Nakoa-Wolf himself. 'Worst case of nepotism' is doing numbers online. The 18-year-old makes his major acting debut in Dune: Part Three as Leto II, son of Chalamet's Paul Atreides and Zendaya's Chani."]),
 dict(slug="meghan-markle-prince-harry-los-angeles-christmas", title="Meghan and Harry land in LA with Archie and Lilibet for Christmas",
  dek="First U.S. trip with the kids since the family moved back to the U.K. in August.",
  cat="Culture", date="December 22, 2026", img="meghan-la.jpg", credit="via People · photo: Wikimedia Commons", source_url="",
  body=["Meghan Markle and Prince Harry touched down in Los Angeles on December 17 with Archie, 7, and Lilibet, 5, flying commercially from London, per People. It's believed to be the first time the family of four has been back in the U.S. since their unexpected move back to the U.K. in August.",
   "Christmas plans are stateside: the family will celebrate at their Montecito home with Meghan's mother, Doria Ragland, skipping the royals' traditional gathering at Sandringham. The couple wasn't invited to King Charles's pre-Christmas lunch at Buckingham Palace either, and their last British Christmas was 2018. The visit follows a whirlwind week that included the family's 2026 Christmas card and a West End outing to Matilda: The Musical."]),
 dict(slug="dua-lipa-samsung-lawsuit-tv-boxes", title="Dua Lipa can sue Samsung over her face on millions of TV boxes",
  dek="A judge rejected Samsung's bid to toss the $15M lawsuit over unauthorized packaging photos.",
  cat="Music", date="December 22, 2026", img="dua-samsung.jpg", credit="via Billboard · photo: Wikimedia Commons", source_url="",
  body=["A federal judge has ruled Dua Lipa can move forward with her $15 million lawsuit against Samsung for putting her face on the boxes of millions of televisions without permission, Billboard reports. Judge Christina A. Snyder denied Samsung's attempt to dismiss the case on December 16, finding Lipa's false-endorsement claim plausible. Samsung had argued shoppers wouldn't think the 'Levitating' star actually endorsed its TVs.",
   "The photo at the center of it is a 2024 shot from Austin City Limits that Lipa says she owns. It appeared on packaging promoting a music channel on Samsung's free streaming service, and Samsung later said the image came from a content partner that assured all rights were cleared. The judge also let her copyright and likeness claims proceed, while tossing the trademark-infringement claim."]),
 dict(slug="pink-carey-hart-divorce", title="P!nk files for divorce from Carey Hart after 20 years",
  dek="The singer filed in New York on December 8, and both posted matching statements.",
  cat="Music", date="December 22, 2026", img="pink.jpg", credit="via AP · photo: Wikimedia Commons", source_url="",
  body=["P!nk, born Alecia Moore-Hart, filed for divorce from motocross racer Carey Hart on December 8, according to New York Supreme Court records, closing out a marriage of more than 20 years. Sources told TMZ the split was long settled, with the two waiting for P!nk to establish New York residency before filing.",
   "Both posted matching statements to Instagram the same day: 'After more than 20 years, a lot of love, and plenty of growing up together, Carey and I have decided to end our marriage. This wasn't sudden, and it isn't dramatic.' They say they're staying family: 'We still have each other's backs, we still make each other laugh, and we're still family.'"]),
 dict(slug="lizzo-hard-launch-single-status", title="Did Lizzo just hard-launch being single?",
  dek="'New single just dropped — ME': the star's Instagram post has fans reading between the lines.",
  cat="Music", date="December 22, 2026", img="lizzo.jpg", credit="via People · photo: Wikimedia Commons", source_url="",
  body=["Lizzo posted four solo photos on Instagram on December 18 with the caption 'New single just dropped — ME' and tagged them #HARDLAUNCH on her Story, Billboard reported. After years linked to Myke Wright, who she went public with in 2022, fans read it as a hard launch of her single status, though neither has confirmed a split.",
   "The pairing ran deeper: she set the post to Shydae's 'Not Your Bitch' and mouthed along to her own 'Truth Hurts' in a separate clip. The two met co-hosting MTV's Wonderland in 2016. Even SZA's one-word comment, 'SHEESH 🔥', is doing its own numbers."]),
 dict(slug="kylie-jenner-jordyn-woods-nyc-girls-night", title="Kylie Jenner, Jordyn Woods and Stassie had a NYC girls night",
  dek="Dinner in Chelsea, matching black looks, then partying with Charli xcx until 4am.",
  cat="Culture", date="December 22, 2026", img="kylie-nyc.jpg", credit="via Just Jared · photo: Wikimedia Commons", source_url="",
  body=["Kylie Jenner stepped out for dinner with longtime besties Jordyn Woods and Stassie Karanikolaou on Thursday night in Chelsea, NYC, and the trio coordinated in black leather looks before the night ran long. They reportedly partied with Charli xcx until around 4am, per The Zoe Report.",
   "Kylie is in town supporting Timothée Chalamet, who hosted the final 2026 episode of Saturday Night Live on December 19, with Charli xcx as musical guest. It's also a big one for reunion watchers: Kylie and Jordyn, once famously on the outs, have been close again for years, and Woods married Karl-Anthony Towns in August."]),
 dict(slug="ishowspeed-opens-bts-final-singapore-show", title="iShowSpeed opens BTS' final Singapore show",
  dek="The streamer brought the torch entrance before the seven members took the stage for the tour's last date.",
  cat="Music", date="December 22, 2026", img="speed-bts.jpg", credit="via Complex", source_url="",
  body=["iShowSpeed opened BTS' fourth and final show at Singapore National Stadium on Tuesday, kicking things off with a torch-lit entrance before the seven members took the stage for the last date of the run.",
   "It's the second time Speed and the group have crossed paths this year: he met all seven members at the 2026 FIFA World Cup final back in July. BTS' Arirang world tour continues in Jakarta from December 26."]),
 dict(slug="mariah-carey-25-weeks-at-number-one", title="Mariah Carey's Christmas classic hits 25 weeks at No. 1",
  dek="All I Want for Christmas Is You logs a 25th week on top of the Hot 100 and is now 2x Diamond.",
  cat="Charts", date="December 22, 2026", img="mariah.jpg", credit="via Billboard", source_url="",
  body=["'All I Want for Christmas Is You' just logged its 25th week at No. 1 on the Billboard Hot 100, and the holiday classic is now certified 2x Diamond.",
   "It's Carey's 104th total week on top across 19 chart-toppers, and she marked the milestone with a thank-you to the Lambily. Next stop: singing the national anthem at the 2027 Super Bowl."]),
 dict(slug="cardi-b-t-magazine-every-era", title="Cardi B goes from wife to 'side piece' and every era in between",
  dek="The rapper gets candid in a new T Magazine interview about every version of herself.",
  cat="Music", date="December 22, 2026", img="cardi-tmag.jpg", credit="via T Magazine", source_url="",
  body=["Cardi B opened up about every version of herself in a new T Magazine interview: 'I've been poor, I've been rich, I've been a nine-to-five girl, a college girl... I went from wife to \"side piece\" and every era in between.'",
   "The full sit-down pairs the reflection with a high-fashion photo shoot to match."]),
 dict(slug="erykah-badu-black-music-icon-award", title="Erykah Badu to receive Black Music Icon Award",
  dek="The 2027 Recording Academy Honors tribute is set for February 4 in Los Angeles.",
  cat="Music", date="December 22, 2026", img="badu.jpg", credit="via GRAMMY.com", source_url="",
  body=["Erykah Badu will receive the Black Music Icon Award at the 2027 Recording Academy Honors, set for February 4 in Los Angeles, with Jermaine Dupri also being honored.",
   "It caps a big run for Badu: her 2026 album with The Alchemist, 'Before the World Blows (The Abi and Alan Experiment),' was her first studio album in 16 years, and she picked up her fifth Grammy in 2025 for '3:AM' with Rapsody."]),
 dict(slug="nike-cuts-kevin-durant-over-youth-league", title="Nike cuts Kevin Durant; LeBron expected to exit youth league to keep his deal",
  dek="Nike ended Durant's lifetime contract over his stake in the Futures Basketball League.",
  cat="Sports", date="December 22, 2026", img="durant-nike.jpg", credit="via ESPN", source_url="",
  body=["Nike has abruptly cut ties with Kevin Durant, ending his lifetime deal over his ownership stake in the Futures Basketball League, the youth league he co-founded.",
   "ESPN's Shams Charania reports LeBron James and Paolo Banchero are now expected to remove themselves from the league to protect their own Nike deals. Both were early investors alongside Derrick Rose and Rich Kleiman's Boardroom."]),
 dict(slug="natalie-nunn-nicki-minaj-should-have-called", title="Natalie Nunn says Nicki Minaj should have called before name-dropping her",
  dek="Nunn responds after Minaj mentioned her during her recent media run.",
  cat="Culture", date="December 22, 2026", img="nicki-nunn.jpg", credit="via MS NOW", source_url="",
  body=["Natalie Nunn says Nicki Minaj should have picked up the phone before name-dropping her, responding after the rapper mentioned her during her recent media run."]),
 dict(slug="sky-ferreira-stan-culture-demented", title="Sky Ferreira calls stan culture 'demented'",
  dek="She says artists 'use their fanbases irresponsibly' as fans link it to the Charli XCX beef.",
  cat="Music", date="December 22, 2026", img="sky-ferreira.jpg", credit="via Consequence", source_url="",
  body=["Sky Ferreira called stan culture 'demented,' posting that some artists 'use their fanbases irresponsibly' and that the online dynamic around fandoms has gotten out of hand.",
   "Fans quickly connected the post to her long-running feud with Charli XCX, though Ferreira didn't name names."]),
 dict(slug="nick-fuentes-backs-john-mcentee-2028", title="Nick Fuentes backs John McEntee for 2028",
  dek="Fuentes wants Trump's former personnel director as the movement's next standard-bearer.",
  cat="Politics", date="December 22, 2026", img="fuentes.jpg", credit="via AP", source_url="",
  body=["Nick Fuentes says he wants John McEntee, Trump's former White House personnel director, as the MAGA movement's 2028 standard-bearer. 'We need a candidate that calls back to that golden age of America, the golden age of Trumpism... it's John McEntee,' Fuentes said.",
   "McEntee's response was measured: 'There's no campaign yet, but we welcome everyone.'"]),
 dict(slug="ben-shapiro-210000-youtube-subscribers", title="Ben Shapiro reportedly lost 210,000 YouTube subscribers in 2026",
  dek="Turning Point USA gained 2.8 million the same year as the right's online landscape keeps shifting.",
  cat="Politics", date="December 22, 2026", img="ben-shapiro.jpg", credit="photo: Wikimedia Commons", source_url="",
  body=["Ben Shapiro reportedly lost 210,000 YouTube subscribers in 2026, while Turning Point USA gained 2.8 million and Tucker Carlson added 710,000.",
   "His monthly views have also slid, from 177 million in March 2024 to 35 million in October 2026."]),
 dict(slug="rihanna-asap-rocky-awge-holiday-party", title="Rihanna and A$AP Rocky light up the AWGE holiday party",
  dek="The couple matched in sleek all-black looks for A$AP's bash in LA.",
  cat="Culture", date="December 22, 2026", img="rihanna-awge.jpg", credit="via WWD", source_url="",
  body=["Rihanna and A$AP Rocky lit up A$AP's AWGE holiday party in Los Angeles, matching each other in sleek all-black looks."]),
]
from new_articles import NEWART
ARTICLES = NEWART + ARTICLES

CATS = [("Music","Music stories, drops and moments."),
        ("Charts","Chart moves and the numbers behind them."),
        ("Sports","Sports stories with a pop culture hook."),
        ("Politics","Celebrity-adjacent politics and media."),
        ("Culture","The moments everyone will be talking about.")]

def page(title, desc, og_img, path, body_html, active):
    t = title if title.startswith("Pop Beacon Daily") else f"{title} | Pop Beacon Daily"
    og = f'\n<meta property="og:title" content="{esc(title)}">\n<meta property="og:description" content="{esc(desc)}">\n<meta property="og:url" content="{BASE}{path}">\n<meta property="og:type" content="website">'
    if og_img: og += f'\n<meta property="og:image" content="{og_img}">'
    tw = f'\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{esc(title)}">\n<meta name="twitter:description" content="{esc(desc)}">'
    if og_img: tw += f'\n<meta name="twitter:image" content="{og_img}">'
    navlinks = [("Home","/"),("Music","/category/music.html"),("Charts","/category/charts.html"),("Sports","/category/sports.html"),("Politics","/category/politics.html"),("Culture","/category/culture.html"),("Search","/search.html"),("Newsletter","/newsletter.html")]
    nav = "".join(f'<a href="{u}" class="{"on" if l==active else ""}">{l}</a>' for l,u in navlinks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t)}</title>
<meta name="description" content="{esc(desc)}">{og}{tw}
<link rel="alternate" type="application/rss+xml" title="Pop Beacon Daily" href="/rss.xml">
<link rel="icon" href="/img/favicon-32.png">
<link rel="apple-touch-icon" href="/img/apple-touch.png">
<style>{CSS}</style>
</head>
<body>
<header class="site"><div class="head-in">
<a class="brand" href="/"><img src="/img/logo-header.png" alt="Pop Beacon Daily"><span>POP <b>BEACON</b> DAILY</span></a>
<a class="follow" href="https://www.instagram.com/popbeacondaily/" target="_blank" rel="noopener">Follow</a>
</div></header>
<nav class="main"><div class="wrap">{nav}</div></nav>
{body_html}
<footer class="site"><div class="wrap">
<div class="f-links"><a href="/about.html">About</a><a href="/contact.html">Contact</a><a href="/advertise.html">Advertise</a><a href="/privacy.html">Privacy</a><a href="/search.html">Search</a><a href="/newsletter.html">Newsletter</a><a href="/rss.xml">RSS</a></div>
<div class="f-note">Celebrity news, charts &amp; cultural updates, daily.<br>Pop Beacon Daily is not affiliated with the artists we cover. &copy; 2026 Pop Beacon Daily</div>
</div></footer>
</body></html>"""

def card(a):
    return f'<a class="card" href="/articles/{a["slug"]}.html"><img loading="lazy" src="/img/{a["img"]}" alt="{esc(a["title"])}"><div class="c-in"><span class="chip solid">{a["cat"]}</span><h3>{esc(a["title"])}</h3><p>{esc(a["dek"])}</p><time>{a["date"]}</time></div></a>'

# Homepage
hero, rest = ARTICLES[0], ARTICLES[1:]
grid = "".join(card(a) for a in rest)
home = f"""<div class="wrap">
<h2 class="rail">Latest stories</h2>
<a class="hero" href="/articles/{hero['slug']}.html"><img src="/img/{hero['img']}" alt="{esc(hero['title'])}"><div class="hx"><span class="chip solid">{hero['cat']}</span><h3>{esc(hero['title'])}</h3><p>{esc(hero['dek'])}</p><time>{hero['date']}</time></div></a>
<div class="grid">{grid}</div>
<section class="band"><h2>The Daily Beacon</h2><p>Celebrity news, charts and cultural updates, delivered to your inbox every day. No noise, just the signal.</p><a class="btn" href="/newsletter.html">Get the newsletter</a></section>
</div>"""
open(f"{OUT}/index.html","w").write(page("Pop Beacon Daily","Celebrity news, charts and cultural updates, delivered daily. A beacon in the noise.",f"{BASE}/img/og-default.jpg","/",home,"Home"))

# Article pages
for i,a in enumerate(ARTICLES):
    body_htmls = "".join(f'<p class="body">{esc(p)}</p>' for p in a["body"])
    credit = f' &middot; <b>{a["credit"]}</b>' if a["credit"] else ""
    others = [x for j,x in enumerate(ARTICLES) if j!=i][:3]
    more = "".join(card(x) for x in others)
    art = f"""<article class="art">
<span class="chip solid">{a['cat']}</span>
<h1>{esc(a['title'])}</h1>
<p class="dek">{esc(a['dek'])}</p>
<p class="meta">{a['date']}{credit}</p>
<img class="aimg" src="/img/{a['img']}" alt="{esc(a['title'])}">
{body_htmls}
<div class="followrow"><a href="https://x.com/popbeacondaily" target="_blank" rel="noopener">Follow on X</a><a href="https://www.instagram.com/popbeacondaily/" target="_blank" rel="noopener">Follow on Instagram</a><a href="https://www.facebook.com/popbeacondaily" target="_blank" rel="noopener">Follow on Facebook</a><a href="https://www.tiktok.com/@popbeacondaily" target="_blank" rel="noopener">Follow on TikTok</a></div>
<h3 class="more">More from the beacon</h3>
<div class="grid">{more}</div>
</article>"""
    open(f"{OUT}/articles/{a['slug']}.html","w").write(page(a["title"],a["dek"],f"{BASE}/og/{a['slug']}.jpg",f"/articles/{a['slug']}.html",art,""))

# Category pages
for cat,cdesc in CATS:
    items = [a for a in ARTICLES if a["cat"]==cat]
    g = "".join(card(a) for a in items)
    ph = f'<div class="pagehead"><h1>{cat}</h1><p>{cdesc}</p></div><div class="wrap"><div class="grid" style="margin-top:16px">{g}</div></div>'
    open(f"{OUT}/category/{cat.lower()}.html","w").write(page(f"{cat} news",cdesc,f"{BASE}/img/og-default.jpg",f"/category/{cat.lower()}.html",ph,cat))

# Search index
idx = [dict(slug=a["slug"],title=a["title"],dek=a["dek"],cat=a["cat"],date=a["date"],body=" ".join(a["body"])) for a in ARTICLES]
open(f"{OUT}/search-index.js","w").write("const PB_INDEX = " + json.dumps(idx) + ";")

search_html = """<div class="pagehead"><h1>Search</h1><p>Search every story on the beacon.</p></div>
<div class="sbox"><input id="q" type="search" placeholder="Search stories, artists, topics..." autofocus></div>
<div class="wrap"><div class="grid" id="results" style="margin-top:10px"></div>
<p id="empty" style="display:none;color:#a4a2b3;text-align:center;margin:20px">No stories match that search yet.</p></div>
<script src="/search-index.js"></script>
<script>
const q=document.getElementById('q'),res=document.getElementById('results'),empty=document.getElementById('empty');
function esc(s){const d=document.createElement('div');d.textContent=s;return d.innerHTML}
function card(a){return `<a class="card" href="/articles/${a.slug}.html"><div class="c-in"><span class="chip solid">${a.cat}</span><h3>${esc(a.title)}</h3><p>${esc(a.dek)}</p><time>${a.date}</time></div></a>`}
function run(){
const t=q.value.trim().toLowerCase();
if(!t){res.innerHTML='';empty.style.display='none';return}
const hits=PB_INDEX.filter(a=>(a.title+' '+a.dek+' '+a.cat+' '+a.body).toLowerCase().includes(t));
res.innerHTML=hits.map(card).join('');empty.style.display=hits.length?'none':'block'}
q.addEventListener('input',run);run();
</script>"""
open(f"{OUT}/search.html","w").write(page("Search","Search every Pop Beacon Daily story.",f"{BASE}/img/og-default.jpg","/search.html",search_html,"Search"))

newsletter = """<div class="pagehead"><h1>The Daily Beacon</h1><p>Celebrity news, charts and cultural updates, delivered to your inbox every day.</p></div>
<div class="static" style="text-align:center;max-width:560px">
<p>Every day, one email with the stories that matter: the breaking moments, the chart moves and the conversation everyone is having. No noise, just the signal.</p>
<p style="color:#ff2e88;font-weight:700;font-size:.95rem">Lands in your inbox every morning between 7:30 and 8:30am ET.</p>
<p style="color:#9a98a6;font-size:.85rem">Free forever. Unsubscribe anytime.</p>
<!-- Zoho Campaigns Web-Optin: The Daily Beacon -->
<script type="text/javascript" src="https://ma.zoho.com/js/optin.min.js" onload="setupSF('sf3z01eecf8b256d0df94be7fb5a4d7748d1e3c314218daac0c2842666c89dbdba1a','ZCFORMVIEW',false,'light',false,'undefined')"></script>
<script type="text/javascript">
function runOnFormSubmit_sf3z01eecf8b256d0df94be7fb5a4d7748d1e3c314218daac0c2842666c89dbdba1a(th){};
</script>
<style>
.pbf{margin-top:12px;width:100%;display:block}
#EMBED_FORM_EMAIL_LABEL,#EMBED_FORM_NAME_LABEL{border-radius:999px!important;border:1px solid #e9d8e6!important;background:#fff!important;color:#1c1a22!important;font-size:15px!important;padding:0 18px!important;height:50px!important;width:100%!important;box-sizing:border-box!important;outline:none!important;font-family:inherit!important}
#EMBED_FORM_EMAIL_LABEL:focus,#EMBED_FORM_NAME_LABEL:focus{border-color:#ff2e88!important}
#zcWebOptin{background:#ff2e88!important;color:#fff!important;border:0!important;border-radius:999px!important;height:50px!important;width:100%!important;font-size:15px!important;font-weight:700!important;cursor:pointer!important;font-family:inherit!important;margin-top:4px!important}
.quick_form_26_css{width:100%!important;max-width:520px;margin:0 auto!important;border:0!important;background:none!important}
</style>
<div name="signupFormContainer">
<div id="sf3z01eecf8b256d0df94be7fb5a4d7748d1e3c314218daac0c2842666c89dbdba1a" data-type="signupform">
<div id="customForm">
<div class="quick_form_26_css" style="background:transparent;border:0;width:100%;max-width:520px;margin:0 auto;font-family:inherit;overflow:visible" name="SIGNUP_BODY">
<div style="text-align: center;">
<div style="position: relative;">
<div id="zc_SignupSuccess" style="display:none;position:absolute;margin-left:4%;width:90%;background-color:white;padding:3px;border:3px solid rgb(194,225,154);margin-top:10px;margin-bottom:10px;word-break:break-all">
<table width="100%" cellpadding="0" cellspacing="0"><tbody><tr><td width="10%"><img class="successicon" src="https://ma.zoho.com/images/challengeicon.png" align="absmiddle"></td><td><span id="signupSuccessMsg" style="color:rgb(73,140,132);font-family:sans-serif;font-size:14px;word-break:break-word">&nbsp;&nbsp;Thank you for Signing Up!</span></td></tr></tbody></table>
</div>
</div>
<form method="POST" id="zcampaignOptinForm" style="margin:0px; width:100%" action="https://zgnp-zngp.maillist-manage.com/weboptin.zc" target="_zcSignup">
<div style="background-color:rgb(255,235,232);padding:10px;color:rgb(210,0,0);font-size:11px;margin:20px 10px;border:1px solid rgb(255,217,211);display:none" id="errorMsgDiv">Please correct the marked field(s) below.</div>
<div class="pbf"><input type="text" name="CONTACT_EMAIL" id="EMBED_FORM_EMAIL_LABEL" placeholder="Email" style="border-radius:999px;border:1px solid #e9d8e6;background:#fff;color:#1c1a22;font-size:15px;padding:0 18px;height:50px;width:100%;box-sizing:border-box;outline:none"></div>
<div class="pbf"><input type="text" name="LASTNAME" id="EMBED_FORM_NAME_LABEL" placeholder="Name" changetitem="SIGNUP_FORM_FIELD" style="border-radius:999px;border:1px solid #e9d8e6;background:#fff;color:#1c1a22;font-size:15px;padding:0 18px;height:50px;width:100%;box-sizing:border-box;outline:none"></div>
<div class="pbf"><input type="button" style="text-align:center;background:#ff2e88;color:#fff;border:0;border-radius:999px;height:50px;width:100%;font-size:15px;font-weight:700;cursor:pointer;outline:none" name="SIGNUP_SUBMIT_BUTTON" id="zcWebOptin" value="Join Now"></div>
<input type="hidden" id="fieldBorder" value="">
<input type="hidden" id="submitType" name="submitType" value="optinCustomView">
<input type="hidden" id="emailReportId" name="emailReportId" value="">
<input type="hidden" id="formType" name="formType" value="QuickForm">
<input type="hidden" name="zx" id="cmpEuid" value="138c5d400">
<input type="hidden" name="zcvers" value="3.0">
<input type="hidden" name="oldListIds" id="allCheckedListIds" value="">
<input type="hidden" name="mode" value="valueCreateView">
<input type="hidden" id="zcld" name="zcld" value="11854ef0e619a5083">
<input type="hidden" id="zctd" name="zctd" value="11854ef0e619a4f71">
<input type="hidden" id="document_domain" value="">
<input type="hidden" id="zc_Ur" value="zgnp-zngp.maillist-manage.com">
<input type="hidden" id="new_optin_response_in" value="0">
<input type="hidden" id="duplicate_optin_response_in" value="0">
<input type="hidden" name="zc_trackCode" id="zc_trackCode" value="ZCFORMVIEW">
<input type="hidden" name="zc_formIx" id="zc_formIx" value="3z01eecf8b256d0df94be7fb5a4d7748d1e3c314218daac0c2842666c89dbdba1a">
<input type="hidden" id="viewFrom" value="URLACTION">
<span style="display:none" id="dt_FIRST_NAME">1,false,1,First Name,2</span>
<span style="display:none" id="dt_LAST_NAME">1,false,1,Last Name,2</span>
<input type="hidden" id="signupFormType" value="QuickForm_Vertical">
<div style="position:relative">
<div id="zc_SignupSuccess" style="display:none;position:absolute;margin-left:4%;width:90%;background-color:white;padding:3px;border:3px solid rgb(194,225,154);margin-bottom:10px;word-break:break-all">
<table width="100%" cellpadding="0" cellspacing="0"><tbody><tr><td width="10%"><img class="successicon" src="https://ma.zoho.com/images/challengeicon.png" align="absmiddle"></td><td><span id="signupSuccessMsg" style="color:rgb(73,140,132);font-family:sans-serif;font-size:14px;word-break:break-word">&nbsp;&nbsp;Thank you for Signing Up!</span></td></tr></tbody></table>
</div>
</div>
</form>
</div>
</div>
</div>
</div>
<div id="zcOptinOverlay" oncontextmenu="return false" style="display:none;text-align:center;background-color:rgb(0,0,0);opacity:0.5;z-index:100;position:fixed;width:100%;top:0px;left:0px;height:988px"></div>
<div id="zcOptinSuccessPopup" style="display:none;z-index:9999;width:800px;height:40%;top:84px;position:fixed;left:26%;background-color:#EFEFEF;border-color:#E6E6E6;border-style:solid;border-width:1px;box-shadow:0 1px 10px #424242;padding:35px">
<span style="position:absolute;top:-16px;right:-14px;z-index:99999;cursor:pointer" onclick="closeSuccessPopup()"><img src="https://campaigns.zoho.com/images/videoClose.png"></span>
<div id="zcOptinSuccessPanel"></div>
</div>
</div>"""
open(f"{OUT}/newsletter.html","w").write(page("Newsletter","Get the Daily Beacon: Pop Beacon Daily's newsletter.",f"{BASE}/img/og-default.jpg","/newsletter.html",newsletter,"Newsletter"))

about = """<div class="static">
<h1>About Pop Beacon Daily</h1>
<p>Pop Beacon Daily is a celebrity-news brand: the breaking moments, the chart moves and the cultural conversation, delivered daily. A beacon in the noise.</p>
<p>We cover music, charts, sports with a pop culture hook, celebrity-adjacent politics and the internet moments everyone will be talking about tomorrow.</p>
<h2>Where to find us</h2>
<p>We post as stories break on <a href="https://x.com/popbeacondaily" target="_blank" rel="noopener">X</a>, <a href="https://www.instagram.com/popbeacondaily/" target="_blank" rel="noopener">Instagram</a> and <a href="https://www.facebook.com/popbeacondaily" target="_blank" rel="noopener">Facebook</a>.</p>
<p>Pop Beacon Daily is not affiliated with the artists we cover.</p>
</div>"""
open(f"{OUT}/about.html","w").write(page("About","About Pop Beacon Daily: a beacon in the noise.",f"{BASE}/img/og-default.jpg","/about.html",about,""))

contact = """<div class="static">
<h1>Contact</h1>
<p>For press, partnerships and general inquiries: <a href="mailto:press@popbeacondaily.com">press@popbeacondaily.com</a></p>
<p>You can also find us on <a href="https://x.com/popbeacondaily" target="_blank" rel="noopener">X</a>, <a href="https://www.instagram.com/popbeacondaily/" target="_blank" rel="noopener">Instagram</a> and <a href="https://www.facebook.com/popbeacondaily" target="_blank" rel="noopener">Facebook</a>.</p>
</div>"""
open(f"{OUT}/contact.html","w").write(page("Contact","Contact Pop Beacon Daily: press@popbeacondaily.com",f"{BASE}/img/og-default.jpg","/contact.html",contact,""))

adv = """<div class="static">
<h1>Advertise</h1>
<p>Put your brand in front of a fast-growing pop culture audience across X, Instagram, Facebook and popbeacondaily.com.</p>
<p>We offer story placements, sponsored posts and newsletter sponsorships.</p>
<p>For rates and the media kit: <a href="mailto:press@popbeacondaily.com">press@popbeacondaily.com</a></p>
</div>"""
open(f"{OUT}/advertise.html","w").write(page("Advertise","Advertise with Pop Beacon Daily.",f"{BASE}/img/og-default.jpg","/advertise.html",adv,""))

priv = """<div class="static">
<h1>Privacy</h1>
<p>Pop Beacon Daily keeps things simple. This site does not run third-party ad trackers or sell your data.</p>
<p><b>Newsletter.</b> If you subscribe to the Daily Beacon, we keep your email address to send you the newsletter. You can unsubscribe at any time from any email.</p>
<p><b>Analytics.</b> We use privacy-respecting, aggregate analytics to see which stories are read. Nothing is tied back to you personally.</p>
<p><b>Contact.</b> If you email us, we keep the conversation on file so we can reply. Questions: <a href="mailto:press@popbeacondaily.com">press@popbeacondaily.com</a></p>
<p><i>Last updated December 22, 2026.</i></p>
</div>"""
open(f"{OUT}/privacy.html","w").write(page("Privacy","Privacy policy for Pop Beacon Daily.",f"{BASE}/img/og-default.jpg","/privacy.html",priv,""))

print("pages written:")
import glob
for f in sorted(glob.glob(OUT+"/**/*.html", recursive=True)): print(" ", f.replace(OUT+"/",""))

# --- OG images (1200x630) ---
from PIL import Image
import os as _os
_os.makedirs(f"{OUT}/og", exist_ok=True)
def og_default():
    c = Image.new("RGB",(1200,630),"#ffffff")
    c.paste(Image.new("RGB",(1200,14),"#ff2e88"),(0,616))
    lock = Image.open("lockup.png").convert("RGBA")
    h = 470; w = int(lock.width*h/lock.height)
    lock = lock.resize((w,h), Image.LANCZOS)
    c.paste(lock,((1200-w)//2,(630-14-h)//2),lock)
    c.save(f"{OUT}/img/og-default.jpg",quality=88)
og_default()
for a in ARTICLES:
    im = Image.open(f"{OUT}/img/{a['img']}").convert("RGB")
    w,h = im.size
    th = int(w*630/1200)
    if th <= h:
        top = int((h-th)*0.25)
        crop = im.crop((0,top,w,top+th))
    else:
        tw = int(h*1200/630)
        left = (w-tw)//2
        crop = im.crop((left,0,left+tw,h))
    crop.resize((1200,630),Image.LANCZOS).save(f"{OUT}/og/{a['slug']}.jpg",quality=85)

# --- RSS feed ---
import datetime as _dt
def rfc822(d):
    return _dt.datetime.strptime(d,"%B %d, %Y").strftime("%a, %d %b %Y 12:00:00 +0000")
items = "".join(
  f'<item><title>{esc(a["title"])}</title><link>{BASE}/articles/{a["slug"]}.html</link>'
  f'<guid isPermaLink="true">{BASE}/articles/{a["slug"]}.html</guid>'
  f'<pubDate>{rfc822(a["date"])}</pubDate>'
  f'<description>{esc(a["dek"])}</description>'
  f'<category>{esc(a["cat"])}</category></item>'
  for a in ARTICLES)
rss = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n<channel>\n'
  '<title>Pop Beacon Daily</title>\n'
  f'<link>{BASE}</link>\n'
  '<description>Celebrity news, charts and cultural updates, delivered daily. A beacon in the noise.</description>\n'
  '<language>en-us</language>\n' + items + '\n</channel>\n</rss>')
open(f"{OUT}/rss.xml","w").write(rss)
