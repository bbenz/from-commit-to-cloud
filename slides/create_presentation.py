"""
Build the 'From Commit to Cloud' slide deck (Microsoft Build 2026 — BRK-FC2C).

Dark theme inspired by https://build.microsoft.com.

Usage:
    pip install python-pptx
    python slides/create_presentation.py
Produces:
    slides/build-2026-from-commit-to-cloud.pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ---------- Build 2026 dark palette ----------
BG        = RGBColor(0x0B, 0x10, 0x20)
BG_2      = RGBColor(0x12, 0x1A, 0x33)
PANEL     = RGBColor(0x1A, 0x24, 0x47)
BORDER    = RGBColor(0x2A, 0x3A, 0x6B)
TEXT      = RGBColor(0xE9, 0xEE, 0xFB)
MUTED     = RGBColor(0x8A, 0x97, 0xC4)
ACCENT    = RGBColor(0x6E, 0xA8, 0xFF)  # Build-blue
ACCENT_2  = RGBColor(0xB0, 0x84, 0xFF)  # purple
ACCENT_3  = RGBColor(0x26, 0xE0, 0xC6)  # teal
WARN      = RGBColor(0xFF, 0xB5, 0x47)

FONT_UI   = "Segoe UI"
FONT_MONO = "Cascadia Code"

# ---------- helpers ----------
def bg(slide, color=BG):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color

def rect(slide, l, t, w, h, color, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = color
    if line:
        s.line.color.rgb = line
    else:
        s.line.fill.background()
    return s

def rrect(slide, l, t, w, h, color):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = color
    s.line.color.rgb = BORDER
    return s

def tx(shape, text, size=18, bold=False, color=TEXT, align=PP_ALIGN.LEFT,
       font=FONT_UI, anchor=MSO_ANCHOR.TOP):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.1)
    tf.margin_top = tf.margin_bottom = Inches(0.05)
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    r = p.runs[0]
    r.font.name = font; r.font.size = Pt(size)
    r.font.bold = bold; r.font.color.rgb = color
    return tf

def para(tf, text, size=16, bold=False, color=TEXT, align=PP_ALIGN.LEFT,
         font=FONT_UI, bullet=False, before=Pt(4)):
    p = tf.add_paragraph()
    p.text = (("• " + text) if bullet else text)
    p.alignment = align
    p.space_before = before
    r = p.runs[0]
    r.font.name = font; r.font.size = Pt(size)
    r.font.bold = bold; r.font.color.rgb = color

def textbox(slide, l, t, w, h, text, **kw):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tx(tb, text, **kw)
    return tb

def accent_bar(slide, y=Inches(0.9), w=Inches(0.5)):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), y, w, Inches(0.08))
    s.fill.solid(); s.fill.fore_color.rgb = ACCENT_3; s.line.fill.background()

def header(slide, title, kicker="FROM COMMIT TO CLOUD"):
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12), Inches(0.4))
    tx(tb, kicker, size=12, color=ACCENT, bold=True)
    accent_bar(slide)
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(1.05), Inches(12), Inches(0.7))
    tx(tb, title, size=32, bold=True, color=TEXT)

def footer(slide, n, total):
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.0), Inches(12.1), Inches(0.3))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Microsoft Build 2026 · BRK-FC2C"
    r = p.runs[0]; r.font.name = FONT_UI; r.font.size = Pt(10); r.font.color.rgb = MUTED
    p2 = tf.add_paragraph(); p2.text = f"{n} / {total}"
    p2.alignment = PP_ALIGN.RIGHT
    p2.runs[0].font.name = FONT_UI; p2.runs[0].font.size = Pt(10)
    p2.runs[0].font.color.rgb = MUTED

# ---------- Presentation ----------
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

slides_meta = []  # (title, builder_fn)

# 1. Title slide
def s_title(slide):
    bg(slide, BG)
    # decorative grid
    for i, c in enumerate([ACCENT, ACCENT_2, ACCENT_3]):
        r = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                   Inches(10 - i*1.2), Inches(4.2 + i*0.2),
                                   Inches(2.5), Inches(2.5))
        r.fill.solid(); r.fill.fore_color.rgb = c; r.line.fill.background()
        r.fill.transparency = 0.6
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(0.6), Inches(10), Inches(0.4))
    tx(tb, "MICROSOFT BUILD 2026 · BRK-FC2C", size=12, color=ACCENT, bold=True)
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(11), Inches(2.2))
    tx(tb, "From Commit to Cloud", size=56, bold=True, color=TEXT)
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(2.4), Inches(11), Inches(1.1))
    tx(tb, "Building AI-Accelerated CI/CD Pipelines on Azure", size=28, color=ACCENT_3)
    ascii_art = (
        " ┌─────────────────────────────────────────────────────────────┐\n"
        " │   ░▒▓█  AI-ACCELERATED  CI/CD  ON  AZURE  █▓▒░              │\n"
        " │   GitHub Copilot · Actions · Foundry · AKS · ACA            │\n"
        " └─────────────────────────────────────────────────────────────┘"
    )
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(4.4), Inches(11.5), Inches(1.8))
    tx(tb, ascii_art, size=14, color=MUTED, font=FONT_MONO)
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(6.4), Inches(11), Inches(0.5))
    tx(tb, "Level 300 · 60 minutes · Developers, DevOps, SREs, Eng Leaders",
       size=14, color=MUTED)

slides_meta.append(("Title", s_title))

# 2. Why now
def s_why_now(slide):
    bg(slide)
    header(slide, "Why this matters right now")
    panels = [
        ("Ship faster",   "Lead time is the #1 predictor of engineering success.\nAI is the first thing in a decade that bends that curve."),
        ("Ship safer",    "Every AI suggestion is a supply-chain hop.\nGuardrails are the product."),
        ("Ship sustainably","Toil is the enemy. Agents eat toil for breakfast —\nif you can trust them."),
    ]
    x = Inches(0.6); y = Inches(2.0); w = Inches(4.0); h = Inches(4.5); gap = Inches(0.2)
    accents = [ACCENT, ACCENT_2, ACCENT_3]
    for i, (title, body) in enumerate(panels):
        rrect(slide, x + i*(w+gap), y, w, h, PANEL)
        tb = slide.shapes.add_textbox(x + i*(w+gap) + Inches(0.25), y + Inches(0.3),
                                      w - Inches(0.5), Inches(0.6))
        tx(tb, title, size=22, bold=True, color=accents[i])
        tb = slide.shapes.add_textbox(x + i*(w+gap) + Inches(0.25), y + Inches(1.2),
                                      w - Inches(0.5), h - Inches(1.4))
        tx(tb, body, size=16, color=TEXT)
slides_meta.append(("Why now", s_why_now))

# 3. The pipeline (ASCII architecture)
def s_pipeline(slide):
    bg(slide)
    header(slide, "The pipeline at a glance")
    diagram = (
        "  Developer ──► GitHub ──► Actions runner ──► ACR ──► AKS / ACA\n"
        "      │             │              │              │        │\n"
        "      │ VS Code +   │ Copilot CLI  │ cosign      │ Azure  │\n"
        "      │ Copilot     │ in Actions   │ + SBOM      │ Monitor│\n"
        "      │             │              │             │        │\n"
        "      └──► GitHub Models / Microsoft Foundry ◄────────────┘\n"
        "                (eval gate)      (auto-triage + auto-tune)"
    )
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(2.0), Inches(12), Inches(4))
    tx(tb, diagram, size=18, color=ACCENT_3, font=FONT_MONO)
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(6.2), Inches(12), Inches(0.7))
    tx(tb, "One image. Two runtimes. Same guardrails.", size=18, color=MUTED)
slides_meta.append(("Pipeline", s_pipeline))

# 4. Meet the demo app
def s_demo_app(slide):
    bg(slide)
    header(slide, "Meet the Agent Asset Manager")
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(1.9), Inches(12), Inches(0.7))
    tx(tb, "An asset-management system… for agents.", size=20, color=ACCENT_2, bold=True)
    bullets = [
        "Curated instructions, prompts, skills, hooks, workflows, plugins",
        "Model endpoints: GitHub Models · build.nvidia.com · Ollama · Foundry",
        "Java 25 · Spring Boot 3.5 · PostgreSQL 16 · Docker Compose",
        "Ships itself the way it ships the agents it generates",
    ]
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(2.7), Inches(12), Inches(3.2))
    tx(tb, "Highlights", size=18, bold=True, color=ACCENT)
    tf = tb.text_frame
    for b in bullets:
        para(tf, b, size=18, color=TEXT, bullet=True)
    # sample SQL box
    rrect(slide, Inches(0.6), Inches(5.5), Inches(12.1), Inches(1.4), PANEL)
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(5.6), Inches(11.8), Inches(1.3))
    tx(tb,
       "  asset_type ∈ { instruction | prompt | skill | hook | workflow | plugin }\n"
       "  50 curated rows seeded at `docker compose up` time — 10 · 10 · 10 · 8 · 7 · 5",
       size=15, color=ACCENT_3, font=FONT_MONO)
slides_meta.append(("Demo app", s_demo_app))

# 5. Demo 1 callout
def s_demo1(slide):
    bg(slide)
    header(slide, "DEMO 1 · AI-assisted pull request", kicker="LIVE DEMO")
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(1.9), Inches(12), Inches(0.6))
    tx(tb, "Copilot in agent mode → feature → PR → AI threat review", size=18, color=ACCENT_3)
    steps = [
        "Agent mode reads `.github/copilot-instructions.md`",
        "Emits endpoint + JUnit test that match repo style",
        "PR opens; `ai-review.yml` runs `gh copilot suggest`",
        "STRIDE review lands as sticky PR comment",
    ]
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(2.8), Inches(12), Inches(3))
    tx(tb, "What you'll see", size=18, bold=True, color=ACCENT)
    tf = tb.text_frame
    for s in steps:
        para(tf, s, size=18, color=TEXT, bullet=True)
    # link chip
    rrect(slide, Inches(0.6), Inches(6.2), Inches(12.1), Inches(0.6), BG_2)
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(6.23), Inches(12), Inches(0.5))
    tx(tb, "docs.github.com › copilot › automate-copilot-cli › automate-with-actions",
       size=14, color=ACCENT_3, font=FONT_MONO)
slides_meta.append(("Demo 1", s_demo1))

# 6. Guardrails overview
def s_guardrails(slide):
    bg(slide)
    header(slide, "Guardrails — the product, not the paperwork")
    cols = [
        ("Supply chain",    ["Signed images (cosign)", "CycloneDX SBOM attestation", "Pinned actions + base images"]),
        ("Identity",        ["Workload Identity", "Key Vault CSI / refs", "No long-lived secrets"]),
        ("Policy",          ["OPA/Conftest on PRs", "Azure Policy at runtime", "Env approvals for prod"]),
        ("Model safety",    ["Foundry eval gate ≥ 0.9", "Red-team nightly replay", "Human-in-the-loop for actions"]),
    ]
    x = Inches(0.6); y = Inches(1.9); w = Inches(3.0); h = Inches(4.8); gap = Inches(0.1)
    for i, (t, items) in enumerate(cols):
        rrect(slide, x + i*(w+gap), y, w, h, PANEL)
        tb = slide.shapes.add_textbox(x + i*(w+gap) + Inches(0.2), y + Inches(0.25),
                                      w - Inches(0.4), Inches(0.5))
        tx(tb, t, size=18, bold=True, color=[ACCENT, ACCENT_2, ACCENT_3, WARN][i])
        tb = slide.shapes.add_textbox(x + i*(w+gap) + Inches(0.2), y + Inches(1.0),
                                      w - Inches(0.4), h - Inches(1.1))
        tf = tb.text_frame; tf.word_wrap = True
        first = True
        for it in items:
            if first:
                tx(tb, "• " + it, size=15, color=TEXT); first = False
            else:
                para(tf, it, size=15, color=TEXT, bullet=True, before=Pt(6))
slides_meta.append(("Guardrails", s_guardrails))

# 7. Demo 2
def s_demo2(slide):
    bg(slide)
    header(slide, "DEMO 2 · AI review blocks a bad change", kicker="LIVE DEMO")
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(1.9), Inches(12), Inches(0.6))
    tx(tb, "A sneaky `th:utext` on user input → CWE-79 → merge blocked",
       size=18, color=ACCENT_3)
    code = (
        "<!-- planted change -->\n"
        "<div th:utext=\"${userPrompt}\"></div>\n\n"
        "# ai-review.yml\n"
        "if grep -q \"🛑 block\" review.md; then exit 1; fi"
    )
    rrect(slide, Inches(0.6), Inches(2.8), Inches(12.1), Inches(2.7), BG_2)
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(2.95), Inches(11.8), Inches(2.5))
    tx(tb, code, size=16, color=ACCENT_3, font=FONT_MONO)
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(5.7), Inches(12), Inches(1.3))
    tx(tb, "The AI doesn't replace the reviewer. It makes sure the reviewer\n"
           "never wastes time on an obvious mistake.", size=18, color=MUTED)
slides_meta.append(("Demo 2", s_demo2))

# 8. Demo 3 self-healing K8s
def s_demo3(slide):
    bg(slide)
    header(slide, "DEMO 3 · Self-healing Kubernetes", kicker="LIVE DEMO")
    bullets = [
        "Copilot generates hardened manifests from `k8s.instructions.md`",
        "Azure Monitor sees p95 breach → auto-tune prompt runs",
        "Output: unified diff to `values.yaml` with per-field rationale",
        "One-line rollback shipped alongside the change",
    ]
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(2.0), Inches(12), Inches(4))
    tx(tb, "The loop", size=20, bold=True, color=ACCENT)
    tf = tb.text_frame
    for b in bullets:
        para(tf, b, size=18, color=TEXT, bullet=True)
    rrect(slide, Inches(0.6), Inches(5.5), Inches(12.1), Inches(1.4), PANEL)
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(5.65), Inches(11.8), Inches(1.3))
    tx(tb,
       "requests.cpu:  250m → 400m   (CPU held at 92% during peak)\n"
       "maxReplicas:    10 → 20      (HPA saturated on current limit)\n"
       "Rollback:       helm rollback aam <prev-revision>",
       size=16, color=ACCENT_3, font=FONT_MONO)
slides_meta.append(("Demo 3", s_demo3))

# 9. Demo 4 incident
def s_demo4(slide):
    bg(slide)
    header(slide, "DEMO 4 · Incident auto-triage", kicker="LIVE DEMO")
    diagram = (
        "  Azure Monitor alert ──► repository_dispatch ──► GH Actions\n"
        "                                                     │\n"
        "                                                     ▼\n"
        "                                         incident-triage agent\n"
        "                                                     │\n"
        "                                                     ▼\n"
        "                                         GitHub Issue + Slack card\n"
        "                                         (with rollback suggestion,\n"
        "                                         NOT auto-executed)"
    )
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(2.0), Inches(12), Inches(4))
    tx(tb, diagram, size=18, color=ACCENT_3, font=FONT_MONO)
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(6.2), Inches(12), Inches(0.8))
    tx(tb, "Reversible actions: agent can do them. Irreversible: humans approve.",
       size=18, color=MUTED)
slides_meta.append(("Demo 4", s_demo4))

# 10. Demo 5 progressive rollout
def s_demo5(slide):
    bg(slide)
    header(slide, "DEMO 5 · Progressive rollout to AKS + ACA", kicker="LIVE DEMO")
    bullets = [
        "AKS: Argo Rollouts canary 10%→30%→60%→100%",
        "Prometheus fast-burn AnalysisTemplate at the 30% pause",
        "ACA: azd → revision traffic split 50/50 then promote",
        "`if: failure()` → `kubectl argo rollouts abort`",
    ]
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(2.0), Inches(12), Inches(4))
    tx(tb, "Same image, two runtimes", size=20, bold=True, color=ACCENT_2)
    tf = tb.text_frame
    for b in bullets:
        para(tf, b, size=18, color=TEXT, bullet=True)
    rrect(slide, Inches(0.6), Inches(5.7), Inches(12.1), Inches(1.2), PANEL)
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(5.85), Inches(11.8), Inches(1.0))
    tx(tb, "cosign sign … · cosign attest --type cyclonedx … · WIF (no secret)",
       size=15, color=ACCENT_3, font=FONT_MONO)
slides_meta.append(("Demo 5", s_demo5))

# 11. Maturity model
def s_maturity(slide):
    bg(slide)
    header(slide, "A maturity model you can bring back Monday")
    levels = [
        ("L1 Assisted author",   "Copilot in the IDE",                           ACCENT),
        ("L2 Assisted review",   "Copilot CLI PR reviews",                       ACCENT_2),
        ("L3 Assisted delivery", "AI writes CI/Docker/K8s — humans review",      ACCENT_3),
        ("L4 Self-healing ops",  "Auto-triage · auto-tune · eval gate",          WARN),
        ("L5 Governed autonomy", "Agents do reversible actions under policy",    RGBColor(0xFF,0x6F,0x9F)),
    ]
    y = Inches(2.0); h = Inches(0.85); gap = Inches(0.1)
    for i, (t, d, c) in enumerate(levels):
        yy = y + i*(h+gap)
        rrect(slide, Inches(0.6), yy, Inches(12.1), h, PANEL)
        tb = slide.shapes.add_textbox(Inches(0.9), yy + Inches(0.1),
                                      Inches(4), h - Inches(0.2))
        tx(tb, t, size=18, bold=True, color=c)
        tb = slide.shapes.add_textbox(Inches(5.2), yy + Inches(0.15),
                                      Inches(7.3), h - Inches(0.3))
        tx(tb, d, size=16, color=TEXT)
slides_meta.append(("Maturity", s_maturity))

# 12. Adoption playbook
def s_adoption(slide):
    bg(slide)
    header(slide, "Adoption playbook")
    steps = [
        ("This week",   "Add copilot-instructions.md + one .instructions.md per risky area."),
        ("This month",  "Land ai-review.yml. Mandate signed images + SBOM."),
        ("This quarter","Ship L3: AI-authored CI / Docker / K8s through PRs."),
        ("Next quarter","Enable L4: auto-triage + auto-tune on one service."),
    ]
    y = Inches(2.0); h = Inches(1.0)
    for i, (when, what) in enumerate(steps):
        yy = y + i*(h+Inches(0.1))
        rrect(slide, Inches(0.6), yy, Inches(3.5), h, BG_2)
        tb = slide.shapes.add_textbox(Inches(0.8), yy + Inches(0.25),
                                      Inches(3.3), Inches(0.6))
        tx(tb, when, size=20, bold=True, color=ACCENT)
        rrect(slide, Inches(4.3), yy, Inches(8.4), h, PANEL)
        tb = slide.shapes.add_textbox(Inches(4.5), yy + Inches(0.25),
                                      Inches(8.1), Inches(0.6))
        tx(tb, what, size=17, color=TEXT)
slides_meta.append(("Adoption", s_adoption))

# 13. Resources
def s_resources(slide):
    bg(slide)
    header(slide, "Resources & links")
    rows = [
        ("Repo",           "github.com/your-org/from-commit-to-cloud"),
        ("Copilot CLI in Actions", "docs.github.com › copilot › automate-with-actions"),
        ("GitHub Models",  "github.com/marketplace/models"),
        ("Microsoft Foundry", "learn.microsoft.com › azure › ai-studio"),
        ("AKS Workload Identity", "learn.microsoft.com › aks › workload-identity"),
        ("Azure Container Apps", "learn.microsoft.com › azure › container-apps"),
        ("Argo Rollouts",  "argoproj.github.io/argo-rollouts"),
        ("cosign / Sigstore", "docs.sigstore.dev › cosign"),
    ]
    y = Inches(2.0); h = Inches(0.5); gap = Inches(0.06)
    for i, (k, v) in enumerate(rows):
        yy = y + i*(h+gap)
        rrect(slide, Inches(0.6), yy, Inches(12.1), h, PANEL)
        tb = slide.shapes.add_textbox(Inches(0.9), yy, Inches(4), h)
        tx(tb, k, size=16, bold=True, color=ACCENT_2, anchor=MSO_ANCHOR.MIDDLE)
        tb = slide.shapes.add_textbox(Inches(4.9), yy, Inches(7.7), h)
        tx(tb, v, size=15, color=ACCENT_3, font=FONT_MONO, anchor=MSO_ANCHOR.MIDDLE)
slides_meta.append(("Resources", s_resources))

# 14. Q&A / thanks
def s_thanks(slide):
    bg(slide)
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(1.2), Inches(11), Inches(2))
    tx(tb, "Thanks.", size=80, bold=True, color=TEXT)
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(3.0), Inches(11), Inches(1))
    tx(tb, "Questions?", size=40, color=ACCENT_2)
    ascii_duke = (
        "           ▄▄\n"
        "         ▄█▓▓█▄        Duke says:\n"
        "        ██▓▓▓▓██       Ship faster. Ship safer.\n"
        "        ██▓▓▓▓██       Let the agents do the toil —\n"
        "         █▓▓▓▓█        keep the judgment for humans.\n"
        "          ▀██▀\n"
        "           ██"
    )
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(4.3), Inches(11), Inches(2.5))
    tx(tb, ascii_duke, size=14, color=ACCENT_3, font=FONT_MONO)
    tb = slide.shapes.add_textbox(Inches(0.7), Inches(6.9), Inches(11), Inches(0.4))
    tx(tb, "build.microsoft.com  ·  #MSBuild  ·  BRK-FC2C",
       size=14, color=MUTED)
slides_meta.append(("Thanks", s_thanks))

# ---- build ----
total = len(slides_meta)
for i, (name, fn) in enumerate(slides_meta, start=1):
    slide = prs.slides.add_slide(blank)
    fn(slide)
    if i > 1:
        footer(slide, i, total)

out_dir = os.path.dirname(os.path.abspath(__file__))
out_path = os.path.join(out_dir, "build-2026-from-commit-to-cloud.pptx")
prs.save(out_path)
print(f"Wrote {out_path}  ({total} slides)")
