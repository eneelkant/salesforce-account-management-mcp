#!/usr/bin/env python3
"""Generate Paradigm_Enterprise_SEO_Analytics_and_Content_Roadmap.xlsx"""
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from datetime import date, datetime

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "deliverables/data/strategy_full.json").read_text())
OUT = ROOT / "deliverables" / "Paradigm_Enterprise_SEO_Analytics_and_Content_Roadmap.xlsx"

HEADER_FILL = PatternFill("solid", fgColor="0B6E4F")
HEADER_FONT = Font(color="FFFFFF", bold=True, name="Calibri", size=11)
TITLE_FONT = Font(bold=True, size=14, color="0B6E4F")
THIN = Border(
    left=Side(style="thin", color="CBD5E0"),
    right=Side(style="thin", color="CBD5E0"),
    top=Side(style="thin", color="CBD5E0"),
    bottom=Side(style="thin", color="CBD5E0"),
)
WRAP = Alignment(wrap_text=True, vertical="top")


def style_header(ws, row=1, cols=1):
    for c in range(1, cols + 1):
        cell = ws.cell(row, c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = THIN
    ws.auto_filter.ref = f"A1:{get_column_letter(cols)}{ws.max_row}"
    ws.freeze_panes = "A2"


def autosize(ws, max_width=42):
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        length = 0
        for cell in col[:80]:
            if cell.value:
                length = max(length, min(len(str(cell.value)), max_width))
        ws.column_dimensions[letter].width = max(12, length + 2)


def add_rows(ws, headers, rows):
    ws.append(headers)
    for r in rows:
        ws.append(r)
    style_header(ws, 1, len(headers))
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=len(headers)):
        for cell in row:
            cell.border = THIN
            cell.alignment = WRAP
    autosize(ws)


