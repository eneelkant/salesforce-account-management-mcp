#!/usr/bin/env python3
"""Generate Paradigm_Enterprise_SEO_Competitor_and_Content_Strategy.docx"""
from pathlib import Path
import json
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "deliverables/data/strategy_full.json").read_text())
CHARTS = ROOT / "deliverables/charts"
OUT = ROOT / "deliverables" / "Paradigm_Enterprise_SEO_Competitor_and_Content_Strategy.docx"


def shade_header(row):
    for cell in row.cells:
        sh = OxmlElement("w:shd")
        sh.set(qn("w:fill"), "0B6E4F")
        sh.set(qn("w:val"), "clear")
        cell._tePr = cell._tc.get_or_add_tcPr()
        cell._tc.get_or_add_tcPr().append(sh)
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.color.rgb = RGBColor(255, 255, 255)
                r.font.bold = True


def add_h(doc, text, level=1):
    return doc.add_heading(text, level=level)


def add_p(doc, text, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.name = "Calibri"
    run.font.size = Pt(11)
    return p


def add_bullets(doc, items):
    for it in items:
        p = doc.add_paragraph(it, style="List Bullet")
        for r in p.runs:
            r.font.name = "Calibri"
            r.font.size = Pt(11)


def add_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        hdr.cells[i].text = str(h)
        for p in hdr.cells[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(9)
                r.font.color.rgb = RGBColor(255, 255, 255)
    shade_header(hdr)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = "" if val is None else str(val)
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(8)
                    r.font.name = "Calibri"
    doc.add_paragraph()
    return table


def add_chart(doc, name, title, interpretation, implication, action, source):
    path = CHARTS / name
    add_h(doc, title, 3)
    if path.exists():
        doc.add_picture(str(path), width=Inches(6.2))
    else:
        add_p(doc, f"[Chart missing: {name}]")
    add_p(doc, f"Data source: {source}", bold=False)
    add_bullets(doc, [
        f"Interpretation: {interpretation}",
        f"Business implication: {implication}",
        f"Recommended action: {action}",
    ])


def main():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

    # Cover
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("66degrees — Paradigm°")
    r.bold = True
    r.font.size = Pt(28)
    r.font.color.rgb = RGBColor(0x0B, 0x6E, 0x4F)
    st = doc.add_paragraph()
    st.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = st.add_run("Enterprise SEO, Competitor Intelligence,\nBacklink Gap Analysis & 12-Month Content Strategy")
    r.font.size = Pt(16)
    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = meta.add_run("Confidential — Leadership & Marketing\nResearch compiled 3 December 2026 | Market: United States / English")
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x4A, 0x55, 0x68)
    doc.add_page_break()

    add_h(doc, "Table of contents", 1)
    toc = [
        "1. Executive summary",
        "2. Methodology and data sources",
        "3. Paradigm° positioning assessment",
        "4. Competitor classification",
        "5. Competitor SEO benchmark",
        "6. Competitor content analysis",
        "7. Backlink gap analysis",
        "8. Backlink acquisition strategy",
        "9. Existing website content audit",
        "10. Keyword research",
        "11. Keyword clusters",
        "12. Content gap analysis",
        "13. Six-pillar content strategy",
        "14. 30–40 title recommendations",
        "15. Title prioritisation analysis",
        "16. Top 10 detailed content briefs",
        "17. Industry content strategy",
        "18. Digital PR strategy",
        "19. 12-month roadmap",
        "20. KPI and analytics framework",
        "21. Risks, assumptions and recommendations",
        "22. Sources and research appendix",
    ]
    for item in toc:
        add_p(doc, item)
    doc.add_page_break()

    # 1 Executive summary
    add_h(doc, "1. Executive summary", 1)
    add_p(doc, "Paradigm° is 66degrees’ AI-native delivery platform — not a generic chatbot SaaS. Live site taxonomy centers on Paradigm° Data, Paradigm°OS, and Paradigm° Legacy, with analytics modernization evidenced on a dedicated offering page. SEO performance today is constrained less by raw referring-domain count than by thin commercial topical coverage, CMS defects, and under-built decision-stage assets relative to GCP specialist peers.")
    add_p(doc, "Five biggest SEO opportunities", bold=True)
    add_bullets(doc, [
        "Fix critical CMS/IA defects (404s, miswired offering pages, Prism°/Paradigm° naming) that waste crawl budget and destroy intent match.",
        "Own Looker / analytics modernization SEO — under-served versus agent thought leadership across the peer set.",
        "Own mainframe modernization on Google Cloud among GCP specialists — few peers productize this as Thoughtworks/EPAM do more broadly.",
        "Build Gemini Enterprise for Industries commercial cluster leveraging launch-partner proof + Solorai US demand (~22.2K/mo).",
        "Ship an AI readiness assessment scorecard (US volume ~1,900; KD 44) tied to Agentic Labs (currently 404).",
    ])
    add_p(doc, "Five highest-priority backlink targets", bold=True)
    add_bullets(doc, [
        "cloud.google.com co-marketing / customer stories / Cloud OnAir (ecosystem; competitors already featured in samples).",
        "dataversity.net (editorial; Onix sample referrer).",
        "cmswire.com (editorial; Onix sample referrer).",
        "towardsdatascience.com (technical authority; Datatonic sample referrer).",
        "getdbt.com partner/ecosystem surfaces (Datatonic sample referrer).",
    ])
    add_p(doc, "Critical caveat: Ubersuggest was not available in this environment (cursor-origin authentication declined). Authority metrics use Ahrefs free checkers; organic traffic/keyword counts use HypeStat where fresh enough; many keyword difficulties/volumes and full backlink gaps remain Data required.")

    # 2 Methodology
    add_h(doc, "2. Methodology and data sources", 1)
    add_p(doc, "Every important metric below records source, date, market, and limitations. Estimates are never treated as GA4 truth. Backlinks are never confused with referring domains. Domain Rating is never treated as Google ranking authority.")
    add_table(doc,
        ["Source", "Used for", "Date", "Limitation"],
        [
            ["Ahrefs free Website Authority Checker", "DR, backlinks, RD, dofollow %", "2026-12-03", "Rounded; no organic traffic; UR locked"],
            ["Ahrefs free Backlink Checker samples", "~20 sample referrers/domain", "2026-12-03", "Not full gap crawl"],
            ["HypeStat (often SEMrush-sourced)", "Organic traffic/keywords where available", "Varies; 66d ~May 2025", "Many competitor pages stale"],
            ["Solorai / Google Ads Keyword Planner", "Enterprise AI term volumes", "Oct 2025–Sep 2026 avg", "Rounded; Google only"],
            ["KWS Trends", "Selected US KD + volume", "Late Nov 2026", "Sparse coverage"],
            ["Live WebFetch site audits", "Positioning, IA, content quality", "2026-12-03", "No traffic"],
            ["Ubersuggest 66degrees project", "Intended primary suite", "N/A", "NOT CONNECTED"],
            ["GSC / GA4", "Actual performance", "N/A", "NOT CONNECTED"],
        ])

    # 3 Positioning
    add_h(doc, "3. Paradigm° positioning assessment", 1)
    add_p(doc, "Official live hub: https://www.66degrees.com/offerings/paradigm")
    add_bullets(doc, [
        "Paradigm° = Agentic Delivery Platform; intelligence + tooling + living business model behind engagements.",
        "Paradigm° Data — AI-ready data foundation / migration modernization (claims 50–70% / 80% faster — treat as company claims requiring proof hygiene).",
        "Paradigm°OS — agentic OS for workflow decomposition & AI-native workflow architecture; Gemini Enterprise for Industries launch partner.",
        "Paradigm° Legacy — mainframe/core-system modernization to idiomatic Google Cloud code.",
        "PR/llms-full.txt also describe Infrastructure and Analytics workstreams; Analytics appears as Paradigm° Analytics on the analytics offering page; Infrastructure lacks a clean live product tile/page (cloud-modernization URL miswired).",
        "Do not position as unverified standalone SaaS license or generic chatbot.",
    ])
    add_p(doc, "Differentiation vs traditional SI: AI used to deliver AI (Delivery Agents + FDEs + global experts); Google Cloud Diamond / Partner of the Year credentials; modernization sequenced as prerequisite to agentic enterprise.")

    # 4 Classification
    add_h(doc, "4. Competitor classification", 1)
    add_table(doc,
        ["Competitor", "Domain", "Class", "Class meaning"],
        [[c["name"], c["domain"], c["class"], DATA["class_labels"][c["class"]]] for c in DATA["competitor_classification"]])
    add_p(doc, "Not all listed firms are direct competitors. Deloitte/EPAM/Cognizant are strategic gravity wells; Zencore/Egen/Datatonic are closer delivery peers for GCP-native narratives.")

    # 5 SEO benchmark
    add_h(doc, "5. Competitor SEO benchmark", 1)
    rows = []
    cmap = {c["domain"]: c["name"] for c in DATA["competitor_classification"]}
    cmap["66degrees.com"] = "66degrees"
    for d, m in DATA["ahrefs_authority"]["domains"].items():
        hs = DATA["hypestat_organic"].get(d, {})
        rows.append([
            cmap.get(d, d), m["DR"], m["referring_domains"], m["backlinks"],
            f"{m['backlinks_dofollow_pct']}%",
            hs.get("organic_traffic") if isinstance(hs, dict) else "Data limited",
            hs.get("organic_keywords") if isinstance(hs, dict) else "Data limited",
        ])
    add_table(doc, ["Domain", "Ahrefs DR", "RD", "Backlinks", "Dofollow %", "Est. organic traffic", "Organic keywords"], rows)
    add_p(doc, "Source: Ahrefs 2026-12-03; HypeStat organic fields only where freshness/completeness allows. Quantiphi/SADA/Onix/Searce/Pythian HypeStat organic fields treated as unusable due to extreme staleness.")

    add_chart(doc, "01_domain_rating.png", "Figure 5.1 Domain Rating comparison",
              "Deloitte/Rackspace/Thoughtworks/Cognizant/EPAM occupy high-DR tier; 66degrees DR 45 clusters with mid-tier GCP SIs.",
              "Chasing mega-SI DR is the wrong game; compete on topical commercial ownership.",
              "Invest in editorial + partner links and commercial content depth.",
              "Ahrefs free Website Authority Checker, 2026-12-03")
    add_chart(doc, "04_referring_domains.png", "Figure 5.2 Referring domains",
              "66degrees shows ~5.3K RD — higher than several higher-DR peers (e.g., Quantiphi 2.5K).",
              "Possible low-quality RD inflation; DR not scaling with RD count.",
              "Run full link quality audit in Ahrefs/Ubersuggest before celebrating RD volume.",
              "Ahrefs, 2026-12-03")
    add_chart(doc, "02_organic_traffic.png", "Figure 5.3 Estimated organic traffic",
              "Where data exists, broad SIs dwarf boutique organic traffic; 66degrees ~1.7K est. organic.",
              "Content library and brand SERP share drive traffic more than DR alone.",
              "Prioritize commercial topic clusters over vanity traffic.",
              "HypeStat/SEMrush estimates; freshness varies")
    add_chart(doc, "07_traffic_vs_authority.png", "Figure 5.4 Traffic vs authority",
              "Authority without content maturity yields limited organic demand capture.",
              "66degrees is mid-authority / low-organic — classic content gap pattern.",
              "Pair authority building with pillar pages, not links alone.",
              "Ahrefs DR + HypeStat organic")

    # 6 Competitor content
    add_h(doc, "6. Competitor content analysis", 1)
    add_p(doc, "Qualitative observations from live site reviews (not fabricated traffic):")
    add_bullets(doc, [
        "Quantiphi: very mature agentic product storytelling + analyst SEO gravity; weaker multi-estate legacy modernization OS narrative.",
        "Egen/Datatonic: strong AI-ready data foundation content — closest peers for Paradigm° Data SEO.",
        "Thoughtworks: closest narrative peer on agentic + legacy modernization platforms (multi-cloud).",
        "Onix/Zencore: deep GCP trust; agentic factories emerging.",
        "Deloitte/Slalom/Cognizant: executive/governance gravity; process-agentification SEO.",
        "White space vs set: Google Cloud–exclusive modernization OS across data + mainframe + infra + analytics as prerequisite to agents.",
    ])
    add_chart(doc, "08_keywords_vs_content_depth.png", "Figure 6.1 Keywords vs content maturity",
              "Higher qualitative content maturity correlates with larger keyword footprints where data exists.",
              "66degrees must raise durable guide/playbook inventory, not only award posts.",
              "Execute pillar strategy in §13–16.",
              "HypeStat keywords + qualitative maturity scores")

    # 7 Backlink gap
    add_h(doc, "7. Backlink gap analysis", 1)
    add_p(doc, "Full competitor-vs-66degrees referring-domain gap requires Ubersuggest/Ahrefs Site Explorer. This study uses free Ahrefs samples (~20 referrers per selected competitor) plus Google Cloud ecosystem mapping. Opportunities scored on the mandated 100-point model.")
    add_p(doc, "Rejected classes: spam directories, link farms, irrelevant UGC, outdated non-editorial pages, paid manipulative links.")
    top_opps = sorted(DATA["backlink_opportunities"], key=lambda o: o["score"]["total"], reverse=True)[:12]
    add_table(doc,
        ["Target", "Category", "Competitor ref", "Score", "Priority"],
        [[o["target"], o["category"], o["competitor_ref"][:40], o["score"]["total"], o["priority"]] for o in top_opps])
    add_chart(doc, "21_rd_overlap.png", "Figure 7.1 Referring-domain overlap (sample)",
              "Common sample domains include cloud.google.com, builtin, crunchbase, revenuebase.",
              "Directories create shared links; editorial/partner links differentiate.",
              "Prioritize editorial and Google Cloud surfaces over low-value directories.",
              "Ahrefs free samples 2026-12-03")
    add_chart(doc, "22_opp_by_category.png", "Figure 7.2 Opportunities by category",
              "Mix of GCP ecosystem, publications, directories, and PR wires.",
              "Authority growth needs editorial + partner, not directories alone.",
              "Execute Priority 1 list in Excel Backlink Outreach Pipeline.",
              "Curated opportunity set")
    add_chart(doc, "23_opp_priority.png", "Figure 7.3 Priority distribution",
              "Scored opportunities concentrate in Priority 1–2.",
              "Focus finite PR capacity on ≥80 scores first.",
              "Do not pursue Reject/low-eligibility benchmarks as cold outreach.",
              "Internal scoring model")

    # 8 Backlink strategy
    add_h(doc, "8. Backlink acquisition strategy", 1)
    add_bullets(doc, [
        "Baseline before targets: Ahrefs RD 5.3K / DR 45 on 2026-12-03 — audit quality before setting numeric RD growth KPIs.",
        "12-month pursuit plan (not guaranteed wins): Q1 8, Q2 6, Q3 4, Q4 2 high-relevance placements.",
        "Owners: Alliances (GCP), Content (editorial bylines), PR (wires/roundups), Demand Gen (directories).",
        "Never invent personal emails; use public contribute/partner routes listed in Excel.",
        "Required assets: customer stories, original research, technical deep-dives, webinars.",
    ])
    add_chart(doc, "25_outreach_roadmap.png", "Figure 8.1 Outreach roadmap",
              "Front-load pursuits while CMS fixes land.",
              "Link acquisition without indexable commercial pages wastes equity.",
              "Sequence: fix pages → publish P1 assets → pitch.",
              "Planning model")

    # 9 Content audit
    add_h(doc, "9. Existing website content audit", 1)
    add_p(doc, "Sitemap lists ~312 URLs (95 insights, 86 success stories, 26 offerings, 7 industry URLs). Critical defects dominate near-term SEO ROI.")
    add_table(doc,
        ["Issue", "URLs / evidence", "Action"],
        [
            ["404", "/agentic-labs, /industry, /industry/healthcare, /paradigm", "Create or redirect"],
            ["Miswired duplicate Blueprint", "cloud-modernization; agentic-ai-lifecycle-management; ai-managed-services", "Rebuild true pages"],
            ["Miswired", "/microstrategy-to-looker → Modernize-for-AI content", "Rebuild Looker migration page"],
            ["Naming conflict", "Prism° vs Paradigm° on data modernization page", "Editorial fix"],
            ["Template bleed", "Retail copy on FS/manufacturing pages", "Rewrite"],
            ["robots.txt", "Disallow:/ for User-agent * (Googlebot allowed)", "Confirm intentional"],
        ])
    add_p(doc, "Strongest current commercial pages: /offerings/paradigm, agentic-data-platform-modernization, mainframe-modernization-to-google-cloud, agentic-analytics-platform-modernization, agent-development-framework.")
    add_chart(doc, "15_content_gap_counts.png", "Figure 9.1 Existing vs recommended",
              "Deep Paradigm-aligned pages are few relative to 35 scored recommendations.",
              "Refresh + net-new both required.",
              "Use Excel audit sheet for URL-level actions.",
              "Site audit + strategy model")

    # 10 Keywords
    add_h(doc, "10. Keyword research", 1)
    add_p(doc, "US market primary. Retrieved volumes:")
    add_table(doc,
        ["Keyword", "US volume", "KD", "Source", "Intent"],
        [[k["keyword"], k.get("us_volume"), k.get("kd", "n/a"), k.get("source"), k.get("intent")] for k in DATA["keywords_retrieved"]])
    add_p(doc, "Dozens of strategy-critical terms (mainframe modernization, Looker migration, BigQuery migration exact, VMware migration, etc.) remain Data required pending Ubersuggest/GKP. They are still mapped into clusters using SERP intent and competitive whitespace — without invented volumes.")
    add_chart(doc, "10_demand_vs_difficulty.png", "Figure 10.1 Demand vs difficulty (retrieved only)",
              "AI readiness assessment (1.9K, KD44) and data migration services (1.6K, KD48) are attainable commercial-adjacent terms.",
              "Long-tail variants with KD <20 are quick wins.",
              "Build scorecard + data migration commercial pages.",
              "KWS Trends")
    add_chart(doc, "13_position_gap_data_required.png", "Figure 10.2 Position gap",
              "Cannot compute without ranking DB.",
              "Blind to share-of-SERP today.",
              "Connect Ubersuggest + GSC immediately.",
              "N/A")

    # 11 Clusters
    add_h(doc, "11. Keyword clusters", 1)
    add_bullets(doc, [
        "Map synonyms to one primary URL to avoid cannibalization.",
        "Paradigm hub owns platform narrative; children own Data / OS-Gemini / Legacy / Analytics / Infra.",
        "Industry pages target sector modifiers; link up to capability pillars.",
        "See Excel 'Keyword Clusters' for URL mapping.",
    ])
    add_chart(doc, "20_topic_clusters.png", "Figure 11.1 Topic cluster architecture",
              "Clusters sized by planned assets.",
              "Internal linking must encode modernization → agents → ops sequence.",
              "Implement hub-and-spoke links in CMS templates.",
              "Strategy model")

    # 12 Content gap
    add_h(doc, "12. Content gap analysis", 1)
    add_bullets(doc, [
        "Competitors cover agentic AI broadly; few own Looker migration + mainframe-on-GCP productized SEO.",
        "66degrees award/news insights outpace durable playbooks.",
        "Missing decision assets: readiness scorecard, governance framework download, BI rationalization checklist.",
        "Missing proof: Paradigm°-explicit case studies by workstream.",
        "Keyword outrank list: Data required (Ubersuggest).",
    ])

    # 13 Six pillars
    add_h(doc, "13. Six-pillar content strategy", 1)
    pillars = [
        ("1. Agentic modernization & enterprise AI transformation", "Own Paradigm°OS + Gemini Enterprise path", "CIO/CDAO/LOB", "Pilot purgatory; agent theatre", "Solorai shows productized Gemini Enterprise demand rising", "Very high", "gemini enterprise; enterprise AI transformation; AI readiness assessment"),
        ("2. Data modernization for AI", "Paradigm° Data as AI-ready foundation", "CDAO/VP Data", "Siloed/undocumented estates", "Data migration services US ~1.6K; related long-tails", "Very high", "AI-ready data; BigQuery migration; data migration and modernization services"),
        ("3. Mainframe & application modernization", "Paradigm° Legacy whitespace vs GCP boutiques", "CIO/CTO", "Risk of core exit", "Volume Data required; strategic whitespace HIGH", "Very high", "mainframe modernization; AI-assisted code modernization"),
        ("4. Infrastructure modernization", "Rebuild missing true page; VMware→GCP", "Infra VP", "VMware exit costing/mapping", "Volume Data required", "High once page exists", "VMware migration; infrastructure modernization"),
        ("5. Analytics modernization", "Looker/LookML agent-ready semantic layer", "CDAO/BI leader", "Legacy BI sprawl", "Under-served SERPs; autocomplete confirms intent", "Very high", "Looker migration; LookML; MicroStrategy to Looker"),
        ("6. Agentic ops, governance & adoption", "Trust layer for enterprise buyers", "CISO/Risk/CHRO", "Ungoverned agents; poor adoption", "Governance demand stronger in EU but required for US enterprise deals", "High", "AI governance framework; AI observability; human-in-the-loop AI"),
    ]
    for title, obj, personas, pain, demand, commercial, kws in pillars:
        add_h(doc, title, 2)
        add_bullets(doc, [
            f"Strategic objective: {obj}",
            f"Personas: {personas}",
            f"Pain points: {pain}",
            f"Search demand evidence: {demand}",
            f"Commercial relevance: {commercial}",
            f"Primary keywords: {kws}",
            "CTA: assessment / demo / workshop aligned to pillar",
            "KPIs: non-brand organic to pillar URLs; CTA CR; influenced pipeline",
        ])
    add_chart(doc, "09_opportunity_by_pillar.png", "Figure 13.1 Opportunity by pillar",
              "Average demand-score components differ; pillars are intentionally unequal.",
              "Allocate more production to agentic, data, mainframe, analytics.",
              "Do not force equal publishing volume.",
              "Title scoring model")

    # 14 Titles
    add_h(doc, "14. Title recommendations (35)", 1)
    add_table(doc,
        ["#", "Title", "Pillar", "Primary KW", "Vol", "Score", "Tier"],
        [[t["id"], t["proposed_title"][:70], t["pillar"][:22], t["primary_keyword"][:28],
          t["search_volume"] if t["search_volume"] is not None else "DR*",
          t["score"]["total"], t["score"]["tier"]] for t in DATA["content_titles"]])
    add_p(doc, "*DR = Data required / qualitative demand used in scoring with disclosure in Excel Volume notes. Full 21-field detail for each title is in Excel 'Content Title Scoring'.")

    # 15 Prioritisation
    add_h(doc, "15. Title prioritisation analysis", 1)
    add_p(doc, "Score = Search demand (20) + Ranking opportunity (15) + Commercial intent (20) + Paradigm° relevance (20) + Competitive gap (15) + Backlink potential (10). Components shown in Excel with live SUM formula.")
    add_chart(doc, "17_title_priority.png", "Figure 15.1 Top 15 titles by score",
              "Highest scores combine product fit with commercial intent and whitespace.",
              "Brief and produce top 10 first.",
              "See §16 briefs.",
              "Internal model")
    add_chart(doc, "14_priority_matrix.png", "Figure 15.2 Priority matrix",
              "Upper-right = high demand + high commercial.",
              "Balance a few high-demand plays with whitespace commercial pages.",
              "Avoid low-commercial award posts as SEO core.",
              "Internal model")

    # 16 Top 10 briefs
    add_h(doc, "16. Top 10 detailed content briefs", 1)
    for i, t in enumerate(DATA["content_titles"][:10], 1):
        add_h(doc, f"16.{i} {t['proposed_title']}", 2)
        slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in t["primary_keyword"]).strip("-")
        add_bullets(doc, [
            f"Objective: Rank and convert on {t['primary_keyword']} while proving {t['unique_angle']}.",
            f"Audience / persona: {t['target_persona']}",
            f"Primary keyword: {t['primary_keyword']}",
            f"Secondary keywords: {t['secondary_keywords']}",
            f"Search intent / funnel: {t['search_intent']} / {t['funnel_stage']}",
            f"Suggested title: {t['proposed_title']}",
            f"Meta title: {t['proposed_title'][:60]}",
            f"Meta description: {t['proposed_title'][:140]}… Learn how 66degrees Paradigm° helps.",
            f"URL slug: /insights/{slug} or /offerings/{slug} per format ({t['format']})",
            f"H1: {t['proposed_title']}",
            "H2/H3 outline: (1) Executive context & buyer problem (2) Why status quo fails (3) Capability / method (4) Architecture or framework diagram (5) Implementation steps (6) Risks & governance (7) Proof / metrics methodology (8) FAQs (9) CTA",
            f"Questions to answer: {t['buyer_problem']}; how measured; what Google Cloud services; what humans still own.",
            f"Competitor pages to study: {t['competitor_coverage']}",
            f"Existing 66degrees page: {t['existing_66degrees_page']}",
            "Evidence required: customer-approved metrics, Google Cloud docs citations, no fabricated benchmarks.",
            f"Original insights needed: {t['unique_angle']}",
            "Suggested diagrams: sequenced architecture; RACI for human-in-the-loop; before/after operating model.",
            "Suggested tables: comparison of approaches; timeline; KPI scorecard.",
            f"Internal links: {t['internal_links']}",
            f"External reference / backlink potential: {t['external_backlink_potential']}",
            f"CTA: {t['cta']}",
            "Conversion objective: assessment request / MQL",
            "Distribution: organic, LinkedIn executive posts, Google Cloud partner channels, nurture email, sales enablement PDF.",
            f"Priority score: {t['score']['total']} ({t['score']['tier']}) — {t['priority_reason']}",
            f"Format / word count: {t['format']} / {t['word_count']}",
        ])

    # sample briefs note for top 5 already included above in detail

    # 17 Industry
    add_h(doc, "17. Industry content strategy", 1)
    add_p(doc, "Prioritization uses live site proof + Solorai sector search evidence (English-language markets figures where cited — not always US-only isolation).")
    add_table(doc,
        ["Industry", "Priority", "Why", "Landing page action"],
        [
            ["Retail & CPG", "1", "Page + Gemini retailer success story", "Refresh; cluster case + Paradigm°OS"],
            ["Financial Services", "2", "Mainframe + governance fit", "Refresh; remove retail bleed"],
            ["Healthcare", "3", "High search; page 404", "CREATE /industry/healthcare"],
            ["Manufacturing", "4", "Page exists; clean template", "Refresh"],
            ["Supply Chain", "5", "Page + stories", "Add OS use cases"],
            ["Telecom", "Defer", "Insufficient live proof", "Do not create yet"],
        ])

    # 18 Digital PR
    add_h(doc, "18. Digital PR / off-page SEO plan", 1)
    add_bullets(doc, [
        "Google Cloud partner ecosystem: awards pages, Find a Partner, customer stories, Cloud OnAir, Marketplace where eligible.",
        "Editorial: DATAVERSITY, CMSWire, TDS, SmartData Collective, business media via agency.",
        "Wires: continue PR Newswire; alternate Business Wire for Tier-1.",
        "Directories: only relevant partner/MSP lists — not spam.",
        "Analyst relations: Everest/other mentions already appear in insights — convert into durable hub pages.",
        "Original research in Q4 as link magnet.",
        "Targets for new relevant RD / placements: set only after link-quality baseline audit; do not invent growth % without baseline hygiene.",
    ])
    add_chart(doc, "24_relevance_authority.png", "Figure 18.1 Targets by relevance & authority",
              "Priority 1 targets combine topical fit with meaningful DR.",
              "High-DR low-relevance links underperform for pipeline.",
              "Pitch with asset-market fit.",
              "Ahrefs DR + scoring")

    # 19 Roadmap
    add_h(doc, "19. 12-month execution roadmap", 1)
    add_p(doc, "Capacity assumption: ~1–2 content producers, shared SME time, limited design, alliances bandwidth for GCP co-marketing. Monthly publish/refresh capacity ramps 2→4 assets, totaling 35 scored titles plus ongoing CMS remediation.")
    add_bullets(doc, [
        "Month 1–2: CMS fixes; redirects; naming; robots review; Gemini Industries page; readiness scorecard kickoff; mainframe expansion outline.",
        "Month 3–4: Looker pillar; BigQuery playbook; data hub cleanup; first Priority 1 outreach wave.",
        "Month 5–8: Governance framework; infra page rebuild; industry refreshes; ADF/managed services true pages; steady outreach.",
        "Month 9–10: Comparison/decision assets; Tokenomics public explainer; case study production.",
        "Month 11–12: State of Agentic Modernization report; measurement hardening; plan FY+1.",
    ])
    add_chart(doc, "19_monthly_roadmap.png", "Figure 19.1 Monthly production",
              "Capacity-constrained plan.",
              "Prevents thin content spray.",
              "Protect SME review time in resourcing.",
              "Planning model")
    add_chart(doc, "26_publishing_cumulative.png", "Figure 19.2 Cumulative publishing",
              "Library compounds through year.",
              "Authority compounds if linked and promoted.",
              "Do not pause outreach until Q4.",
              "Planning model")

    # 20 KPI
    add_h(doc, "20. KPI and analytics framework", 1)
    add_p(doc, "Systems of record: GSC (queries/impressions/clicks/position), GA4 (sessions/engagement/events), Ahrefs/Ubersuggest (RD/backlinks/estimates), CRM (MQL/SAL/opp/pipeline). Avoid double-counting by assigning each KPI one primary system; use content-assisted vs content-sourced flags in CRM.")
    add_chart(doc, "27_kpi_baseline.png", "Figure 20.1 Baseline snapshot",
              "Mixed-source baseline only.",
              "Cannot operate marketing on proxies alone.",
              "Connect GA4/GSC in first 30 days.",
              "Ahrefs + HypeStat proxies")
    add_chart(doc, "28_conversion_framework.png", "Figure 20.2 Conversion framework",
              "Traffic is necessary but insufficient.",
              "Optimize for qualified meetings and influenced pipeline.",
              "Instrument CTAs per pillar.",
              "Measurement design")

    # 21 Risks
    add_h(doc, "21. Risks, assumptions and recommendations", 1)
    add_p(doc, "Assumptions", bold=True)
    add_bullets(doc, [
        "Live website taxonomy supersedes older four-tile Infrastructure/Analytics product framing when conflicting.",
        "Company performance claims (50–70% faster, etc.) are marketing claims — content must cite approved proof.",
        "US/English remains primary market.",
    ])
    add_p(doc, "Risks", bold=True)
    add_bullets(doc, [
        "Publishing into broken CMS templates wastes budget.",
        "Low-quality RD may mask true authority; aggressive directory link building could worsen profile.",
        "Broad 'agentic ai' head terms are dominated by platforms/media — better as supporting than primary commercial targets.",
        "Without GSC/Ubersuggest, teams may overfit to incomplete proxies.",
    ])
    add_p(doc, "Recommendations", bold=True)
    add_bullets(doc, [
        "Fund a 60-day technical SEO/CMS sprint immediately.",
        "Connect Ubersuggest + GSC + GA4.",
        "Execute Top 10 briefs with SME + legal review.",
        "Run Priority 1 backlink pursuits tied to new assets.",
        "Produce Paradigm°-explicit case studies per workstream.",
    ])

    # 22 Appendix
    add_h(doc, "22. Sources and research appendix", 1)
    add_bullets(doc, [
        "https://www.66degrees.com/ and /offerings/paradigm — live positioning",
        "https://www.66degrees.com/llms-full-txt — approved AI reference (June 2026 note on page)",
        "https://www.prnewswire.com/news-releases/66degrees-launches-paradigm-to-close-the-modernization-gap-for-the-agentic-enterprise-302711134.html",
        "https://cloud.google.com/find-a-partner/partner/66degrees",
        "https://cloud.google.com/awards/partners",
        "https://ahrefs.com/website-authority-checker/ and backlink-checker samples — 2026-12-03",
        "https://hypestat.com/info/66degrees.com (and peer pages where usable)",
        "https://solorai.com/insights/research/enterprise-ai-demand-2026/",
        "https://www.kwstrends.com/keywords/us/data-migration-services",
        "https://www.kwstrends.com/keywords/us/ai-readiness-assessment",
        "Competitor homepages listed in §4",
        "Excel workbook: Paradigm_Enterprise_SEO_Analytics_and_Content_Roadmap.xlsx",
        "Charts: deliverables/charts/*.png",
    ])
    add_p(doc, "End of report.")

    doc.save(OUT)
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
