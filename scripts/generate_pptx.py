#!/usr/bin/env python3
"""Generate Paradigm_SEO_and_Content_Strategy_Executive_Summary.pptx"""
from pathlib import Path
import json
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "deliverables/data/strategy_full.json").read_text())
CHARTS = ROOT / "deliverables/charts"
OUT = ROOT / "deliverables" / "Paradigm_SEO_and_Content_Strategy_Executive_Summary.pptx"

GREEN = RGBColor(0x0B, 0x6E, 0x4F)
DARK = RGBColor(0x1A, 0x20, 0x2C)
GRAY = RGBColor(0x4A, 0x55, 0x68)


def set_run(run, size=14, bold=False, color=DARK):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Calibri"


def add_title(slide, text, subtitle=None):
    box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12.3), Inches(0.6))
    tf = box.text_frame
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = text
    set_run(r, 26, True, GREEN)
    if subtitle:
        box2 = slide.shapes.add_textbox(Inches(0.5), Inches(0.75), Inches(12.3), Inches(0.4))
        p2 = box2.text_frame.paragraphs[0]
        r2 = p2.add_run()
        r2.text = subtitle
        set_run(r2, 12, False, GRAY)


def add_bullets(slide, lines, left=0.5, top=1.3, width=12.3, height=5.5, size=14):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = 0
        r = p.add_run()
        r.text = "• " + line
        set_run(r, size, False, DARK)
        p.space_after = Pt(8)


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 1 Title / current state
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Paradigm° SEO & Content Strategy", "Executive summary for 66degrees leadership | Research date 3 Dec 2026 (IST context)")
    add_bullets(slide, [
        "Live product taxonomy: Paradigm° Data, Paradigm°OS, Paradigm° Legacy (Analytics capability on separate offering page).",
        "Ahrefs DR 45 | ~5.3K referring domains | ~35K backlinks (82% dofollow) — retrieved 3 Dec 2026.",
        "HypeStat/SEMrush proxy: ~1.7K organic traffic, 368 keywords, ~285 indexed pages (May 2025 snapshot; stale).",
        "Ubersuggest project NOT connected (cursor-origin auth declined) — keyword difficulty/positions & full backlink gap incomplete.",
        "Biggest unlock: fix CMS defects + publish commercial clusters competitors under-serve (mainframe, Looker, Gemini Industries).",
    ], top=1.4, size=15)

    # 2 Competitive landscape
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Competitive landscape", "Classification evidence-based; SEO metrics from Ahrefs")
    if (CHARTS / "01_domain_rating.png").exists():
        slide.shapes.add_picture(str(CHARTS / "01_domain_rating.png"), Inches(0.4), Inches(1.2), width=Inches(7.2))
    add_bullets(slide, [
        "A Direct GCP peers: Quantiphi, Egen, Onix, SADA/Insight, Searce, Zencore.",
        "B Data specialists: Datatonic, Pythian.",
        "C Enterprise AI/mod: Grid Dynamics, Slalom, Rackspace, Thoughtworks.",
        "D Broad strategic: EPAM, Cognizant, Deloitte.",
        "White space: Google-exclusive multi-estate modernization OS → agentic workflows.",
    ], left=7.8, top=1.3, width=5.2, height=5.8, size=13)

    # 3 SEO opportunity
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "SEO opportunity", "Authority is mid-pack among boutiques; organic footprint is the constraint")
    img = CHARTS / "07_traffic_vs_authority.png"
    if img.exists():
        slide.shapes.add_picture(str(img), Inches(0.4), Inches(1.2), width=Inches(6.8))
    add_bullets(slide, [
        "66degrees DR 45 sits near Searce/Onix/Datatonic — but organic keyword footprint (~368) trails content-mature peers.",
        "Broad SIs (DR 77–92) win via content libraries + brand SERPs — do not chase Deloitte DR; win niche commercial intent.",
        "Solorai: US 'gemini enterprise' ~22.2K/mo (+2,983% YoY); 'agentic ai' ~90.5K (concept declining); 'ai agents' +49%.",
        "Priority: commercial pages with retrieved or high-intent demand + CMS hygiene.",
    ], left=7.5, top=1.3, width=5.5, size=13)

    # 4 Backlink opportunity
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Backlink opportunity", "Sample-validated targets — not a full Ubersuggest gap crawl")
    if (CHARTS / "23_opp_priority.png").exists():
        slide.shapes.add_picture(str(CHARTS / "23_opp_priority.png"), Inches(0.4), Inches(1.2), width=Inches(6.5))
    add_bullets(slide, [
        "Top pursuits: Google Cloud co-marketing/Cloud OnAir; DATAVERSITY; CMSWire; Towards Data Science; dbt ecosystem; Fortune/TheStreet via PR.",
        "Shared sample referrers across peers: cloud.google.com, builtin.com, crunchbase.com, revenuebase.ai.",
        "Investigate 5.3K RD vs DR 45 — quality mix may include low-value directories.",
        "Targets are pursuits, not guaranteed links.",
    ], left=7.2, top=1.3, width=5.7, size=13)

    # 5 Content gaps
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Content & technical gaps", "From live site audit 3 Dec 2026")
    add_bullets(slide, [
        "404s with brand references: /agentic-labs, /industry, /industry/healthcare, /paradigm.",
        "Miswired duplicates (Blueprint stub): cloud-modernization, agentic-ai-lifecycle-management, ai-managed-services.",
        "Miswired: /microstrategy-to-looker serves Modernize-for-AI content.",
        "Naming conflict: Prism° vs Paradigm° on data modernization page.",
        "Insights mix overweight awards/news vs durable commercial guides.",
        "robots.txt Disallow:/ for * while allowing Googlebot — confirm intent for Bing/other.",
        "Missing public Tokenomics explainer despite llms.txt claim.",
    ], top=1.3, size=15)

    # 6 Six pillars
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Six content pillars (prioritized, not equal)", "Aligned to live Paradigm° + evidence of demand/whitespace")
    if (CHARTS / "16_assets_by_pillar.png").exists():
        slide.shapes.add_picture(str(CHARTS / "16_assets_by_pillar.png"), Inches(0.3), Inches(1.15), width=Inches(6.8))
    add_bullets(slide, [
        "1 Agentic modernization / Paradigm°OS (incl. Gemini Enterprise).",
        "2 Data modernization / Paradigm° Data.",
        "3 Mainframe & app modernization / Paradigm° Legacy — whitespace vs GCP peers.",
        "4 Analytics modernization / Looker — under-served SEO territory.",
        "5 Infrastructure modernization — rebuild missing true page.",
        "6 Governance, ops & adoption — enterprise trust layer.",
    ], left=7.3, top=1.2, width=5.6, size=13)

    # 7 Top 10 assets
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Top 10 recommended content assets", "Scored 100-pt model — see Excel for components")
    if (CHARTS / "17_title_priority.png").exists():
        slide.shapes.add_picture(str(CHARTS / "17_title_priority.png"), Inches(0.4), Inches(1.1), width=Inches(12.4))

    # 8 Industry focus
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Industry focus", "Prioritized by live proof + search evidence — not assumptions")
    add_bullets(slide, [
        "1 Retail & CPG — existing page + Gemini Enterprise retailer success story.",
        "2 Financial Services — mainframe + governed agents; refresh page (remove retail bleed).",
        "3 Healthcare — strong search demand but /industry/healthcare is 404 (create).",
        "4 Manufacturing — refresh existing page; fix template bleed.",
        "5 Supply chain — existing page + stories; add Paradigm°OS examples.",
        "Telecom — not prioritized; insufficient public proof on live site.",
    ], top=1.3, size=16)

    # 9 Roadmap
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "12-month roadmap", "Capacity-constrained (~1–2 writers + SME reviews)")
    if (CHARTS / "19_monthly_roadmap.png").exists():
        slide.shapes.add_picture(str(CHARTS / "19_monthly_roadmap.png"), Inches(0.4), Inches(1.15), width=Inches(7.0))
    add_bullets(slide, [
        "Days 0–60: CMS fixes, redirects, naming cleanup, robots review.",
        "Q1: P1 pillars — Gemini Industries, readiness scorecard, Looker, mainframe expansion.",
        "Q2–Q3: Data playbooks, governance framework, industry refreshes, outreach.",
        "Q4: Original research report (backlink magnet) + measurement hardening.",
        "Parallel: digital PR / partner co-marketing every month.",
    ], left=7.6, top=1.2, width=5.3, size=13)

    # 10 Measurement
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Measurement framework", "Rankings ≠ business success")
    if (CHARTS / "28_conversion_framework.png").exists():
        slide.shapes.add_picture(str(CHARTS / "28_conversion_framework.png"), Inches(0.3), Inches(1.1), width=Inches(7.2))
    add_bullets(slide, [
        "SEO: GSC + GA4 non-brand organic, priority keyword positions.",
        "Authority: new relevant RD, editorial/partner links (Ahrefs/Ubersuggest).",
        "Content: publishes/updates, CTA clicks, downloads, assisted conversions.",
        "Pipeline: MQL → SAL → opportunity sourced/influenced in CRM.",
        "Combine tools without double-counting: one system of record per KPI.",
    ], left=7.7, top=1.2, width=5.2, size=13)

    # 11 Investment priorities
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Investment priorities", "What leadership should fund first")
    add_bullets(slide, [
        "1 Technical SEO / CMS remediation sprint (unblocks all content ROI).",
        "2 Connect Ubersuggest + GSC + GA4 (replace proxy metrics with operating data).",
        "3 P1 content engine: Gemini Industries, Looker migration, mainframe pillar, readiness tool.",
        "4 Digital PR + Google Cloud co-marketing for Priority 1 domains.",
        "5 Original research (State of Agentic Modernization) as authority flywheel.",
        "6 Industry pages: healthcare create; FS/retail refresh with Paradigm° proof.",
        "Do not: spray thin AI blog posts; chase Deloitte-scale DR; invent SaaS claims.",
    ], top=1.3, size=15)

    # 12 Closing / data gaps
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "Data gaps & next access needed", "Transparent limitations")
    add_bullets(slide, [
        "Ubersuggest: domain analytics, keyword DB, full backlink gap, position tracking.",
        "Google Search Console & GA4: actual queries, clicks, conversions.",
        "CRM/Apollo: pipeline attribution for content.",
        "Full Ahrefs/Moz for link quality audit of 5.3K referring domains.",
        "Deliverables: Word report, Excel workbook, this deck — see repo /deliverables.",
    ], top=1.3, size=16)

    prs.save(OUT)
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