def main():
    wb = Workbook()

    # 1 Executive Dashboard
    ws = wb.active
    ws.title = "Executive Dashboard"
    ws["A1"] = "Paradigm° SEO & Content Strategy — Executive Dashboard"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = f"Retrieved / compiled: 2026-12-03 | Market: US/English | Ubersuggest: NOT CONNECTED"
    ws["A3"] = "Primary authority source: Ahrefs free Website Authority Checker | Organic estimates: HypeStat/SEMrush where fresh enough"
    metrics = [
        ("Metric", "Value", "Source", "Date", "Limitation"),
        ("Ahrefs Domain Rating (66degrees.com)", 45, "Ahrefs", "2026-12-03", "Not Moz DA; not Google authority"),
        ("Ahrefs referring domains", "5.3K", "Ahrefs", "2026-12-03", "Rounded"),
        ("Ahrefs backlinks", "35K", "Ahrefs", "2026-12-03", "Rounded; investigate quality mix"),
        ("Dofollow backlink %", "82%", "Ahrefs", "2026-12-03", ""),
        ("Est. organic traffic", 1656, "HypeStat/SEMrush", "May 2025 snapshot", "Stale; not GA4"),
        ("Organic keywords", 368, "HypeStat/SEMrush", "May 2025 snapshot", "Top-20 estimate"),
        ("Google index (HypeStat)", 285, "HypeStat", "May 2025 snapshot", "Verify in GSC"),
        ("Monthly visits (HypeStat)", 10060, "HypeStat", "May 2025 snapshot", "All traffic, not organic-only"),
        ("Content titles scored", len(DATA["content_titles"]), "This study", "2026-12-03", ""),
        ("P1 content titles", sum(1 for t in DATA["content_titles"] if t["score"]["tier"] == "P1"), "This study", "2026-12-03", ""),
        ("Backlink opportunities curated", len(DATA["backlink_opportunities"]), "Ahrefs samples + ecosystem", "2026-12-03", "Not full gap crawl"),
        ("Priority 1 backlink targets", sum(1 for o in DATA["backlink_opportunities"] if o["priority"] == "Priority 1"), "This study", "2026-12-03", ""),
    ]
    for i, row in enumerate(metrics, start=5):
        for j, v in enumerate(row, start=1):
            ws.cell(i, j, v)
    style_header(ws, 5, 5)
    ws.freeze_panes = "A6"
    autosize(ws)

    # Chart data for DR comparison
    ws["A20"] = "DR comparison data"
    ws["A21"] = "Domain"
    ws["B21"] = "DR"
    r = 22
    for d, m in DATA["ahrefs_authority"]["domains"].items():
        ws.cell(r, 1, d)
        ws.cell(r, 2, m["DR"])
        r += 1
    chart = BarChart()
    chart.type = "bar"
    chart.title = "Ahrefs Domain Rating Comparison"
    chart.y_axis.title = "Domain"
    chart.x_axis.title = "DR"
    data_ref = Reference(ws, min_col=2, min_row=21, max_row=r - 1)
    cats = Reference(ws, min_col=1, min_row=22, max_row=r - 1)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats)
    chart.shape = 4
    chart.height = 12
    chart.width = 18
    ws.add_chart(chart, "D20")

    # 2 Competitor Benchmark
    ws = wb.create_sheet("Competitor Benchmark")
    rows = []
    class_map = {c["domain"]: c for c in DATA["competitor_classification"]}
    class_map["66degrees.com"] = {"name": "66degrees", "class": "Self", "url": "https://www.66degrees.com/"}
    for d, m in DATA["ahrefs_authority"]["domains"].items():
        meta = class_map.get(d, {})
        hs = DATA["hypestat_organic"].get(d, {})
        rows.append([
            meta.get("name", d),
            d,
            meta.get("class", ""),
            DATA["class_labels"].get(meta.get("class", ""), "Self / subject domain" if d == "66degrees.com" else ""),
            m["DR"],
            m["backlinks"],
            m["backlinks_num"],
            m["backlinks_dofollow_pct"],
            100 - m["backlinks_dofollow_pct"],
            m["referring_domains"],
            m["referring_domains_num"],
            m["rd_dofollow_pct"],
            hs.get("organic_traffic") if isinstance(hs, dict) else None,
            hs.get("organic_keywords") if isinstance(hs, dict) else None,
            hs.get("freshness") if isinstance(hs, dict) else "n/a",
            "Ahrefs 2026-12-03",
            meta.get("url", ""),
        ])
    add_rows(ws, [
        "Competitor", "Domain", "Class", "Class label", "Ahrefs DR", "Backlinks (display)", "Backlinks (num)",
        "Dofollow %", "Nofollow % (derived)", "Referring domains (display)", "Referring domains (num)",
        "RD dofollow %", "Est. organic traffic (HypeStat)", "Organic keywords (HypeStat)",
        "HypeStat freshness", "Authority source/date", "URL"
    ], rows)

    # 3 Competitor Keywords — limited retrieved
    ws = wb.create_sheet("Competitor Keywords")
    add_rows(ws, [
        "Keyword", "US volume", "KD", "Intent", "Pillar", "Source", "Period/Updated", "YoY US", "Notes",
        "66degrees position", "Competitor ranking"
    ], [[
        k["keyword"], k.get("us_volume"), k.get("kd"), k.get("intent"), k.get("pillar"),
        k.get("source"), k.get("period") or k.get("updated"), k.get("yoy_us"),
        "Position data requires Ubersuggest/GSC", "Data required", "Data required"
    ] for k in DATA["keywords_retrieved"]])
    ws.append([])
    ws.append(["Keywords with volume NOT retrieved — require Ubersuggest/GKP"])
    for kw in DATA["keywords_volume_unavailable_require_ubersuggest"]:
        ws.append([kw, None, None, None, None, "UNAVAILABLE", None, None, "Do not invent volume", "Data required", "Data required"])

    # 4 Competitor Top Pages — qualitative from research
    ws = wb.create_sheet("Competitor Top Pages")
    pages = [
        ["Quantiphi", "https://quantiphi.com/blog/", "Content hub", "Agentic AI industrialization", "Qualitative", "Site audit 2026-12-03", "Traffic estimate Data required"],
        ["Quantiphi", "https://quantiphi.com/blog/agentic-ai-development/", "Article", "Agentic AI development", "Qualitative", "Site audit", "Data required"],
        ["Egen", "https://egen.ai/capabilities/data/", "Capability", "Data modernization", "Qualitative", "Site audit", "Data required"],
        ["Egen", "https://egen.ai/insights/building-a-modern-lakehouse-on-google-cloud-with-apache-iceberg/", "Technical article", "Lakehouse / Iceberg", "Qualitative", "Site audit", "Data required"],
        ["Datatonic", "https://datatonic.com/insights/", "Insights hub", "Data+AI/GCP", "Qualitative", "Site audit", "Data required"],
        ["Thoughtworks", "https://www.thoughtworks.com/what-we-do/ai", "Service hub", "AI / agentic platforms", "Qualitative", "Site audit", "Data required"],
        ["Onix", "https://www.onixnet.com/blog/", "Blog", "GCP AI readiness", "Qualitative", "Site audit", "Data required"],
        ["Zencore", "https://zencore.dev/solutions/agentic-enterprise-ai", "Solution", "Agentic enterprise AI", "Qualitative", "Site audit", "Data required"],
        ["Grid Dynamics", "https://www.griddynamics.com/blog/agentic-ai", "Blog", "Agentic AI", "Qualitative", "Site audit", "Data required"],
        ["66degrees", "https://www.66degrees.com/offerings/paradigm", "Product", "Paradigm° platform", "Qualitative", "Site audit", "Data required"],
        ["66degrees", "https://www.66degrees.com/offerings/mainframe-modernization-to-google-cloud", "Solution", "Mainframe modernization", "Qualitative", "Site audit", "Data required"],
        ["66degrees", "https://www.66degrees.com/offerings/agentic-analytics-platform-modernization", "Solution", "Analytics/Looker", "Qualitative", "Site audit", "Data required"],
    ]
    add_rows(ws, ["Competitor", "URL", "Type", "Topic", "Evidence type", "Retrieved", "Est. traffic"], pages)

    # 5 Backlink Gap
    ws = wb.create_sheet("Backlink Gap")
    brows = []
    for o in DATA["backlink_opportunities"]:
        sc = o["score"]
        brows.append([
            o["target"], o["category"], o.get("source_example", ""), o.get("competitor_ref", ""),
            "", "",  # competitor target URL / anchor — sample-level only in notes
            None, None,  # DA/PA Moz — not retrieved
            "Unknown (full attributes require Ubersuggest/Ahrefs full)", "Unknown",
            o["rationale"], o.get("note", ""),
            sc["topical_relevance"], sc["audience_referral_value"], sc["editorial_quality"],
            sc["indexability_page_context"], sc["relationship_eligibility"], sc["link_placement_quality"],
            sc["total"], o["priority"], o["confidence"], o.get("reject", False),
        ])
    add_rows(ws, [
        "Referring domain / target", "Source category", "Example source URL / note", "Competitor receiving link (sample)",
        "Competitor target URL", "Anchor text", "Domain authority (Moz)", "Page authority",
        "Follow/nofollow", "Link status", "Relevance rationale", "Additional notes",
        "Topical (30)", "Audience (20)", "Editorial (20)", "Indexability (15)", "Relationship (10)", "Placement (5)",
        "Opportunity score", "Priority", "Confidence / validation", "Reject flag"
    ], brows)
    # formula reminder row
    ws.append([])
    ws.append(["Score formula", "Topical + Audience + Editorial + Indexability + Relationship + Placement (max 100)"])

    # 6 Backlink Outreach Pipeline
    ws = wb.create_sheet("Backlink Outreach Pipeline")
    orows = []
    for o in DATA["backlink_opportunities"]:
        orows.append([
            o["target"], o.get("contact_route", ""), o["rationale"], o.get("competitor_ref", ""),
            o.get("pitch", ""), o.get("asset", ""), o.get("owner", ""), o["priority"],
            o.get("follow_status", "Not started"), o.get("follow_up_date", ""),
            "Do not invent personal names/emails — use public editorial/partner routes only",
            o["score"]["total"],
        ])
    add_rows(ws, [
        "Target website", "Contact / editorial page", "Opportunity rationale", "Competitor reference",
        "Proposed pitch", "Required content asset", "Outreach owner", "Priority", "Status",
        "Follow-up date", "Contact policy", "Score"
    ], orows)
    dv = DataValidation(type="list", formula1='"Not started,Researching,Pitched,In discussion,Won,Lost,Rejected"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"I2:I{ws.max_row}")

    # 7 Existing Website Content Audit
    ws = wb.create_sheet("Existing Website Content Audit")
    audit = [
        ["https://www.66degrees.com/", "Engineering Your AI-Native Advantage with Google Cloud", "Engineering Your AI-Native Advantage with Google Cloud", "Homepage", "Google Cloud AI partner", "Commercial", "Brand", None, "Data required", "Data required", "Multiple CTAs", "Medium", "High", "Keep+Update", "Strengthen Paradigm° above fold SEO clarity"],
        ["https://www.66degrees.com/offerings/paradigm", "Paradigm°", "Paradigm°", "Product hub", "agentic delivery platform", "Commercial", "Paradigm hub", None, "Data required", "Data required", "Request assessment/demo", "Deep", "Very high", "Keep+Expand", "Primary pillar URL"],
        ["https://www.66degrees.com/offerings/agentic-data-platform-modernization", "Agentic Data Platform Modernization", "Agentic Data Platform Modernization", "Solution", "AI-ready data / data modernization", "Commercial", "Data", None, "Data required", "Data required", "Request assessment", "Deep", "Very high", "Update", "Fix Prism° vs Paradigm° naming"],
        ["https://www.66degrees.com/offerings/mainframe-modernization-to-google-cloud", "Mainframe Modernization to Google Cloud", "Mainframe Modernization to Google Cloud", "Solution", "mainframe modernization", "Commercial", "Mainframe", None, "Data required", "Data required", "Request assessment", "Deep", "Very high", "Expand", "Make definitive SEO pillar"],
        ["https://www.66degrees.com/offerings/agentic-analytics-platform-modernization", "Analytics Platform Modernization", "Analytics Platform Modernization", "Solution", "Looker migration / analytics modernization", "Commercial", "Analytics", None, "Data required", "Data required", "Request assessment", "Deep", "Very high", "Expand", "Align naming with Paradigm° Analytics"],
        ["https://www.66degrees.com/offerings/agent-development-framework", "Agent Development Framework", "Agent Development Framework", "Solution", "AI agent development", "Commercial", "Agentic", None, "Data required", "Data required", "Request assessment", "Deep", "High", "Update", "SEO title/meta + proof"],
        ["https://www.66degrees.com/offerings/cloud-modernization", "Agentic AI Strategy & Impact Blueprint (MISWIRED)", "Agentic AI Strategy & Impact Blueprint", "Broken intent", "cloud modernization", "Commercial", "Infra", None, "Data required", "Data required", "get started", "Medium", "High if fixed", "Redirect/Rebuild", "CMS miswire — duplicate Blueprint"],
        ["https://www.66degrees.com/offerings/agentic-ai-lifecycle-management", "Blueprint stub (MISWIRED)", "Agentic AI Strategy & Impact Blueprint", "Broken intent", "AI lifecycle", "Commercial", "Governance", None, "Data required", "Data required", "get started", "Medium", "High if fixed", "Rebuild", "Duplicate stub"],
        ["https://www.66degrees.com/offerings/ai-managed-services", "Blueprint stub (MISWIRED)", "Agentic AI Strategy & Impact Blueprint", "Broken intent", "managed agentic services", "Commercial", "Ops", None, "Data required", "Data required", "get started", "Medium", "High if fixed", "Rebuild", "Duplicate stub"],
        ["https://www.66degrees.com/agentic-labs", "404", None, "Missing", "Agentic Labs", "Commercial", "Agentic", None, None, None, None, "Missing", "High", "Create", "404 despite sitewide references"],
        ["https://www.66degrees.com/industry", "404", None, "Missing hub", "Industries", "Commercial", "Industry", None, None, None, None, "Missing", "High", "Create", "Hub 404; children exist"],
        ["https://www.66degrees.com/industry/healthcare", "404", None, "Missing", "healthcare AI", "Commercial", "Industry", None, None, None, None, "Missing", "High", "Create", "Referenced industry missing"],
        ["https://www.66degrees.com/industry/financial-services", "Engineering the Future of Trust and Growth", "Engineering the Future of Trust and Growth", "Industry", "financial services AI", "Commercial", "Industry", None, "Data required", "Data required", "Contact", "Deep", "High", "Update", "Remove retail template bleed"],
        ["https://www.66degrees.com/industry/retail-cpg", "Engineering the Future of Retail", "Engineering the Future of Retail", "Industry", "retail AI", "Commercial", "Industry", None, "Data required", "Data required", "Contact", "Deep", "High", "Update", "Tie to Gemini success story"],
        ["https://www.66degrees.com/industry/manufacturing", "The Agentic Path to Predictable Manufacturing", "The Agentic Path to Predictable Manufacturing", "Industry", "manufacturing AI", "Commercial", "Industry", None, "Data required", "Data required", "Contact", "Deep", "Medium", "Update", "Fix retail phrase bleed"],
        ["https://www.66degrees.com/industry/supply-chain-distribution", "Engineering the Resilient, Predictive Supply Chain", "Engineering the Resilient, Predictive Supply Chain", "Industry", "supply chain AI", "Commercial", "Industry", None, "Data required", "Data required", "Contact", "Deep", "Medium", "Update", "Add Paradigm°OS examples"],
        ["https://www.66degrees.com/microstrategy-to-looker", "Modernize for AI (MISWIRED)", "Modernize Your Foundation for AI", "Broken intent", "MicroStrategy to Looker", "Commercial", "Analytics", None, "Data required", "Data required", "Get in touch", "Medium", "High if fixed", "Rebuild", "Slug/intent mismatch"],
        ["https://www.66degrees.com/approach", "The Art of the Possible, The Science of Delivery", "The Art of the Possible, The Science of Delivery", "Methodology", "agentic delivery approach", "Commercial", "Brand", None, "Data required", "Data required", "Get in touch", "Deep", "Medium", "Keep", "Internal link to Paradigm°"],
        ["https://www.66degrees.com/modernize-for-ai", "Modernize Your Foundation for AI", "Modernize Your Foundation for AI", "Journey hub", "modernize for AI", "Commercial", "Modernization", None, "Data required", "Data required", "learn more", "Deep", "High", "Update", "Map child offerings clearly"],
        ["https://www.66degrees.com/build-with-ai", "Build AI Platforms & Applications", "Build AI Platforms & Applications", "Journey hub", "build with AI", "Commercial", "Agentic", None, "Data required", "Data required", "learn more", "Deep", "High", "Update", ""],
        ["https://www.66degrees.com/manage-and-scale-ai", "Sustain Data & AI Performance at Scale", "Sustain Data & AI Performance at Scale", "Journey hub", "AI ops / managed", "Commercial", "Ops", None, "Data required", "Data required", "learn more", "Deep", "High", "Update", "Link to rebuilt managed services page"],
        ["https://www.66degrees.com/google-cloud", "Building the Agentic Enterprise on Google Cloud", "Building the Agentic Enterprise on Google Cloud", "Partner", "Google Cloud partner", "Commercial", "Partner", None, "Data required", "Data required", "Contact", "Medium-deep", "High", "Keep+Update", ""],
        ["https://www.66degrees.com/insights", "Insights", "Insights", "Index", "thought leadership", "Informational", "Content", None, "Data required", "Data required", "read more", "Thin index", "Medium", "Keep", "Reduce award-only mix over time"],
        ["https://www.66degrees.com/success-stories", "Success Stories", "Success Stories", "Index", "case studies", "Commercial", "Proof", None, "Data required", "Data required", "Read more", "Thin index", "Very high", "Expand", "Need Paradigm°-explicit case studies"],
        ["https://www.66degrees.com/resources", "Our Resources", "Our Resources", "Hub", "resources", "Informational", "Content", None, "Data required", "Data required", "explore", "Thin-medium", "Medium", "Keep", ""],
        ["https://www.66degrees.com/paradigm", "404", None, "Missing alt URL", "Paradigm", "Commercial", "Paradigm hub", None, None, None, None, "Missing", "High", "Redirect", "llms.txt lists /paradigm but 404 — redirect to /offerings/paradigm"],
    ]
    add_rows(ws, [
        "URL", "Page title", "H1", "Content type", "Target keyword", "Search intent", "Topic cluster",
        "Est. organic traffic", "Ranking keywords", "Backlinks/RD", "CTA", "Content depth",
        "Conversion relevance", "Recommended action", "Notes"
    ], audit)

    # 8 Keyword Research
    ws = wb.create_sheet("Keyword Research")
    krows = []
    for k in DATA["keywords_retrieved"]:
        krows.append([
            k["keyword"], k.get("us_volume"), k.get("kd"), k.get("cpc") or k.get("paid_difficulty") or "Data required",
            k.get("cpc") or "Data required", k.get("intent"), "Data required", "Data required", "Data required",
            k.get("pillar"), k.get("funnel") or "Consideration", k.get("source"), k.get("period") or k.get("updated"),
            "US", "en", "Retrieved"
        ])
    for kw in DATA["keywords_volume_unavailable_require_ubersuggest"]:
        krows.append([kw, "Data required", "Data required", "Data required", "Data required", "TBD", "Data required", "Data required", "Data required", "TBD", "TBD", "Ubersuggest required", None, "US", "en", "NOT RETRIEVED"])
    add_rows(ws, [
        "Keyword", "Monthly volume", "SEO difficulty", "Paid difficulty", "CPC", "Search intent",
        "Ranking URL", "66degrees position", "Competitor ranking", "Topic cluster / pillar", "Funnel stage",
        "Source", "Date", "Country", "Language", "Status"
    ], krows)

    # 9 Keyword Clusters
    ws = wb.create_sheet("Keyword Clusters")
    clusters = [
        ["Paradigm° / Agentic modernization hub", "/offerings/paradigm", "agentic delivery platform; enterprise AI transformation; modernization gap", "gemini enterprise; agentic workflow; forward deployed engineer", "Avoid separate pages for every synonym — map to hub + supporting"],
        ["Gemini Enterprise Industries", "NEW /offerings/gemini-enterprise-industries (proposed)", "gemini enterprise", "Gemini Enterprise for Industries; Paradigm°OS", "Do not cannibalize paradigm hub"],
        ["AI readiness / Agentic Labs", "NEW assessment + fix /agentic-labs", "ai readiness assessment", "enterprise AI readiness assessment; AI readiness assessment framework", "Blueprint stub URLs must consolidate"],
        ["Data modernization", "/offerings/agentic-data-platform-modernization", "AI-ready data; data migration and modernization services", "BigQuery migration; data governance; data quality", "One commercial hub + playbook supports"],
        ["BigQuery migration playbook", "NEW guide under data cluster", "BigQuery migration", "data migration services; enterprise data migration services", "Link up to data hub"],
        ["Mainframe / Paradigm° Legacy", "/offerings/mainframe-modernization-to-google-cloud", "mainframe modernization", "mainframe migration; AI-assisted code modernization", "Single pillar — don't split COBOL variants"],
        ["Application modernization paths", "NEW supporting decision page", "application modernization services", "legacy application modernization; refactor replatform rewrite", "Link to mainframe + cloud infra"],
        ["Infrastructure / VMware", "NEW — rebuild /offerings/cloud-modernization", "VMware migration; infrastructure modernization", "GKE migration; cloud cost optimization", "Critical CMS fix"],
        ["Analytics / Looker", "/offerings/agentic-analytics-platform-modernization", "Looker migration; analytics modernization", "LookML; MicroStrategy to Looker; Cognos/Power BI to Looker", "Fix /microstrategy-to-looker"],
        ["Governance & ops", "NEW framework + rebuild managed services URL", "AI governance framework; AI observability", "human-in-the-loop AI; AI adoption framework", "Separate from build content"],
        ["Industry FS", "/industry/financial-services", "ai in finance", "mainframe banking; governed agents", ""],
        ["Industry Retail", "/industry/retail-cpg", "ai in retail", "Gemini retail", ""],
        ["Industry Healthcare", "CREATE /industry/healthcare", "ai in healthcare", "healthcare data migration", "404 today"],
        ["Industry Manufacturing", "/industry/manufacturing", "ai in manufacturing", "predictive maintenance", ""],
        ["Industry Supply Chain", "/industry/supply-chain-distribution", "ai in supply chain", "forecasting agents", ""],
    ]
    add_rows(ws, ["Cluster", "Primary URL", "Primary keywords", "Secondary keywords", "Cannibalization notes"], clusters)

    # 10 Content Gap Analysis
    ws = wb.create_sheet("Content Gap Analysis")
    gaps = [
        ["Competitor topics missing", "Looker/BI migration depth, VMware/infra product page, Tokenomics public explainer, original research report, healthcare industry page, Agentic Labs page", "High"],
        ["Ranks but could improve", "Paradigm hub, mainframe, data modernization, ADF — need SEO titles, internal links, proof modules", "High"],
        ["Keywords competitors outrank", "Data required for precise list — Ubersuggest position tracking not connected", "Critical data gap"],
        ["Missing commercial landing pages", "Gemini Enterprise Industries, BigQuery playbook, VMware assessment, managed agentic services (true page), MicroStrategy-to-Looker (true page)", "High"],
        ["Missing industry content", "Healthcare 404; industry hub 404; telecom not evidenced as priority", "High"],
        ["Missing decision-stage resources", "AI readiness scorecard tool, SI comparison framework, governance framework download, BI rationalization checklist", "High"],
        ["Missing proof / case studies", "Paradigm°-explicit before/after case studies across Data/Legacy/OS/Analytics", "Very high"],
        ["CMS / IA defects blocking SEO", "Miswired offerings; Prism naming; robots.txt disallow all non-Googlebot; /paradigm 404", "Critical"],
    ]
    add_rows(ws, ["Gap type", "Detail", "Priority"], gaps)

    # 11 Content Title Scoring
    ws = wb.create_sheet("Content Title Scoring")
    trows = []
    for t in DATA["content_titles"]:
        sc = t["score"]
        # Excel formula cells for transparency on total
        trows.append([
            t["id"], t["proposed_title"], t["pillar"], t["primary_keyword"], t["secondary_keywords"],
            t["search_volume"] if t["search_volume"] is not None else "Data required",
            t["volume_notes"], t["seo_difficulty"], t["search_intent"], t["funnel_stage"],
            t["target_persona"], t["buyer_problem"], t["competitor_coverage"], t["existing_66degrees_page"],
            t["content_gap"], t["unique_angle"], t["format"], t["word_count"], t["cta"],
            t["internal_links"], t["external_backlink_potential"],
            sc["search_demand"], sc["ranking_opportunity"], sc["commercial_intent"],
            sc["paradigm_relevance"], sc["competitive_gap"], sc["backlink_authority_potential"],
            None,  # formula filled below
            sc["tier"], t["priority_reason"],
        ])
    headers = [
        "ID", "Proposed title", "Pillar", "Primary keyword", "Secondary keywords", "Search volume",
        "Volume notes", "SEO difficulty", "Intent", "Funnel", "Persona", "Buyer problem",
        "Competitor coverage", "Existing page", "Content gap", "Unique angle", "Format", "Word count",
        "CTA", "Internal links", "Backlink potential",
        "Demand (20)", "Rank opp (15)", "Commercial (20)", "Product (20)", "Gap (15)", "Backlink (10)",
        "Total score", "Tier", "Prioritization reason"
    ]
    ws.append(headers)
    for i, r in enumerate(trows, start=2):
        ws.append(r)
        # Formula for total
        ws.cell(i, 28, f"=V{i}+W{i}+X{i}+Y{i}+Z{i}+AA{i}")
    style_header(ws, 1, len(headers))
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=len(headers)):
        for cell in row:
            cell.border = THIN
            cell.alignment = WRAP
    ws.conditional_formatting.add(
        f"AB2:AB{ws.max_row}",
        ColorScaleRule(start_type="min", start_color="FEE2E2", mid_type="percentile", mid_value=50, mid_color="FEF3C7", end_type="max", end_color="BBF7D0"),
    )
    autosize(ws)

    # chart of scores
    chart = BarChart()
    chart.type = "bar"
    chart.title = "Title priority scores"
    data_ref = Reference(ws, min_col=28, min_row=1, max_row=min(16, ws.max_row))
    cats = Reference(ws, min_col=2, min_row=2, max_row=min(16, ws.max_row))
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats)
    chart.height = 12
    chart.width = 20
    ws.add_chart(chart, "AD2")

    # 12 Top 10 Content Briefs
    ws = wb.create_sheet("Top 10 Content Briefs")
    top10 = DATA["content_titles"][:10]
    briefs = []
    for t in top10:
        slug = "".join(ch.lower() if ch.isalnum() else "-" for ch in t["primary_keyword"]).strip("-")
        briefs.append([
            t["proposed_title"], t["pillar"], t["primary_keyword"], t["secondary_keywords"],
            t["search_intent"], t["target_persona"],
            f"Objective: rank and convert for {t['primary_keyword']} while differentiating via {t['unique_angle']}",
            t["proposed_title"][:60],
            f"{t['proposed_title'][:155]}",
            f"/{slug}",
            t["proposed_title"],
            "See Word report §16 for full H2/H3 outline",
            t["buyer_problem"],
            t["competitor_coverage"],
            "Customer proof, Google Cloud references, methodology diagrams — no fabricated stats",
            t["unique_angle"],
            "Architecture diagram; comparison table; checklist",
            t["internal_links"],
            t["external_backlink_potential"],
            t["cta"],
            "MQL / assessment request",
            "Organic, LinkedIn, Google Cloud co-marketing, email nurture",
            t["score"]["total"], t["format"], t["word_count"],
        ])
    add_rows(ws, [
        "Suggested title", "Pillar", "Primary keyword", "Secondary keywords", "Intent", "Audience",
        "Objective", "Meta title", "Meta description", "URL slug", "H1", "Outline pointer",
        "Questions / problem", "Competitor pages", "Evidence required", "Original insights",
        "Suggested diagrams/tables", "Internal links", "External opportunities", "CTA",
        "Conversion objective", "Distribution plan", "Priority score", "Format", "Word count"
    ], briefs)

    # 13 Industry Opportunities
    ws = wb.create_sheet("Industry Opportunities")
    inds = [
        ["Retail & CPG", 1, "High — success story + industry page + Gemini launch partner angle", "Personalization, supply chain, store ops", "Gemini Enterprise adoption ROI", "CIO, CX VP, CDAO", "ai in retail (~4,400 EN markets Solorai)", "Onix, Quantiphi, EPAM", "Paradigm°OS + Data", "/industry/retail-cpg refresh", "Retail Agentic Transformation; Gemini for Retail Workflows; Data Foundation for Retail Agents", "Named retailer case with metrics", "See retail outcomes"],
        ["Financial Services", 2, "High — regulated agentic + mainframe adjacency", "Core modernization, fraud/risk agents, compliance", "Governed agents on modernized core", "CIO, CRO, CTO", "ai in finance (~12,100 EN markets)", "Deloitte, Cognizant, Onix", "Paradigm° Legacy + OS + governance", "/industry/financial-services refresh", "FS Agentic Decision Framework; Mainframe Exit for Banking AI; Audit-Ready Agent Ops", "Regulated FS case study", "Request FS assessment"],
        ["Healthcare & Life Sciences", 3, "High demand but page 404 — unblock first", "Interoperability, clinical/ops workflows, compliance", "AI-ready healthcare data", "Healthcare CIO, CDO", "ai in healthcare (~18,100 EN markets) — competitive", "Onix, Rackspace, many", "Paradigm° Data + governance", "CREATE /industry/healthcare", "Healthcare Data Modernization; Agentic Clinical Ops; Compliance-ready AI Foundations", "Biomedical migration proof expansion", "Request healthcare assessment"],
        ["Manufacturing", 4, "Medium — page exists; clean template", "Predictive maintenance, yield, OT/IT data", "AI-ready OT/IT foundation", "COO, CIO", "ai in manufacturing (~2,900)", "Onix, Grid Dynamics", "Paradigm° Data", "/industry/manufacturing refresh", "Predictive Maintenance Agents; Factory Data Modernization; Agentic Quality", "Manufacturing outcome story", "Book manufacturing lab"],
        ["Supply Chain & Distribution", 5, "Medium-high — existing page + stories", "Forecasting, resilience, visibility", "Unified data + planning agents", "CSCO, CIO", "ai in supply chain (~2,900)", "Onix, EPAM", "Paradigm° Data + OS", "/industry/supply-chain-distribution refresh", "Supply Chain Agents; Tier-N Visibility Data; Agentic Forecasting", "Vendor/item GenAI story", "See supply chain use cases"],
        ["Telecom", 6, "Not prioritized — insufficient public product/industry evidence on live site", "N/A until proof", "N/A", "N/A", "Not assessed quantitatively", "Broad SIs", "Unclear", "Do not create yet", "N/A", "Need customer proof first", "N/A"],
    ]
    add_rows(ws, [
        "Industry", "Priority rank", "Evidence summary", "Modernization problems", "High-value use cases",
        "Personas", "Search opportunities", "Competitor activity", "Paradigm° capabilities",
        "Recommended landing page", "Three supporting titles", "Proof requirements", "CTA"
    ], inds)

    # 14 12-Month Content Calendar
    ws = wb.create_sheet("12-Month Content Calendar")
    months = []
    plan_titles = DATA["content_titles"]
    # assign in priority order across months with capacity plan
    capacity = [2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]
    idx = 0
    for m, cap in enumerate(capacity, start=1):
        chunk = plan_titles[idx:idx + cap]
        idx += cap
        for t in chunk:
            months.append([
                f"2027-{m:02d}", t["proposed_title"], t["pillar"], t["primary_keyword"],
                "Create/Refresh", t["format"], t["cta"],
                "Content + SME", "Design for diagrams; legal for claims; Alliances for GCP co-marketing",
                t["proposed_title"][:40] + " draft",
                "Organic sessions; rankings; CTA clicks",
                "Backlink outreach supporting asset", "LinkedIn + partner + email",
                t["score"]["tier"], t["score"]["total"],
            ])
        # recurring activities row
        months.append([
            f"2027-{m:02d}", "CMS defect remediation / refresh batch", "Technical SEO", "n/a",
            "Fix", "IA/CMS", "n/a", "Web + Content", "Dev/Webflow capacity",
            "Fixed URLs list", "Indexed pages; 404 rate", "Directory submissions", "n/a", "P1", 90,
        ])
    add_rows(ws, [
        "Month", "Content / activity", "Pillar", "Keywords", "Action", "Format", "CTA", "Owners",
        "Dependencies", "Deliverables", "KPIs", "Backlink / PR activities", "Distribution", "Tier", "Score"
    ], months)

    # 15 SEO KPI Tracker
    ws = wb.create_sheet("SEO KPI Tracker")
    kpis = [
        ["Organic sessions", "GA4", "Data required", "Baseline after GA4 connect", "Monthly", "SEO lead"],
        ["Non-brand organic sessions", "GA4 + GSC brand filter", "Data required", "TBD", "Monthly", "SEO lead"],
        ["Organic impressions", "GSC", "Data required", "TBD", "Monthly", "SEO lead"],
        ["Organic clicks", "GSC", "Data required", "TBD", "Monthly", "SEO lead"],
        ["CTR", "GSC", "Data required", "TBD", "Monthly", "SEO lead"],
        ["Average position (priority keywords)", "GSC / Ubersuggest", "Data required", "TBD", "Monthly", "SEO lead"],
        ["Indexed pages", "GSC", "HypeStat 285 (proxy only)", "Grow quality index; fix 404s", "Monthly", "SEO lead"],
        ["Keyword coverage (priority set)", "Ubersuggest", "Data required", "TBD", "Monthly", "SEO lead"],
        ["New referring domains", "Ahrefs/Ubersuggest", "Baseline RD 5.3K Ahrefs 2026-12-03", "Set after spam audit", "Monthly", "Digital PR"],
        ["Lost referring domains", "Ahrefs/Ubersuggest", "Data required", "Minimize relevant losses", "Monthly", "Digital PR"],
        ["Relevant editorial links", "Manual + tools", "0 tracked", "Pursue Priority 1 list", "Monthly", "PR"],
        ["Partner links", "Manual", "cloud.google.com present", "+ co-marketing placements", "Quarterly", "Alliances"],
        ["Published assets", "CMS", "0 in plan yet", "Per monthly capacity", "Monthly", "Content"],
        ["Updated assets", "CMS", "Critical fixes pending", "CMS defects first 60 days", "Monthly", "Web"],
        ["Content-assisted conversions", "GA4 + CRM", "Data required", "TBD", "Monthly", "RevOps"],
        ["MQLs from organic/content", "CRM", "Data required", "TBD", "Monthly", "Demand Gen"],
        ["Pipeline influenced", "CRM", "Data required", "TBD", "Quarterly", "RevOps"],
    ]
    add_rows(ws, ["KPI", "System of record", "Current baseline", "12-month target approach", "Cadence", "Owner"], kpis)

    # 16 Data Sources and Methodology
    ws = wb.create_sheet("Data Sources and Methodology")
    methods = [
        ["Ahrefs Website Authority Checker (free)", "DR, backlinks, referring domains, dofollow %", "2026-12-03", "Global domain", "https://ahrefs.com/website-authority-checker/", "Rounded metrics; UR locked; no organic traffic"],
        ["Ahrefs Backlink Checker (free samples)", "Sample referring pages (~20/domain)", "2026-12-03", "Global", "https://ahrefs.com/backlink-checker/", "NOT a full backlink gap crawl"],
        ["HypeStat", "Organic traffic/keywords estimates (often SEMrush-sourced)", "Various; 66degrees ~May 2025", "Global", "hypestat.com/info/{domain}", "Many competitor pages stale/unusable"],
        ["Solorai Enterprise AI Demand 2026", "US/global keyword volumes from Google Ads Keyword Planner", "Published 9 Nov 2026; period Oct 2025–Sep 2026", "US + 26 countries", "solorai.com/insights/research/enterprise-ai-demand-2026/", "Rounded GKP estimates; Google only"],
        ["KWS Trends", "US volume + KD for selected terms", "2026-11-26 to 2026-11-30", "US", "kwstrends.com", "Estimates; limited keyword coverage"],
        ["Live website audit (WebFetch)", "Positioning, IA, content depth, CMS defects", "2026-12-03", "n/a", "66degrees.com", "No traffic metrics from fetch"],
        ["Competitor site audits", "Positioning/content maturity qualitative", "2026-12-03", "n/a", "Competitor URLs", "Qualitative"],
        ["Google Cloud partner pages/awards", "Ecosystem proof & co-marketing targets", "2026-12-03", "n/a", "cloud.google.com", ""],
        ["Ubersuggest", "INTENDED primary SEO suite", "N/A", "US/English project", "Not connected", "User declined cursor-origin auth; tools unavailable"],
        ["Google Search Console / GA4", "Actual search & behavior analytics", "N/A", "US", "Not connected", "Required for operating KPIs"],
    ]
    add_rows(ws, ["Source", "Metrics used", "Date", "Market", "URL / location", "Limitations"], methods)
    ws.append([])
    ws.append(["DEFINITIONS"])
    ws.append(["Backlinks", "Individual links; distinct from referring domains"])
    ws.append(["Referring domains", "Unique linking root domains / Ahrefs 'linking websites'"])
    ws.append(["Domain Rating (DR)", "Ahrefs relative link-authority score 0–100 — NOT Google ranking authority"])
    ws.append(["Estimated organic traffic", "Tool-modeled visits from search — NOT GA4 sessions"])
    ws.append(["Search volume", "Average monthly searches — NOT clicks"])
    ws.append(["Opportunity score (backlinks)", "Topical30 + Audience20 + Editorial20 + Indexability15 + Relationship10 + Placement5"])
    ws.append(["Title score", "Demand20 + RankOpp15 + Commercial20 + Product20 + Gap15 + Backlink10"])

    wb.save(OUT)
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
