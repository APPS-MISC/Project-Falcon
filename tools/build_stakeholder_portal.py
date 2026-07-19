#!/usr/bin/env python3
"""Build the portable, self-contained Project Falcon stakeholder portal."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "PROJECT_STATE.json"
ROADMAP = ROOT / "00_Programme_Management/Programme_Control/ROADMAP.csv"
ASSETS = ROOT / "11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv"
SOURCES = ROOT / "14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv"
USAGE = ROOT / "14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv"
FIGURES = ROOT / "14_Miscellaneous_Data/UAE_Research_References/DERIVED_FIGURE_INDEX.csv"
OUTPUT = ROOT / "13_Publications/HTML/Project_Falcon_Stakeholder_Portal.html"


def rows(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [{key: (value or "").strip() for key, value in row.items()} for row in csv.DictReader(handle)]


def main() -> None:
    state = json.loads(STATE.read_text(encoding="utf-8-sig"))
    roadmap = rows(ROADMAP)
    assets = rows(ASSETS)
    sources = rows(SOURCES)
    usage = rows(USAGE)
    figures = rows(FIGURES)
    snapshot = state["portfolio_snapshot"]

    if not assets:
        assets = [
            {
                "asset_id": row.get("asset_id", ""),
                "title": row.get("title", ""),
                "status": row.get("status", ""),
                "domain": row.get("workstream", ""),
            }
            for row in roadmap
            if row.get("asset_id") and row.get("status") not in {"next", "planned", "future", "deferred"}
        ]

    data = {
        "generated": state["as_of_date"],
        "state": state,
        "metrics": {
            "assets": len(assets) or snapshot["controlled_assets"],
            "sources": len(sources) or snapshot["evidence_sources"],
            "relationships": len(usage) or snapshot["source_relationships"],
            "figures": len(figures) or snapshot["derived_figures"],
        },
        "assets": assets,
        "roadmap": roadmap,
    }
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEMPLATE.replace("__PORTAL_DATA__", payload), encoding="utf-8")
    print(f"Built {OUTPUT.relative_to(ROOT)}")


TEMPLATE = r'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="Project Falcon stakeholder programme portal">
  <title>Project Falcon — Stakeholder Portal</title>
  <style>
    :root{--ink:#14211d;--forest:#173f35;--gold:#a87927;--ivory:#f4f0e6;--paper:#faf8f2;--rule:#ded5c3;--muted:#66716c;--white:#fffdf8}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--ivory);color:var(--ink);font-family:Inter,"Helvetica Neue",Arial,sans-serif}.shell{width:min(1320px,calc(100% - 64px));margin:auto}header{height:76px;padding:0 32px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;position:sticky;top:0;z-index:10;background:rgba(244,240,230,.95);border-bottom:1px solid var(--rule);backdrop-filter:blur(16px)}.brand{text-transform:uppercase;letter-spacing:.18em;font-size:13px;font-weight:800;color:var(--forest)}nav{display:flex;gap:30px}nav a{color:var(--ink);text-decoration:none;font-size:13px}button{font:inherit}.present{justify-self:end;padding:11px 15px;border:1px solid var(--forest);border-radius:4px;background:transparent;color:var(--forest);font-weight:700;cursor:pointer}.present:hover,.primary{background:var(--forest);color:var(--white)}.hero{min-height:560px;padding:84px 0 62px;display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}.eyebrow{margin:0 0 24px;color:var(--gold);font-size:11px;text-transform:uppercase;letter-spacing:.17em;font-weight:800}.hero h1,.section h2,.focus h2{font-family:Georgia,serif;font-weight:500;letter-spacing:-.045em}.hero h1{font-size:clamp(72px,9vw,120px);line-height:.9;margin:0}.subtitle{font-size:26px;margin:30px 0 22px}.phase{color:var(--forest);font-size:18px;font-weight:700}.summary{color:var(--muted);line-height:1.7;max-width:700px}.primary{display:inline-flex;text-decoration:none;padding:14px 18px;border-radius:4px;font-size:13px;font-weight:800;margin-top:22px}.map{height:350px;position:relative;background:linear-gradient(transparent 49.5%,rgba(168,121,39,.32) 50%,transparent 50.5%)}.map:before,.map:after{content:"";position:absolute;left:10%;right:4%;border:1px solid rgba(168,121,39,.28);border-left:0;border-radius:0 38px 38px 0}.map:before{top:20%;height:70px}.map:after{bottom:12%;height:54px}.axis{position:absolute;left:8%;right:4%;top:50%;height:2px;background:linear-gradient(90deg,var(--forest),#d5b36f);display:flex;justify-content:space-between}.axis i{width:15px;height:15px;border-radius:50%;background:var(--ivory);border:2px solid var(--gold);transform:translateY(-7px);position:relative}.axis i:first-child{background:var(--forest);border-color:var(--forest)}.axis i:nth-child(2){border-color:var(--forest)}.axis i span{position:absolute;top:20px;left:50%;transform:translateX(-50%);font-size:9px;font-style:normal;font-weight:800}.metrics{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--rule);background:var(--paper);border-radius:8px}.metric{text-align:center;padding:30px 18px;border-right:1px solid var(--rule)}.metric:last-child{border:0}.metric b{font:500 64px Georgia,serif;color:var(--forest);display:block}.metric span{font-size:9px;text-transform:uppercase;letter-spacing:.18em;font-weight:800}.focus{margin:26px auto 90px;padding:28px 36px;border:1px solid var(--rule);border-radius:8px;background:var(--paper);display:flex;justify-content:space-between;align-items:center}.focus h2{font-size:31px;margin:0}.focus p{margin:8px 0 0;color:var(--muted)}.tag{color:var(--gold);text-transform:uppercase;letter-spacing:.13em;font-size:9px;font-weight:800}.section{padding:95px 0}.section.alt{background:#ebe6da;border-block:1px solid var(--rule)}.section-head{display:grid;grid-template-columns:1.2fr .8fr;gap:70px;align-items:end;margin-bottom:44px}.section h2{font-size:clamp(40px,5vw,64px);line-height:1.04;margin:0}.section-head>p{color:var(--muted);line-height:1.7;margin:0}.why{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.card{background:var(--paper);border:1px solid var(--rule);border-radius:8px;padding:28px}.card h3{font:500 33px Georgia,serif;margin:28px 0 12px}.card p{color:var(--muted);line-height:1.65}.roadmap{border-left:1px solid #caa45e;margin-left:20px}.step{display:grid;grid-template-columns:62px 1fr;gap:18px;padding:18px 0;transform:translateX(-23px)}.dot{width:45px;height:45px;display:grid;place-items:center;border-radius:50%;border:1px solid var(--gold);background:#ebe6da;color:var(--gold);font-size:10px;font-weight:800}.step.current .dot,.step.closed .dot{background:var(--forest);border-color:var(--forest);color:white}.step.next .dot{background:var(--gold);color:white}.step h3{font:500 26px Georgia,serif;margin:5px 0}.step small{color:var(--gold);text-transform:uppercase;letter-spacing:.12em;font-weight:800}.step p{color:var(--muted);margin:0;line-height:1.5}.filters{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px}.filters button{border:1px solid var(--rule);background:transparent;color:var(--muted);padding:8px 13px;border-radius:22px;cursor:pointer;font-size:11px}.filters button.active{background:var(--forest);color:white;border-color:var(--forest)}.asset{display:grid;grid-template-columns:1fr 180px;gap:20px;padding:16px 10px;border-top:1px solid var(--rule);align-items:center}.asset strong{display:block;color:var(--forest);font-size:12px;margin-bottom:5px}.asset span{font:500 19px Georgia,serif}.status{justify-self:start;padding:6px 8px;border-radius:3px;background:#e6dfd0;text-transform:uppercase;letter-spacing:.08em;font:800 9px Inter,Arial}.status.approved,.status.published{background:#dce7df;color:var(--forest)}.status.stakeholder_review{background:#efe2c7;color:#78540e}.evidence{display:grid;grid-template-columns:1fr 1fr;gap:16px}.evidence .card:first-child{grid-row:span 2}.big{font:500 36px Georgia,serif!important;color:var(--ink)!important}.check{list-style:none;padding:0}.check li{border-top:1px solid var(--rule);padding:11px 0 11px 24px;position:relative;font-size:13px}.check li:before{content:"✓";position:absolute;left:0;color:var(--forest);font-weight:800}.bar{height:13px;border-radius:10px;background:#d7cebc;overflow:hidden;margin:24px 0 10px}.bar i{display:block;width:4.76%;height:100%;background:var(--forest)}footer{background:var(--forest);color:white;padding:24px 0;font-size:12px}.foot{display:flex;justify-content:space-between}.overlay{position:fixed;inset:0;background:var(--ivory);z-index:100;display:none;grid-template-rows:auto 1fr auto;padding:32px 45px}.overlay.open{display:grid}.top,.controls{display:flex;justify-content:space-between;align-items:center;color:var(--muted);text-transform:uppercase;letter-spacing:.12em;font-size:10px}.top button,.controls button{border:0;background:transparent;color:var(--forest);font-weight:800;cursor:pointer}.slide{display:grid;align-content:center;max-width:1120px;margin:auto}.slide small{color:var(--gold);text-transform:uppercase;letter-spacing:.18em;font-weight:800}.slide h2{font:500 clamp(54px,7vw,100px)/1 Georgia,serif;letter-spacing:-.05em;margin:20px 0 50px}.slide p{max-width:820px;color:var(--muted);font-size:20px;line-height:1.65}.dots{display:flex;gap:8px}.dots i{width:8px;height:8px;border-radius:50%;background:var(--rule)}.dots i.on{background:var(--forest)}@media(max-width:900px){header{grid-template-columns:1fr auto}nav{display:none}.hero,.section-head{grid-template-columns:1fr}.map{height:230px}.metrics{grid-template-columns:1fr 1fr}.metric:nth-child(2){border:0}.why,.evidence{grid-template-columns:1fr}.evidence .card:first-child{grid-row:auto}}@media(max-width:600px){.shell{width:calc(100% - 32px)}header{padding:0 16px}.brand{font-size:10px}.present{font-size:10px}.hero{padding-top:56px}.hero h1{font-size:65px}.subtitle{font-size:21px}.metric b{font-size:46px}.focus{align-items:flex-start;flex-direction:column;gap:16px}.section{padding:70px 0}.section h2{font-size:40px}.asset{grid-template-columns:1fr}.overlay{padding:22px 18px}.slide h2{font-size:47px}.slide p{font-size:16px}.foot{flex-direction:column;gap:7px}}@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
  </style>
</head>
<body>
  <script id="portal-data" type="application/json">__PORTAL_DATA__</script>
  <header><div class="brand">Project Falcon</div><nav><a href="#overview">Overview</a><a href="#why">Why & How</a><a href="#roadmap">Roadmap</a><a href="#deliverables">Deliverables</a><a href="#evidence">Evidence</a></nav><button class="present" id="present">Enter presentation mode</button></header>
  <main>
    <section class="hero shell" id="overview"><div><p class="eyebrow">Strategic initiative</p><h1>Project Falcon</h1><p class="subtitle">Enterprise Market Intelligence & Market Entry Programme</p><p class="phase">Gate F0 closed &nbsp;•&nbsp; Phase 1 UAE active</p><p class="summary">A governed evidence system that converts country intelligence into repeatable, auditable enterprise decisions.</p><a class="primary" href="#roadmap">View programme roadmap →</a></div><div class="map"><div class="axis"><i><span>F0</span></i><i><span>UAE</span></i><i><span>INV</span></i><i><span>M1</span></i></div></div></section>
    <section class="metrics shell" id="metrics"></section>
    <section class="focus shell"><div><p class="tag">Current focus</p><h2>PF-UAE-MKT-INV-0001</h2><p>Infrastructure Investment Pipeline</p></div><strong>Next controlled deliverable →</strong></section>
    <section class="section shell" id="why"><div class="section-head"><div><p class="eyebrow">Why / what / how</p><h2>From documents to an enterprise knowledge asset.</h2></div><p>Every new deliverable improves both the immediate decision and the reusable intelligence base behind it.</p></div><div class="why"><article class="card"><span class="tag">01</span><h3>Why</h3><p>Market-entry decisions fail when evidence is fragmented, untraceable or trapped inside one-off reports.</p></article><article class="card"><span class="tag">02</span><h3>What</h3><p>A controlled system of governance, schemas, sources, claims, figures and publication outputs.</p></article><article class="card"><span class="tag">03</span><h3>How</h3><p>One asset at a time, with reusable metadata, evidence lineage, review triggers and acceptance checks.</p></article></div></section>
    <section class="section alt" id="roadmap"><div class="shell"><div class="section-head"><div><p class="eyebrow">Roadmap</p><h2>UAE first. Validate, then scale.</h2></div><p>KSA is deliberately deferred until the UAE evidence package has completed review. The first geography becomes the repeatable delivery pattern.</p></div><div class="roadmap" id="roadmap-list"></div></div></section>
    <section class="section shell" id="deliverables"><div class="section-head"><div><p class="eyebrow">Deliverables</p><h2>A controlled portfolio, not a folder of files.</h2></div><p>Filter the controlled register to see what is approved, published or under stakeholder review.</p></div><div class="filters" id="filters"></div><div id="asset-list"></div></section>
    <section class="section alt" id="evidence"><div class="shell"><div class="section-head"><div><p class="eyebrow">Evidence readiness</p><h2>Structured enough to continue. Not yet a complete raw-data archive.</h2></div><p>The priority gap is preservation of high-value source originals and completion of remaining review triggers.</p></div><div class="evidence"><article class="card"><p class="tag">Agent readiness</p><p class="big">Operational with controls</p><p>A future agent can understand the programme, locate controlled assets and prepare the next deliverable from the repository.</p><ul class="check"><li>Programme governance and schemas present</li><li>Asset, source and figure registers present</li><li>Deliverable lineage is traceable</li><li>Repository operating instructions are explicit</li></ul></article><article class="card"><p class="tag">Source preservation</p><p class="big">4 archived originals</p><div class="bar"><i></i></div><p><strong>80 of 84</strong> sources are link-and-metadata records. Archive decision-critical, volatile and authoritative originals where licensing permits.</p></article><article class="card"><p class="tag">Priority controls</p><p><strong>01 — Archive critical evidence</strong><br>Legal, procurement, statistics and pipeline sources.</p><p><strong>02 — Close review-trigger gaps</strong><br>61 sources have triggers; 23 remain.</p><p><strong>03 — Run acceptance checks</strong><br>Validate every controlled release.</p></article></div></div></section>
  </main>
  <footer><div class="shell foot"><strong>Project Falcon</strong><span>Internal strategic programme · status baseline <span id="date"></span></span></div></footer>
  <div class="overlay" id="overlay" role="dialog" aria-modal="true" aria-label="Project Falcon presentation"><div class="top"><span id="counter"></span><button id="close">Close · Esc</button></div><div class="slide"><small id="slide-kicker"></small><h2 id="slide-title"></h2><p id="slide-body"></p></div><div class="controls"><button id="prev">← Previous</button><div class="dots" id="dots"></div><button id="next">Next →</button></div></div>
  <script>
    const data=JSON.parse(document.getElementById('portal-data').textContent);document.getElementById('date').textContent=data.generated;
    const labels=[['assets','Controlled assets'],['sources','Evidence sources'],['relationships','Source relationships'],['figures','Derived figures']];document.getElementById('metrics').innerHTML=labels.map(([k,l])=>`<article class="metric"><b>${data.metrics[k]}</b><span>${l}</span></article>`).join('');
    const stages=[['F0','Foundation','Closed','Governance, ontology, schemas and programme controls established.'],['P1','UAE baseline','Active','Country, economy, construction, workforce and institutions assembled.'],['P1','Investment pipeline','Next','Convert evidence into a prioritised opportunity pipeline.'],['P1','Entry package','Planned','Synthesize relationships, routes to market and propositions.'],['M1','Market evidence ready','Future','Validate the UAE package before activating KSA.']];document.getElementById('roadmap-list').innerHTML=stages.map(s=>`<article class="step ${s[2].toLowerCase()}"><span class="dot">${s[0]}</span><div><small>${s[2]}</small><h3>${s[1]}</h3><p>${s[3]}</p></div></article>`).join('');
    const clean=s=>(s||'').toLowerCase().replaceAll(' ','_');let filter='all';const statuses=['all','approved','published','stakeholder_review'];const filters=document.getElementById('filters'),list=document.getElementById('asset-list');function draw(){filters.innerHTML=statuses.map(s=>`<button class="${filter===s?'active':''}" data-filter="${s}">${s==='all'?'All':s.replaceAll('_',' ')}</button>`).join('');const shown=data.assets.filter(a=>filter==='all'||clean(a.status)===filter);list.innerHTML=shown.map(a=>`<article class="asset"><div><strong>${a.asset_id}</strong><span>${a.title}</span></div><em class="status ${clean(a.status)}">${a.status}</em></article>`).join('');filters.querySelectorAll('button').forEach(b=>b.onclick=()=>{filter=b.dataset.filter;draw()})}draw();
    const slides=[['The why','Turn fragmented market evidence into an enterprise decision system.','Project Falcon creates a governed, traceable intelligence base for market entry—so future reports can be produced consistently, challenged confidently and updated without losing lineage.'],['The what','One controlled chain from source to decision.','Governance manuals, canonical schemas, evidence registers, country intelligence, publication outputs and machine-readable metadata are maintained as one programme.'],['The how','Research once. Structure it. Reuse it.','Each deliverable captures claims, sources, figures, metadata and review triggers; each future agent begins from repository state—not chat history.'],['Progress','Gate F0 is closed and the UAE baseline is active.','Fourteen controlled assets anchor the programme. Five UAE intelligence packages are in stakeholder review, with the Infrastructure Investment Pipeline next.'],['Decision','Complete and validate the UAE package before geographic expansion.','KSA remains intentionally deferred. Archive the most decision-critical raw evidence, complete the investment pipeline and prepare the UAE package for Gate M1.']];let n=0;const overlay=document.getElementById('overlay');function slide(){document.getElementById('counter').textContent=`Project Falcon · ${n+1}/${slides.length}`;document.getElementById('slide-kicker').textContent=slides[n][0];document.getElementById('slide-title').textContent=slides[n][1];document.getElementById('slide-body').textContent=slides[n][2];document.getElementById('dots').innerHTML=slides.map((_,i)=>`<i class="${i===n?'on':''}"></i>`).join('');document.getElementById('prev').disabled=n===0;document.getElementById('next').disabled=n===slides.length-1}document.getElementById('present').onclick=()=>{n=0;slide();overlay.classList.add('open')};document.getElementById('close').onclick=()=>overlay.classList.remove('open');document.getElementById('prev').onclick=()=>{if(n>0)n--;slide()};document.getElementById('next').onclick=()=>{if(n<slides.length-1)n++;slide()};document.addEventListener('keydown',e=>{if(!overlay.classList.contains('open'))return;if(e.key==='Escape')overlay.classList.remove('open');if(e.key==='ArrowRight'&&n<slides.length-1){n++;slide()}if(e.key==='ArrowLeft'&&n>0){n--;slide()}});
  </script>
</body>
</html>
'''


if __name__ == "__main__":
    main()

