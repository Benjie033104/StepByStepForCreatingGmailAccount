"""Generate 16 beginner-first, step-by-step SVG diagrams for Google Docs, Sheets, Slides, Share/PDF, and Calendar/Meet (2026 UI)."""
import html
from pathlib import Path

OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_workspace")


def wrap_svg(step_num: int, badge_text: str, url_text: str, body: str) -> str:
    badge_w = max(236, len(f"Step {step_num}: {badge_text}") * 8.6 + 40)
    escaped_badge = html.escape(badge_text)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 460" width="800" height="460" font-family="Segoe UI, system-ui, Arial, sans-serif">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef2323"/>
    </marker>
    <filter id="shadow" x="-10%" y="-10%" width="125%" height="125%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.16"/>
    </filter>
  </defs>
  <!-- Browser Window -->
  <rect x="0" y="0" width="800" height="460" rx="12" fill="#f8fafd" stroke="#cbd5e1" stroke-width="2"/>
  <rect x="0" y="0" width="800" height="38" rx="12" fill="#e9eef6"/>
  <rect x="0" y="22" width="800" height="16" fill="#e9eef6"/>
  <circle cx="20" cy="19" r="5.5" fill="#ef4444"/>
  <circle cx="38" cy="19" r="5.5" fill="#f59e0b"/>
  <circle cx="56" cy="19" r="5.5" fill="#22c55e"/>
  <rect x="82" y="7" width="560" height="24" rx="12" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="100" y="23" font-size="11.5" fill="#334155">{html.escape(url_text)}</text>
  {body}
  <!-- Step Badge -->
  <rect x="16" y="414" width="{badge_w:.0f}" height="32" rx="16" fill="#ef2323" stroke="#ffffff" stroke-width="2.5"/>
  <text x="{16 + badge_w / 2:.1f}" y="435" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Step {step_num}: {escaped_badge}</text>
</svg>
'''


def drive_new_menu(highlight_app: str, app_y: int, explain_title: str, explain_line1: str, explain_line2: str) -> str:
    return f'''
  <rect x="0" y="38" width="800" height="422" fill="#f8fafd"/>
  <!-- Sidebar -->
  <rect x="12" y="142" width="154" height="24" rx="12" fill="transparent"/>
  <text x="28" y="158" font-size="12" font-weight="500" fill="#334155">Home</text>
  <rect x="12" y="170" width="154" height="24" rx="12" fill="#c2e7ff"/>
  <text x="28" y="186" font-size="12" font-weight="700" fill="#001d35">My Drive</text>
  <rect x="9" y="168" width="160" height="28" rx="12" fill="none" stroke="#ef2323" stroke-width="2.8"/>
  <!-- Main White Card -->
  <rect x="180" y="88" width="606" height="356" rx="16" fill="#ffffff" stroke="#e2e8f0"/>
  <rect x="14" y="92" width="92" height="38" rx="12" fill="#ffffff" stroke="#e2e8f0" filter="url(#shadow)"/>
  <text x="60" y="116" font-size="13.5" font-weight="700" fill="#1e293b" text-anchor="middle">+ New</text>
  <!-- + New Dropdown -->
  <rect x="16" y="136" width="206" height="206" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="42" y="164" font-size="12.5" fill="#334155">New folder</text>
  <line x1="22" y1="176" x2="216" y2="176" stroke="#e2e8f0"/>
  <text x="42" y="200" font-size="12.5" fill="#334155">File upload / Folder upload</text>
  <line x1="22" y1="212" x2="216" y2="212" stroke="#e2e8f0"/>
  <rect x="22" y="220" width="194" height="32" rx="8" fill="#{"d3e3fd" if highlight_app == "Google Docs" else "f8fafc"}"/>
  <rect x="30" y="227" width="14" height="18" rx="2" fill="#4285f4"/>
  <text x="54" y="241" font-size="13" font-weight="700" fill="#0f172a">Google Docs</text>
  <rect x="22" y="256" width="194" height="32" rx="8" fill="#{"d3e3fd" if highlight_app == "Google Sheets" else "f8fafc"}"/>
  <rect x="30" y="263" width="14" height="18" rx="2" fill="#0f9d58"/>
  <text x="54" y="277" font-size="13" font-weight="700" fill="#0f172a">Google Sheets</text>
  <rect x="22" y="292" width="194" height="32" rx="8" fill="#{"d3e3fd" if highlight_app == "Google Slides" else "f8fafc"}"/>
  <rect x="30" y="299" width="14" height="18" rx="2" fill="#f4b400"/>
  <text x="54" y="313" font-size="13" font-weight="700" fill="#0f172a">Google Slides</text>
  <!-- Beginner Purpose Box -->
  <rect x="276" y="168" width="470" height="136" rx="14" fill="#f0f4f9" stroke="#cbd5e1"/>
  <text x="300" y="204" font-size="15.5" font-weight="700" fill="#0f172a">{html.escape(explain_title)}</text>
  <text x="300" y="234" font-size="13" fill="#334155">{html.escape(explain_line1)}</text>
  <text x="300" y="258" font-size="13" fill="#334155">{html.escape(explain_line2)}</text>
  <text x="300" y="284" font-size="12" font-weight="600" fill="#0b57d0">Tip: Starts as a blank file inside My Drive and auto-saves!</text>
  <!-- Red Highlights -->
  <rect x="10" y="88" width="100" height="44" rx="12" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="18" y="{app_y}" width="202" height="36" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="270" y1="{app_y + 18}" x2="226" y2="{app_y + 18}" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
'''


def workspace_topbar(app_color: str, doc_title: str, saved_text: str = "✓ Saved to Drive", extra_btn: str = "") -> str:
    return f'''
  <!-- 2026 Workspace Header -->
  <rect x="0" y="38" width="800" height="58" fill="#f8fafd"/>
  <rect x="18" y="48" width="26" height="32" rx="5" fill="{app_color}"/>
  <rect x="14" y="44" width="34" height="40" rx="7" fill="none" stroke="#ef2323" stroke-width="2.8"/>
  <line x1="24" y1="59" x2="38" y2="59" stroke="#ffffff" stroke-width="2"/>
  <line x1="24" y1="65" x2="38" y2="65" stroke="#ffffff" stroke-width="2"/>
  <line x1="24" y1="71" x2="34" y2="71" stroke="#ffffff" stroke-width="2"/>
  <rect x="54" y="45" width="218" height="24" rx="5" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="62" y="61" font-size="13" font-weight="600" fill="#1e293b">{html.escape(doc_title)}</text>
  <text x="282" y="61" font-size="11" fill="#16a34a" font-weight="600">{html.escape(saved_text)}</text>
  <text x="54" y="84" font-size="11.5" fill="#475569">File   Edit   View   Insert   Format   Tools   Extensions</text>
  <circle cx="542" cy="64" r="10" fill="none" stroke="#475569" stroke-width="1.6"/>
  <polyline points="542,58 542,64 546,66" fill="none" stroke="#475569" stroke-width="1.6"/>
  <rect x="564" y="54" width="24" height="18" rx="4" fill="none" stroke="#475569" stroke-width="1.6"/>
  <path d="M 606 54 L 609 61 L 616 64 L 609 67 L 606 74 L 603 67 L 596 64 L 603 61 Z" fill="#1a73e8"/>
  {extra_btn}
  <rect x="694" y="49" width="84" height="30" rx="15" fill="#c2e7ff"/>
  <text x="736" y="69" font-size="12.5" font-weight="700" fill="#001d35" text-anchor="middle">Share</text>
  <rect x="16" y="98" width="768" height="34" rx="17" fill="#edf2fa"/>
'''


DIAGRAMS = [
    # --- PART 1: GOOGLE DOCS (Steps 1-5) ---
    (
        "01_docs_open_new.svg",
        "Open a Blank Google Doc",
        "drive.google.com/drive/my-drive",
        drive_new_menu(
            "Google Docs",
            218,
            "What is Google Docs?",
            "An online word processor (like Microsoft Word).",
            "Use it for letters, resumes, essays, and weekly reports.",
        ),
    ),
    (
        "02_docs_rename_blank.svg",
        "Docs: Name Your Blank File",
        "docs.google.com/document/d/...",
        workspace_topbar("#4285f4", "Untitled document  ->  Weekly Report") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  100% &#9662;  |  Normal text &#9662;  |  Arial &#9662;  |  11  |  B  I  U  A</text>
  <!-- Empty Blank White Page -->
  <rect x="140" y="144" width="520" height="290" rx="8" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <line x1="184" y1="182" x2="184" y2="206" stroke="#1a73e8" stroke-width="2.5"/>
  <text x="194" y="199" font-size="13.5" fill="#94a3b8">(Blank page—first click the title above to name your document!)</text>
  <rect x="184" y="236" width="432" height="44" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
  <text x="200" y="263" font-size="12.5" font-weight="700" fill="#92400e">No Save button needed—Saved to Drive updates automatically!</text>
  <!-- Red Highlights -->
  <rect x="50" y="42" width="226" height="30" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="340" y1="57" x2="282" y2="57" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "03_docs_type_content.svg",
        "Docs: Type Your First Text",
        "docs.google.com/document/d/...",
        workspace_topbar("#4285f4", "2026-Weekly-Report") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  100% &#9662;  |  Normal text &#9662;  |  Arial &#9662;  |  11  |  B  I  U  A</text>
  <rect x="140" y="144" width="520" height="290" rx="8" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="184" y="192" font-size="19" font-weight="700" fill="#0f172a">Weekly Activity Report</text>
  <text x="184" y="222" font-size="13" fill="#334155">Hello! This week I learned how to create a Gmail account</text>
  <text x="184" y="244" font-size="13" fill="#334155">and organize folders inside Google Drive.|</text>
  <!-- Red Highlights -->
  <rect x="174" y="166" width="410" height="90" rx="8" fill="#ef2323" fill-opacity="0.10" stroke="#ef2323" stroke-width="3"/>
  <line x1="636" y1="212" x2="590" y2="212" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "04_docs_format_lists.svg",
        "Docs: Format Headings & Bullets",
        "docs.google.com/document/d/...",
        workspace_topbar("#4285f4", "2026-Weekly-Report") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  100% &#9662;  |</text>
  <text x="206" y="120" font-size="12" font-weight="700" fill="#0b57d0">Heading 1 &#9662;</text>
  <text x="292" y="120" font-size="12" fill="#334155">|  Arial &#9662;  |  11  |</text>
  <text x="412" y="120" font-size="13" font-weight="700" fill="#0f172a">B   I   U   A</text>
  <text x="518" y="120" font-size="12" font-weight="700" fill="#0b57d0">|  Link  Image  |  Align  |  &#8226; List</text>
  <rect x="140" y="144" width="520" height="290" rx="8" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="184" y="192" font-size="20" font-weight="700" fill="#0f172a">Weekly Activity Report</text>
  <text x="184" y="220" font-size="12.5" fill="#475569">Prepared by: Juan Dela Cruz &#8226; March 2026</text>
  <line x1="184" y1="234" x2="616" y2="234" stroke="#e2e8f0"/>
  <text x="184" y="264" font-size="13" font-weight="700" fill="#1e293b">Tasks Completed:</text>
  <text x="196" y="290" font-size="12.5" fill="#334155">&#8226; Created a clean Gmail account with 2-Step Verification</text>
  <text x="196" y="314" font-size="12.5" fill="#334155">&#8226; Organized folders inside Google Drive</text>
  <!-- Red Highlights -->
  <rect x="198" y="100" width="90" height="30" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="404" y="100" width="320" height="30" rx="10" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="564" y1="158" x2="564" y2="134" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "05_docs_comments_history.svg",
        "Docs: Comments & Version History",
        "docs.google.com/document/d/...",
        workspace_topbar("#4285f4", "2026-Weekly-Report") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  Normal text &#9662;  |  Arial &#9662;  |  B  I  U  |  Add comment</text>
  <rect x="80" y="146" width="440" height="284" rx="8" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="114" y="190" font-size="18" font-weight="700" fill="#0f172a">Weekly Activity Report</text>
  <rect x="112" y="212" width="320" height="26" rx="4" fill="#fef08a"/>
  <text x="118" y="230" font-size="12.5" fill="#0f172a">Target submission: Friday, 5:00 PM</text>
  <text x="118" y="268" font-size="12.5" fill="#475569">Comments let reviewers leave notes without changing your text.</text>
  <text x="118" y="294" font-size="12.5" fill="#475569">Click the Clock icon above to restore any earlier version!</text>
  <rect x="536" y="194" width="236" height="108" rx="12" fill="#ffffff" stroke="#1a73e8" stroke-width="1.8" filter="url(#shadow)"/>
  <text x="554" y="220" font-size="12.5" font-weight="700" fill="#0f172a">Maria Santos</text>
  <text x="554" y="244" font-size="12" fill="#334155">Looks great! Please export as</text>
  <text x="554" y="262" font-size="12" fill="#334155">PDF before sending.</text>
  <rect x="694" y="272" width="62" height="22" rx="11" fill="#1a73e8"/>
  <text x="725" y="287" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">Reply</text>
  <rect x="528" y="48" width="28" height="30" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="532" y="190" width="244" height="116" rx="12" fill="#ef2323" fill-opacity="0.10" stroke="#ef2323" stroke-width="3"/>
  <line x1="482" y1="63" x2="522" y2="63" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="454" y1="225" x2="526" y2="225" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    # --- PART 2: GOOGLE SHEETS (Steps 6-10) ---
    (
        "06_sheets_open_new.svg",
        "Open a Blank Google Sheet",
        "drive.google.com/drive/my-drive",
        drive_new_menu(
            "Google Sheets",
            254,
            "What is Google Sheets?",
            "An online spreadsheet grid (like Microsoft Excel).",
            "Use it for budgets, expense lists, grades, and attendance.",
        ),
    ),
    (
        "07_sheets_rename_blank.svg",
        "Sheets: Name Your Blank Grid",
        "docs.google.com/spreadsheets/d/...",
        workspace_topbar("#0f9d58", "Untitled spreadsheet -> Monthly Budget") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  &#8369;  %  .00  |  B  I  |  Fill color  Borders  |  &#931; Functions</text>
  <rect x="16" y="138" width="768" height="28" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="30" y="156" font-size="12" font-weight="700" fill="#0f172a">A1</text>
  <line x1="68" y1="142" x2="68" y2="162" stroke="#cbd5e1"/>
  <text x="82" y="156" font-size="12" font-style="italic" font-weight="700" fill="#475569">fx</text>
  <!-- Empty Spreadsheet Grid -->
  <rect x="16" y="172" width="768" height="218" fill="#ffffff" stroke="#cbd5e1"/>
  <rect x="16" y="172" width="768" height="28" fill="#f0f4f9"/>
  <text x="130" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">A (Column)</text>
  <text x="320" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">B (Column)</text>
  <text x="520" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">C (Column)</text>
  <line x1="48" y1="200" x2="784" y2="200" stroke="#e2e8f0"/><line x1="48" y1="232" x2="784" y2="232" stroke="#e2e8f0"/><line x1="48" y1="264" x2="784" y2="264" stroke="#e2e8f0"/>
  <line x1="220" y1="172" x2="220" y2="390" stroke="#e2e8f0"/><line x1="416" y1="172" x2="416" y2="390" stroke="#e2e8f0"/>
  <text x="28" y="221" font-size="12" fill="#64748b">1</text><text x="28" y="253" font-size="12" fill="#64748b">2</text><text x="28" y="285" font-size="12" fill="#64748b">3</text>
  <!-- Active Empty Cell A1 -->
  <rect x="48" y="200" width="172" height="32" fill="#e8f0fe" stroke="#1a73e8" stroke-width="2"/>
  <text x="134" y="221" font-size="11.5" fill="#1e3a8a" text-anchor="middle">Empty Cell A1</text>
  <rect x="260" y="264" width="440" height="44" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
  <text x="276" y="291" font-size="12.5" font-weight="700" fill="#92400e">Columns are letters (A, B, C) &#8226; Rows are numbers (1, 2, 3)</text>
  <!-- Red Highlights -->
  <rect x="50" y="42" width="226" height="30" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="340" y1="57" x2="282" y2="57" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "08_sheets_headers.svg",
        "Sheets: Type Headers in Row 1",
        "docs.google.com/spreadsheets/d/...",
        workspace_topbar("#0f9d58", "2026-Monthly-Budget") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  &#8369;  %  .00  |</text>
  <text x="252" y="120" font-size="12.5" font-weight="700" fill="#0b57d0">B  I  |  Fill color</text>
  <text x="380" y="120" font-size="12" fill="#334155">|  Borders  |  &#931; Functions</text>
  <rect x="16" y="138" width="768" height="28" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="30" y="156" font-size="12" font-weight="700" fill="#0f172a">A1:C1</text>
  <line x1="68" y1="142" x2="68" y2="162" stroke="#cbd5e1"/>
  <text x="82" y="156" font-size="12" font-style="italic" font-weight="700" fill="#475569">fx</text>
  <text x="114" y="156" font-size="12" fill="#334155">Type column titles first, then press Tab between boxes</text>
  <rect x="16" y="172" width="768" height="218" fill="#ffffff" stroke="#cbd5e1"/>
  <rect x="16" y="172" width="768" height="28" fill="#f0f4f9"/>
  <text x="130" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">A</text>
  <text x="320" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">B</text>
  <text x="520" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">C</text>
  <!-- Header Row 1 Filled -->
  <rect x="48" y="200" width="736" height="32" fill="#dcfce7"/>
  <text x="64" y="221" font-size="12.5" font-weight="700" fill="#0f172a">Item</text>
  <text x="240" y="221" font-size="12.5" font-weight="700" fill="#0f172a">Cost</text>
  <text x="430" y="221" font-size="12.5" font-weight="700" fill="#0f172a">Notes</text>
  <text x="28" y="221" font-size="12" font-weight="700" fill="#0f172a">1</text>
  <text x="28" y="253" font-size="12" fill="#64748b">2</text><text x="28" y="285" font-size="12" fill="#64748b">3</text>
  <!-- Red Highlights -->
  <rect x="46" y="198" width="560" height="36" rx="6" fill="#ef2323" fill-opacity="0.12" stroke="#ef2323" stroke-width="3"/>
  <rect x="246" y="100" width="128" height="30" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="2.5"/>
  <line x1="310" y1="286" x2="310" y2="240" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "09_sheets_enter_numbers.svg",
        "Sheets: Enter Items & Plain Numbers",
        "docs.google.com/spreadsheets/d/...",
        workspace_topbar("#0f9d58", "2026-Monthly-Budget") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Undo  Redo  |  &#8369;  %  .00  |  B  I  |  Fill color  Borders  |  &#931; Functions</text>
  <rect x="16" y="138" width="768" height="28" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="30" y="156" font-size="12" font-weight="700" fill="#0f172a">B2:B4</text>
  <line x1="68" y1="142" x2="68" y2="162" stroke="#cbd5e1"/>
  <text x="82" y="156" font-size="12" font-style="italic" font-weight="700" fill="#475569">fx</text>
  <text x="114" y="156" font-size="12" fill="#334155">Type plain numbers only (500, not &#8220;500 pesos&#8221;) so formulas can add them!</text>
  <rect x="16" y="172" width="768" height="218" fill="#ffffff" stroke="#cbd5e1"/>
  <rect x="16" y="172" width="768" height="28" fill="#f0f4f9"/>
  <text x="130" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">A</text>
  <text x="320" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">B</text>
  <text x="520" y="191" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">C</text>
  <rect x="48" y="200" width="736" height="32" fill="#dcfce7"/>
  <text x="64" y="221" font-size="12.5" font-weight="700" fill="#0f172a">Item</text><text x="240" y="221" font-size="12.5" font-weight="700" fill="#0f172a">Cost</text><text x="430" y="221" font-size="12.5" font-weight="700" fill="#0f172a">Notes</text>
  <text x="64" y="253" font-size="12.5" fill="#334155">Internet Load</text><text x="240" y="253" font-size="12.5" font-weight="700" fill="#0b57d0">500</text><text x="430" y="253" font-size="12" fill="#64748b">Monthly plan</text>
  <text x="64" y="285" font-size="12.5" fill="#334155">Printing</text><text x="240" y="285" font-size="12.5" font-weight="700" fill="#0b57d0">150</text><text x="430" y="285" font-size="12" fill="#64748b">Handouts</text>
  <text x="64" y="317" font-size="12.5" fill="#334155">Supplies</text><text x="240" y="317" font-size="12.5" font-weight="700" fill="#0b57d0">250</text><text x="430" y="317" font-size="12" fill="#64748b">Notebooks</text>
  <!-- Red Highlights -->
  <rect x="224" y="234" width="160" height="94" rx="6" fill="#ef2323" fill-opacity="0.12" stroke="#ef2323" stroke-width="3"/>
  <line x1="422" y1="281" x2="390" y2="281" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "10_sheets_sum_chart.svg",
        "Sheets: Auto-Add with =SUM() & Chart",
        "docs.google.com/spreadsheets/d/...",
        workspace_topbar("#0f9d58", "2026-Monthly-Budget") + '''
  <text x="36" y="120" font-size="12" fill="#334155">Data &#8594; Sort sheet   |   Insert &#8594; Chart   |   &#931; Functions</text>
  <rect x="16" y="138" width="768" height="28" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="30" y="156" font-size="12" font-weight="700" fill="#0f172a">B5</text>
  <line x1="68" y1="142" x2="68" y2="162" stroke="#cbd5e1"/>
  <text x="82" y="156" font-size="12" font-style="italic" font-weight="700" fill="#475569">fx</text>
  <text x="114" y="156" font-size="12.5" font-weight="700" fill="#0b57d0">=SUM(B2:B4)</text>
  <!-- Table on Left -->
  <rect x="20" y="174" width="380" height="188" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <rect x="20" y="174" width="380" height="30" rx="8" fill="#dcfce7"/>
  <text x="36" y="194" font-size="12" font-weight="700" fill="#0f172a">Item</text><text x="210" y="194" font-size="12" font-weight="700" fill="#0f172a">Cost</text>
  <text x="36" y="226" font-size="12" fill="#334155">Internet Load</text><text x="210" y="226" font-size="12" fill="#334155">500</text>
  <text x="36" y="254" font-size="12" fill="#334155">Printing</text><text x="210" y="254" font-size="12" fill="#334155">150</text>
  <text x="36" y="282" font-size="12" fill="#334155">Supplies</text><text x="210" y="282" font-size="12" fill="#334155">250</text>
  <rect x="20" y="302" width="380" height="36" fill="#e8f0fe"/>
  <text x="36" y="325" font-size="12.5" font-weight="700" fill="#0f172a">Total</text><text x="210" y="325" font-size="13" font-weight="700" fill="#0b57d0">900</text>
  <!-- Chart on Right -->
  <rect x="424" y="174" width="354" height="214" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="444" y="200" font-size="13" font-weight="700" fill="#0f172a">Optional: Insert &#8594; Chart</text>
  <rect x="462" y="232" width="52" height="110" rx="4" fill="#1a73e8"/><text x="488" y="358" font-size="11" fill="#334155" text-anchor="middle">Internet</text>
  <rect x="556" y="294" width="52" height="48" rx="4" fill="#16a34a"/><text x="582" y="358" font-size="11" fill="#334155" text-anchor="middle">Supplies</text>
  <rect x="650" y="312" width="52" height="30" rx="4" fill="#f59e0b"/><text x="676" y="358" font-size="11" fill="#334155" text-anchor="middle">Printing</text>
  <!-- Red Highlights -->
  <rect x="102" y="135" width="146" height="34" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="196" y="300" width="140" height="40" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="306" y1="152" x2="254" y2="152" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="378" y1="320" x2="342" y2="320" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    # --- PART 3: GOOGLE SLIDES (Steps 11-14) ---
    (
        "11_slides_open_new.svg",
        "Open a Blank Google Slides Deck",
        "drive.google.com/drive/my-drive",
        drive_new_menu(
            "Google Slides",
            290,
            "What is Google Slides?",
            "An online presentation maker (like Microsoft PowerPoint).",
            "Use it for visual reports, school presentations, or photo decks.",
        ),
    ),
    (
        "12_slides_name_theme.svg",
        "Slides: Name File & Pick a Theme",
        "docs.google.com/presentation/d/...",
        workspace_topbar("#f4b400", "Untitled presentation -> My Slides", extra_btn='<rect x="620" y="49" width="68" height="30" rx="15" fill="#ffffff" stroke="#cbd5e1"/><text x="654" y="69" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">Slideshow</text>') + '''
  <text x="36" y="120" font-size="12" fill="#334155">+ New slide   |   Background   Layout &#9662;   Theme   Transition</text>
  <!-- Left Thumbnails (1 Empty Slide) -->
  <rect x="16" y="144" width="132" height="256" fill="#f8fafd"/>
  <rect x="26" y="150" width="112" height="66" rx="6" fill="#ffffff" stroke="#1a73e8" stroke-width="2.5"/>
  <text x="82" y="186" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">Slide 1 (Blank)</text>
  <!-- Empty Slide 1 Canvas -->
  <rect x="162" y="148" width="452" height="248" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="194" y="196" width="388" height="58" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-dasharray="5 4"/>
  <text x="388" y="232" font-size="16" fill="#94a3b8" text-anchor="middle">Click to add title</text>
  <rect x="234" y="268" width="308" height="36" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-dasharray="5 4"/>
  <text x="388" y="291" font-size="12.5" fill="#94a3b8" text-anchor="middle">Click to add subtitle</text>
  <!-- Right Themes Panel -->
  <rect x="626" y="146" width="156" height="252" rx="10" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="642" y="170" font-size="13" font-weight="700" fill="#0f172a">Themes</text>
  <rect x="640" y="184" width="128" height="52" rx="6" fill="#1e293b"/>
  <text x="704" y="214" font-size="11.5" font-weight="700" fill="#ffffff" text-anchor="middle">Simple Dark</text>
  <rect x="640" y="246" width="128" height="52" rx="6" fill="#e8f0fe" stroke="#1a73e8" stroke-width="2"/>
  <text x="704" y="276" font-size="11.5" font-weight="700" fill="#1a73e8" text-anchor="middle">Modern Blue</text>
  <!-- Red Highlights -->
  <rect x="50" y="42" width="226" height="30" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="634" y="242" width="140" height="60" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="576" y1="272" x2="628" y2="272" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "13_slides_fill_add.svg",
        "Slides: Type Text, Add Slide & Image",
        "docs.google.com/presentation/d/...",
        workspace_topbar("#f4b400", "2026-Project-Presentation", extra_btn='<rect x="620" y="49" width="68" height="30" rx="15" fill="#ffffff" stroke="#cbd5e1"/><text x="654" y="69" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">Slideshow</text>') + '''
  <text x="36" y="120" font-size="12" font-weight="700" fill="#0f172a">+ New slide   |   Insert &#8594; Image   |   Layout &#9662;   Theme</text>
  <rect x="16" y="144" width="132" height="256" fill="#f8fafd"/>
  <rect x="26" y="150" width="112" height="66" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="82" y="186" font-size="11" fill="#475569" text-anchor="middle">Slide 1: Title</text>
  <rect x="26" y="228" width="112" height="66" rx="6" fill="#ffffff" stroke="#1a73e8" stroke-width="2.5"/>
  <text x="82" y="264" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">Slide 2: Content</text>
  <rect x="166" y="148" width="600" height="250" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="196" y="192" font-size="18" font-weight="700" fill="#0f172a">How We Stay Organized</text>
  <text x="196" y="226" font-size="13" fill="#334155">&#8226; Keep only 3 to 5 short bullet points</text>
  <text x="196" y="254" font-size="13" fill="#334155">&#8226; Click Insert &#8594; Image to add a picture</text>
  <rect x="496" y="182" width="236" height="176" rx="10" fill="#dbeafe" stroke="#1a73e8" stroke-width="2"/>
  <text x="614" y="274" font-size="12.5" font-weight="700" fill="#1e3a8a" text-anchor="middle">[ Inserted Photo ]</text>
  <!-- Red Highlights -->
  <rect x="26" y="99" width="94" height="32" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="134" y="99" width="128" height="32" rx="8" fill="#ef2323" fill-opacity="0.12" stroke="#ef2323" stroke-width="2.8"/>
  <rect x="22" y="224" width="120" height="74" rx="8" fill="none" stroke="#ef2323" stroke-width="2.8"/>
''',
    ),
    (
        "14_slides_slideshow.svg",
        "Slides: Present Full-Screen",
        "docs.google.com/presentation/d/...",
        workspace_topbar("#f4b400", "2026-Project-Presentation", extra_btn='<rect x="618" y="49" width="70" height="30" rx="15" fill="#ffffff" stroke="#1a73e8" stroke-width="1.8"/><text x="653" y="69" font-size="11.5" font-weight="700" fill="#1a73e8" text-anchor="middle">Slideshow</text>') + '''
  <text x="36" y="120" font-size="12" fill="#334155">+ New slide   |   Insert   Format   Slide   Arrange   Tools</text>
  <rect x="130" y="148" width="540" height="254" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="164" y="196" font-size="19" font-weight="700" fill="#0f172a">Ready to Present!</text>
  <text x="164" y="232" font-size="13" fill="#334155">1. Click Slideshow at the top-right to go full-screen.</text>
  <text x="164" y="260" font-size="13" fill="#334155">2. Use Arrow keys or click to move to the next slide.</text>
  <text x="164" y="288" font-size="13" fill="#334155">3. Press Esc anytime to return to editing.</text>
  <rect x="614" y="45" width="78" height="38" rx="16" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="556" y1="64" x2="608" y2="64" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    # --- PART 4: SHARE, EXPORT PDF & CALENDAR/MEET (Steps 15-16) ---
    (
        "15_share_export_pdf.svg",
        "Share Live or Download as PDF",
        "docs.google.com/document/d/...",
        workspace_topbar("#4285f4", "2026-Weekly-Report") + '''
  <rect x="46" y="92" width="180" height="148" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="64" y="118" font-size="12.5" fill="#334155">Share</text>
  <text x="64" y="144" font-size="12.5" fill="#334155">Version history     &#8250;</text>
  <rect x="52" y="156" width="168" height="28" rx="6" fill="#d3e3fd"/>
  <text x="64" y="175" font-size="12.5" font-weight="700" fill="#001d35">Download            &#8250;</text>
  <text x="64" y="206" font-size="12.5" fill="#334155">Print</text>
  <rect x="230" y="152" width="206" height="122" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="248" y="180" font-size="12.5" fill="#334155">Microsoft Word (.docx)</text>
  <rect x="236" y="190" width="194" height="30" rx="6" fill="#d3e3fd"/>
  <text x="248" y="210" font-size="12.5" font-weight="700" fill="#001d35">PDF Document (.pdf)</text>
  <text x="248" y="242" font-size="12.5" fill="#334155">Plain Text (.txt)</text>
  <rect x="466" y="112" width="308" height="220" rx="14" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="488" y="144" font-size="15" font-weight="700" fill="#0f172a">Share with Others</text>
  <rect x="488" y="160" width="264" height="34" rx="8" fill="#ffffff" stroke="#94a3b8"/>
  <text x="502" y="182" font-size="12" fill="#64748b">Add people by Gmail...</text>
  <text x="488" y="220" font-size="12.5" font-weight="700" fill="#0f172a">Viewer / Commenter / Editor</text>
  <rect x="488" y="274" width="110" height="32" rx="16" fill="#ffffff" stroke="#0b57d0" stroke-width="1.5"/>
  <text x="543" y="294" font-size="12" font-weight="700" fill="#0b57d0" text-anchor="middle">Copy link</text>
  <rect x="48" y="68" width="34" height="22" rx="5" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="690" y="45" width="92" height="38" rx="16" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="234" y="188" width="198" height="34" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="636" y1="64" x2="684" y2="64" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "16_meet_calendar_bonus.svg",
        "Bonus: Calendar & Google Meet",
        "calendar.google.com",
        '''
  <rect x="0" y="38" width="800" height="48" fill="#f8fafd"/>
  <text x="24" y="68" font-size="16" font-weight="700" fill="#1e293b">Google Calendar</text>
  <rect x="170" y="98" width="460" height="296" rx="16" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="198" y="134" font-size="17" font-weight="700" fill="#0f172a">Weekly Team Check-In</text>
  <line x1="198" y1="146" x2="602" y2="146" stroke="#1a73e8" stroke-width="2"/>
  <text x="198" y="176" font-size="13" fill="#334155">Wednesday, Dec 16 &#8226; 2:00 PM &#8211; 2:45 PM</text>
  <rect x="198" y="196" width="404" height="36" rx="8" fill="#f0f4f9" stroke="#cbd5e1"/>
  <text x="214" y="219" font-size="12.5" fill="#475569">Add guests: teammate@gmail.com</text>
  <rect x="198" y="248" width="290" height="40" rx="8" fill="#1a73e8"/>
  <text x="343" y="273" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">Join with Google Meet (Auto-Link)</text>
  <text x="198" y="314" font-size="12" fill="#475569">Guests automatically receive the calendar invite &amp; video link.</text>
  <rect x="522" y="340" width="80" height="34" rx="17" fill="#0b57d0"/>
  <text x="562" y="362" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">Save</text>
  <rect x="14" y="45" width="150" height="34" rx="8" fill="#ef2323" fill-opacity="0.12" stroke="#ef2323" stroke-width="2.8"/>
  <rect x="194" y="244" width="298" height="48" rx="10" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="518" y="336" width="88" height="42" rx="18" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="556" y1="268" x2="498" y2="268" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()
    for filename, badge, url_text, body in DIAGRAMS:
        step_num = int(filename.split("_")[0])
        svg_text = wrap_svg(step_num, badge, url_text, body)
        (OUT_DIR / filename).write_text(svg_text, encoding="utf-8")
    print(f"Generated {len(DIAGRAMS)} beginner-first 2026 Google Workspace SVG diagrams -> {OUT_DIR}")


if __name__ == "__main__":
    main()
