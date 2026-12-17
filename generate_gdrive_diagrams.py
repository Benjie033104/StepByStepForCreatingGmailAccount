"""Generate 12 crisp annotated SVG UI diagrams combining both video tutorials in the 2026 Google Drive (Material 3 + Gemini) UI."""
import html
from pathlib import Path

OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_gdrive")


def wrap_svg(step_num: int, badge_text: str, body: str) -> str:
    badge_w = max(230, len(f"Step {step_num}: {badge_text}") * 8.8 + 38)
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
  <!-- Top Browser Chrome Bar -->
  <rect x="0" y="0" width="800" height="38" rx="12" fill="#e9eef6"/>
  <rect x="0" y="22" width="800" height="16" fill="#e9eef6"/>
  <circle cx="20" cy="19" r="5.5" fill="#ef4444"/>
  <circle cx="38" cy="19" r="5.5" fill="#f59e0b"/>
  <circle cx="56" cy="19" r="5.5" fill="#22c55e"/>
  <rect x="82" y="7" width="560" height="24" rx="12" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="100" y="23" font-size="11.5" fill="#334155">drive.google.com/drive/my-drive</text>
  {body}
  <!-- Step Badge -->
  <rect x="16" y="414" width="{badge_w:.0f}" height="32" rx="16" fill="#ef2323" stroke="#ffffff" stroke-width="2.5"/>
  <text x="{16 + badge_w / 2:.1f}" y="435" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Step {step_num}: {escaped_badge}</text>
</svg>
'''


def drive_2026_shell(
    active_nav: str = "My Drive",
    title: str = "My Drive",
    show_chips: bool = True,
    show_view_toggle: bool = True,
) -> str:
    navs = [
        ("Home", 142),
        ("Activity", 168),
        ("My Drive", 198),
        ("Computers", 224),
        ("Shared with me", 254),
        ("Recent", 280),
        ("Starred", 306),
        ("Spam", 336),
        ("Trash", 362),
    ]
    nav_svg = []
    for label, y in navs:
        is_act = label == active_nav
        bg = "#c2e7ff" if is_act else "transparent"
        fw = "700" if is_act else "500"
        col = "#001d35" if is_act else "#334155"
        nav_svg.append(
            f'<rect x="12" y="{y}" width="154" height="24" rx="12" fill="{bg}"/>'
            f'<text x="28" y="{y + 16}" font-size="12" font-weight="{fw}" fill="{col}">{label}</text>'
        )
        if is_act:
            nav_svg.append(
                f'<rect x="9" y="{y - 2}" width="160" height="28" rx="12" fill="none" stroke="#ef2323" stroke-width="2.8"/>'
            )

    chips = ""
    if show_chips:
        chips = '''
  <!-- 2026 Filter Chips -->
  <rect x="200" y="132" width="66" height="24" rx="7" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="233" y="148" font-size="11.5" fill="#334155" text-anchor="middle">Type &#9662;</text>
  <rect x="274" y="132" width="76" height="24" rx="7" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="312" y="148" font-size="11.5" fill="#334155" text-anchor="middle">People &#9662;</text>
  <rect x="358" y="132" width="84" height="24" rx="7" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="400" y="148" font-size="11.5" fill="#334155" text-anchor="middle">Modified &#9662;</text>
  <rect x="450" y="132" width="76" height="24" rx="7" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="488" y="148" font-size="11.5" fill="#334155" text-anchor="middle">Source &#9662;</text>
'''

    view_toggle = ""
    if show_view_toggle:
        view_toggle = '''
  <!-- 2026 List / Grid Pill Toggle + Details (i) -->
  <rect x="668" y="100" width="68" height="26" rx="13" fill="#f0f4f9" stroke="#cbd5e1"/>
  <rect x="670" y="102" width="32" height="22" rx="11" fill="#c2e7ff"/>
  <text x="686" y="117" font-size="11" font-weight="700" fill="#001d35" text-anchor="middle">&#9776;</text>
  <text x="718" y="117" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">&#8862;</text>
  <circle cx="756" cy="113" r="10" fill="none" stroke="#475569" stroke-width="1.5"/>
  <text x="756" y="117" font-size="11.5" font-weight="700" fill="#475569" text-anchor="middle">i</text>
'''

    return f'''
  <!-- 2026 Drive Top Header -->
  <rect x="0" y="38" width="800" height="48" fill="#f8fafd"/>
  <polygon points="22,69 30,54 38,69" fill="#0f9d58"/>
  <polygon points="30,54 42,54 50,69 38,69" fill="#4285f4"/>
  <polygon points="22,69 50,69 46,75 26,75" fill="#f4b400"/>
  <text x="58" y="68" font-size="16" font-weight="600" fill="#1e293b">Drive</text>
  <!-- Search in Drive pill + Tune icon -->
  <rect x="184" y="46" width="386" height="32" rx="16" fill="#e9eef6"/>
  <text x="208" y="66" font-size="12.5" fill="#475569">Search in Drive</text>
  <line x1="540" y1="57" x2="556" y2="57" stroke="#475569" stroke-width="1.6"/>
  <line x1="540" y1="66" x2="556" y2="66" stroke="#475569" stroke-width="1.6"/>
  <!-- Top-Right 2026 Icons -->
  <circle cx="654" cy="62" r="9" fill="none" stroke="#475569" stroke-width="1.6"/>
  <text x="654" y="66" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">?</text>
  <circle cx="682" cy="62" r="8" fill="none" stroke="#475569" stroke-width="1.6"/>
  <path d="M 712 52 L 715 59 L 722 62 L 715 65 L 712 72 L 709 65 L 702 62 L 709 59 Z" fill="#1a73e8"/>
  <circle cx="736" cy="58" r="2" fill="#475569"/><circle cx="742" cy="58" r="2" fill="#475569"/><circle cx="748" cy="58" r="2" fill="#475569"/>
  <circle cx="736" cy="65" r="2" fill="#475569"/><circle cx="742" cy="65" r="2" fill="#475569"/><circle cx="748" cy="65" r="2" fill="#475569"/>
  <circle cx="774" cy="62" r="13" fill="#1a73e8"/>
  <text x="774" y="66.5" font-size="12.5" font-weight="700" fill="#ffffff" text-anchor="middle">J</text>
  <!-- Left Sidebar -->
  <rect x="0" y="86" width="180" height="374" fill="#f8fafd"/>
  <rect x="14" y="92" width="92" height="38" rx="12" fill="#ffffff" stroke="#e2e8f0" filter="url(#shadow)"/>
  <text x="60" y="116" font-size="13.5" font-weight="700" fill="#1e293b" text-anchor="middle">+ New</text>
  {"".join(nav_svg)}
  <!-- Storage indicator -->
  <rect x="24" y="392" width="132" height="4" rx="2" fill="#dbe4f0"/>
  <rect x="24" y="392" width="28" height="4" rx="2" fill="#1a73e8"/>
  <text x="24" y="407" font-size="10.5" fill="#475569">0.4 GB of 15 GB used</text>
  <!-- Material 3 Rounded White Main Card -->
  <rect x="180" y="88" width="606" height="358" rx="16" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="200" y="118" font-size="17" font-weight="600" fill="#1e293b">{html.escape(title)}</text>
  {view_toggle}
  {chips}
'''


DIAGRAMS = [
    (
        "01_open_drive.svg",
        "Open Google Drive",
        drive_2026_shell("Home", "Welcome to Drive", show_chips=True) + '''
  <rect x="200" y="168" width="566" height="44" rx="10" fill="#f0f4f9" stroke="#dbe4f0"/>
  <text x="218" y="195" font-size="12" fill="#334155">2026 Home view surfaces suggested files and recent folders automatically</text>
  <!-- Google Apps Launcher Popover -->
  <rect x="596" y="84" width="188" height="162" rx="14" fill="#e9eef6" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="610" y="98" width="50" height="54" rx="10" fill="#ffffff"/>
  <text x="635" y="142" font-size="11" fill="#334155" text-anchor="middle">Gmail</text>
  <rect x="666" y="98" width="50" height="54" rx="10" fill="#d3e3fd" stroke="#1a73e8" stroke-width="1.5"/>
  <text x="691" y="142" font-size="11" font-weight="700" fill="#0b57d0" text-anchor="middle">Drive</text>
  <rect x="722" y="98" width="50" height="54" rx="10" fill="#ffffff"/>
  <text x="747" y="142" font-size="11" fill="#334155" text-anchor="middle">Docs</text>
  <rect x="610" y="160" width="50" height="54" rx="10" fill="#ffffff"/>
  <text x="635" y="204" font-size="11" fill="#334155" text-anchor="middle">Sheets</text>
  <rect x="666" y="160" width="50" height="54" rx="10" fill="#ffffff"/>
  <text x="691" y="204" font-size="11" fill="#334155" text-anchor="middle">Slides</text>
  <!-- Red Highlights -->
  <rect x="82" y="5" width="212" height="28" rx="10" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="728" y="48" width="28" height="26" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="662" y="94" width="58" height="62" rx="10" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="362" y1="19" x2="304" y2="19" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="588" y1="125" x2="654" y2="125" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "02_list_grid_sort.svg",
        "Switch List/Grid & Sort Files",
        drive_2026_shell("My Drive", "My Drive", show_chips=True) + '''
  <!-- Sortable Column Headers -->
  <rect x="200" y="168" width="566" height="32" rx="6" fill="#f8fafd" stroke="#e2e8f0"/>
  <text x="216" y="188" font-size="12" font-weight="700" fill="#0f172a">Name &#8593;</text>
  <text x="456" y="188" font-size="12" font-weight="700" fill="#475569">Owner</text>
  <text x="564" y="188" font-size="12" font-weight="700" fill="#0f172a">Date modified &#9662;</text>
  <text x="698" y="188" font-size="12" font-weight="700" fill="#475569">File size</text>
  <!-- Sample Rows -->
  <line x1="200" y1="234" x2="766" y2="234" stroke="#f1f5f9"/>
  <text x="216" y="220" font-size="12.5" fill="#1e293b">01 Work &amp; Resume (Folder)</text>
  <text x="456" y="220" font-size="12" fill="#64748b">me</text>
  <text x="564" y="220" font-size="12" fill="#64748b">Today</text>
  <text x="698" y="220" font-size="12" fill="#64748b">&#8212;</text>
  <line x1="200" y1="268" x2="766" y2="268" stroke="#f1f5f9"/>
  <text x="216" y="254" font-size="12.5" fill="#1e293b">2026-Resume-JuanDelaCruz.pdf</text>
  <text x="456" y="254" font-size="12" fill="#64748b">me</text>
  <text x="564" y="254" font-size="12" fill="#64748b">Yesterday</text>
  <text x="698" y="254" font-size="12" fill="#64748b">420 KB</text>
  <!-- Red Highlights -->
  <rect x="664" y="96" width="76" height="34" rx="14" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="206" y="166" width="84" height="34" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="556" y="166" width="120" height="34" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="608" y1="113" x2="656" y2="113" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="616" y1="242" x2="616" y2="208" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "03_search_filter.svg",
        "Search & Filter by Type/Date",
        drive_2026_shell("My Drive", "Search results", show_chips=True) + '''
  <rect x="200" y="162" width="168" height="148" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="206" y="170" width="156" height="28" rx="6" fill="#d3e3fd"/>
  <text x="220" y="189" font-size="12.5" font-weight="700" fill="#001d35">Documents</text>
  <text x="220" y="216" font-size="12.5" fill="#334155">Spreadsheets</text>
  <text x="220" y="242" font-size="12.5" fill="#334155">PDFs</text>
  <text x="220" y="268" font-size="12.5" fill="#334155">Photos &amp; images</text>
  <text x="220" y="294" font-size="12.5" fill="#334155">Folders</text>
  <!-- Red Highlights -->
  <rect x="180" y="42" width="394" height="40" rx="18" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="196" y="128" width="334" height="32" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="620" y1="62" x2="582" y2="62" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="582" y1="144" x2="538" y2="144" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "04_create_folder.svg",
        "Click + New → New folder",
        drive_2026_shell("My Drive", "My Drive", show_chips=True) + '''
  <rect x="16" y="134" width="194" height="154" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="22" y="142" width="182" height="32" rx="8" fill="#d3e3fd"/>
  <text x="40" y="163" font-size="12.5" font-weight="700" fill="#001d35">New folder</text>
  <line x1="22" y1="180" x2="204" y2="180" stroke="#e2e8f0"/>
  <text x="40" y="202" font-size="12.5" fill="#334155">File upload</text>
  <text x="40" y="230" font-size="12.5" fill="#334155">Folder upload</text>
  <line x1="22" y1="242" x2="204" y2="242" stroke="#e2e8f0"/>
  <text x="40" y="264" font-size="12.5" fill="#334155">Google Docs</text>
  <rect x="330" y="170" width="330" height="168" rx="16" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="354" y="202" font-size="16" font-weight="600" fill="#1e293b">New folder</text>
  <rect x="354" y="220" width="282" height="38" rx="8" fill="#ffffff" stroke="#0b57d0" stroke-width="2"/>
  <text x="366" y="244" font-size="13.5" fill="#0f172a">School &amp; Work Files</text>
  <text x="536" y="312" font-size="13" font-weight="600" fill="#0b57d0">Cancel</text>
  <rect x="588" y="292" width="68" height="30" rx="15" fill="#0b57d0"/>
  <text x="622" y="312" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">Create</text>
  <!-- Red Highlights -->
  <rect x="10" y="88" width="100" height="44" rx="12" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="20" y="140" width="186" height="36" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="582" y="288" width="80" height="38" rx="16" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="264" y1="158" x2="214" y2="158" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="622" y1="364" x2="622" y2="332" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "05_upload_files.svg",
        "Upload Files or Folders",
        drive_2026_shell("My Drive", "My Drive  ›  School & Work Files", show_chips=True) + '''
  <rect x="16" y="134" width="194" height="154" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="40" y="163" font-size="12.5" fill="#334155">New folder</text>
  <line x1="22" y1="176" x2="204" y2="176" stroke="#e2e8f0"/>
  <rect x="22" y="182" width="182" height="28" rx="6" fill="#d3e3fd"/>
  <text x="40" y="201" font-size="12.5" font-weight="700" fill="#001d35">File upload</text>
  <text x="40" y="230" font-size="12.5" font-weight="700" fill="#001d35">Folder upload</text>
  <line x1="22" y1="242" x2="204" y2="242" stroke="#e2e8f0"/>
  <text x="40" y="264" font-size="12.5" fill="#334155">Google Docs</text>
  <rect x="240" y="176" width="522" height="210" rx="14" fill="#f8fafd" stroke="#94a3b8" stroke-dasharray="8 6" stroke-width="2"/>
  <text x="501" y="272" font-size="15" font-weight="700" fill="#1e293b" text-anchor="middle">Or drag files from Windows / Desktop here</text>
  <text x="501" y="296" font-size="12.5" fill="#64748b" text-anchor="middle">Files upload straight into the currently open folder</text>
  <!-- Red Highlights -->
  <rect x="10" y="88" width="100" height="44" rx="12" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="194" y="96" width="278" height="30" rx="8" fill="#ef2323" fill-opacity="0.10" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="20" y="180" width="186" height="58" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="258" y1="209" x2="214" y2="209" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "06_move_to_folder.svg",
        "Move via Drag or Organize",
        drive_2026_shell("My Drive", "My Drive", show_chips=True) + '''
  <rect x="200" y="164" width="188" height="38" rx="10" fill="#f0f4f9" stroke="#cbd5e1"/>
  <text x="218" y="188" font-size="12.5" font-weight="700" fill="#0f172a">School &amp; Work Files</text>
  <rect x="200" y="210" width="566" height="40" rx="10" fill="#e8f0fe" stroke="#bfdbfe"/>
  <text x="220" y="235" font-size="13" font-weight="600" fill="#0f172a">2026-Resume-JuanDelaCruz.pdf</text>
  <text x="742" y="236" font-size="18" font-weight="700" fill="#1e293b">&#8942;</text>
  <rect x="430" y="252" width="166" height="146" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="448" y="276" font-size="12.5" fill="#334155">Download</text>
  <text x="448" y="300" font-size="12.5" fill="#334155">Rename</text>
  <rect x="436" y="310" width="154" height="28" rx="6" fill="#d3e3fd"/>
  <text x="448" y="329" font-size="12.5" font-weight="700" fill="#001d35">Organize        &#8250;</text>
  <text x="448" y="362" font-size="12.5" fill="#334155">Move to trash</text>
  <rect x="600" y="294" width="166" height="114" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="606" y="300" width="154" height="30" rx="6" fill="#d3e3fd"/>
  <text x="618" y="320" font-size="12.5" font-weight="700" fill="#001d35">Move</text>
  <text x="618" y="350" font-size="12.5" fill="#334155">Add shortcut</text>
  <text x="618" y="378" font-size="12.5" fill="#334155">Add to starred</text>
  <!-- Red Highlights + Drag Arrow -->
  <rect x="196" y="160" width="196" height="44" rx="10" fill="#ef2323" fill-opacity="0.12" stroke="#ef2323" stroke-width="2.5"/>
  <line x1="294" y1="214" x2="294" y2="206" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <rect x="732" y="214" width="26" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="434" y="308" width="158" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="604" y="298" width="158" height="34" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="382" y1="324" x2="426" y2="324" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="683" y1="258" x2="683" y2="292" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "07_color_rename.svg",
        "Rename & Color-Code Folders",
        drive_2026_shell("My Drive", "My Drive", show_chips=True) + '''
  <!-- Colored Folder Cards -->
  <rect x="200" y="168" width="176" height="44" rx="12" fill="#f0f4f9" stroke="#cbd5e1"/>
  <rect x="214" y="180" width="22" height="18" rx="3" fill="#dc2626"/>
  <text x="246" y="195" font-size="12.5" font-weight="600" fill="#0f172a">Urgent IDs</text>
  <rect x="392" y="168" width="176" height="44" rx="12" fill="#e8f0fe" stroke="#1a73e8"/>
  <rect x="406" y="180" width="22" height="18" rx="3" fill="#0b57d0"/>
  <text x="438" y="195" font-size="12.5" font-weight="700" fill="#0f172a">Work &amp; CV</text>
  <text x="546" y="196" font-size="16" font-weight="700" fill="#1e293b">&#8942;</text>
  <rect x="584" y="168" width="176" height="44" rx="12" fill="#f0f4f9" stroke="#cbd5e1"/>
  <rect x="598" y="180" width="22" height="18" rx="3" fill="#16a34a"/>
  <text x="630" y="195" font-size="12.5" font-weight="600" fill="#0f172a">Receipts</text>
  <!-- Organize Popover -->
  <rect x="400" y="226" width="220" height="156" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="418" y="254" font-size="12.5" font-weight="700" fill="#0f172a">Rename</text>
  <line x1="412" y1="266" x2="608" y2="266" stroke="#e2e8f0"/>
  <text x="418" y="290" font-size="12.5" font-weight="700" fill="#0f172a">Organize &#8594; Folder color:</text>
  <circle cx="432" cy="324" r="11" fill="#dc2626"/>
  <circle cx="464" cy="324" r="11" fill="#0b57d0"/>
  <circle cx="496" cy="324" r="11" fill="#16a34a"/>
  <circle cx="528" cy="324" r="11" fill="#f59e0b"/>
  <!-- Red Highlights -->
  <rect x="536" y="174" width="26" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="408" y="232" width="100" height="28" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="410" y="304" width="140" height="40" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="344" y1="324" x2="402" y2="324" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "08_add_to_starred.svg",
        "Add Files to Starred (Favorites)",
        drive_2026_shell("My Drive", "My Drive", show_chips=True) + '''
  <!-- File Row inside My Drive -->
  <rect x="200" y="168" width="566" height="40" rx="10" fill="#e8f0fe" stroke="#bfdbfe"/>
  <text x="220" y="193" font-size="13" font-weight="700" fill="#0f172a">2026-Resume-JuanDelaCruz.pdf</text>
  <text x="742" y="194" font-size="18" font-weight="700" fill="#1e293b">&#8942;</text>
  <!-- Context Menu -> Organize -> Add to starred -->
  <rect x="424" y="212" width="166" height="146" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="442" y="238" font-size="12.5" fill="#334155">Download</text>
  <text x="442" y="264" font-size="12.5" fill="#334155">Rename</text>
  <rect x="430" y="276" width="154" height="28" rx="6" fill="#d3e3fd"/>
  <text x="442" y="295" font-size="12.5" font-weight="700" fill="#001d35">Organize        &#8250;</text>
  <text x="442" y="328" font-size="12.5" fill="#334155">Move to trash</text>
  <!-- Submenu -->
  <rect x="596" y="268" width="172" height="114" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="614" y="294" font-size="12.5" fill="#334155">Move</text>
  <text x="614" y="320" font-size="12.5" fill="#334155">Add shortcut</text>
  <rect x="602" y="332" width="160" height="32" rx="6" fill="#d3e3fd"/>
  <text x="614" y="353" font-size="12.5" font-weight="700" fill="#001d35">&#9733; Add to starred</text>
  <!-- Note explaining Starred -->
  <rect x="198" y="366" width="386" height="34" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
  <text x="210" y="387" font-size="11.5" font-weight="700" fill="#92400e">Appears in Starred on the left for 1-click favorite access!</text>
  <!-- Red Highlights -->
  <rect x="732" y="172" width="26" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="428" y="274" width="158" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="600" y="330" width="164" height="36" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="9" y="304" width="160" height="28" rx="12" fill="#ef2323" fill-opacity="0.12" stroke="#ef2323" stroke-width="2.8"/>
  <line x1="376" y1="290" x2="420" y2="290" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="682" y1="226" x2="682" y2="322" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="198" y1="318" x2="174" y2="318" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "09_preview_file.svg",
        "Preview Files Without Opening",
        drive_2026_shell("My Drive", "My Drive", show_chips=False, show_view_toggle=False) + '''
  <rect x="196" y="96" width="574" height="332" rx="14" fill="#1e293b"/>
  <text x="218" y="124" font-size="13" font-weight="600" fill="#ffffff">2026-Resume-JuanDelaCruz.pdf</text>
  <rect x="660" y="106" width="92" height="26" rx="13" fill="#0b57d0"/>
  <text x="706" y="123" font-size="11.5" font-weight="700" fill="#ffffff" text-anchor="middle">Open with &#9662;</text>
  <rect x="330" y="146" width="306" height="260" rx="8" fill="#ffffff"/>
  <rect x="356" y="172" width="140" height="14" rx="4" fill="#1e293b"/>
  <rect x="356" y="198" width="250" height="8" rx="3" fill="#cbd5e1"/>
  <rect x="356" y="216" width="220" height="8" rx="3" fill="#cbd5e1"/>
  <rect x="356" y="246" width="250" height="8" rx="3" fill="#e2e8f0"/>
  <rect x="356" y="264" width="236" height="8" rx="3" fill="#e2e8f0"/>
  <rect x="356" y="282" width="190" height="8" rx="3" fill="#e2e8f0"/>
  <rect x="214" y="346" width="268" height="32" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
  <text x="348" y="366" font-size="11.5" font-weight="700" fill="#92400e" text-anchor="middle">Tip: Click a file &amp; press Spacebar to preview</text>
  <rect x="324" y="142" width="318" height="268" rx="10" fill="none" stroke="#ef2323" stroke-width="3"/>
  <line x1="286" y1="260" x2="318" y2="260" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "10_share_permissions.svg",
        "Share & Set Permissions",
        drive_2026_shell("My Drive", "My Drive", show_chips=False, show_view_toggle=False) + '''
  <rect x="220" y="108" width="536" height="310" rx="16" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="246" y="142" font-size="16" font-weight="600" fill="#0f172a">Share &#8220;Work &amp; CV&#8221;</text>
  <rect x="246" y="156" width="484" height="36" rx="8" fill="#ffffff" stroke="#94a3b8"/>
  <text x="262" y="179" font-size="12.5" fill="#64748b">Add people, groups, and calendar events</text>
  <text x="246" y="218" font-size="13" font-weight="700" fill="#1e293b">General access</text>
  <rect x="246" y="228" width="248" height="34" rx="8" fill="#f8fafd" stroke="#cbd5e1"/>
  <text x="260" y="250" font-size="12.5" font-weight="600" fill="#0f172a">Anyone with the link &#9662;</text>
  <rect x="580" y="228" width="150" height="34" rx="8" fill="#e8f0fe" stroke="#0b57d0" stroke-width="1.5"/>
  <text x="655" y="250" font-size="12.5" font-weight="700" fill="#0b57d0" text-anchor="middle">Viewer &#9662;</text>
  <rect x="546" y="268" width="184" height="84" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="564" y="290" font-size="12" font-weight="700" fill="#0f172a">Viewer (Read only)</text>
  <text x="564" y="314" font-size="12" fill="#334155">Commenter (Notes)</text>
  <text x="564" y="338" font-size="12" fill="#334155">Editor (Full edit)</text>
  <rect x="246" y="366" width="112" height="34" rx="17" fill="#ffffff" stroke="#0b57d0" stroke-width="1.5"/>
  <text x="302" y="388" font-size="12.5" font-weight="700" fill="#0b57d0" text-anchor="middle">Copy link</text>
  <rect x="650" y="366" width="80" height="34" rx="17" fill="#0b57d0"/>
  <text x="690" y="388" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">Done</text>
  <rect x="576" y="224" width="158" height="42" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="242" y="362" width="120" height="42" rx="18" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="516" y1="245" x2="568" y2="245" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="422" y1="383" x2="370" y2="383" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "11_shared_shortcut.svg",
        "Organize Shared with me",
        drive_2026_shell("Shared with me", "Shared with me", show_chips=True) + '''
  <rect x="200" y="168" width="566" height="40" rx="10" fill="#e8f0fe" stroke="#bfdbfe"/>
  <text x="220" y="193" font-size="13" font-weight="600" fill="#0f172a">Team Guidelines 2026 (Shared Folder)</text>
  <text x="742" y="194" font-size="18" font-weight="700" fill="#1e293b">&#8942;</text>
  <rect x="462" y="214" width="268" height="126" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="482" y="242" font-size="12.5" fill="#334155">Share</text>
  <rect x="468" y="254" width="256" height="32" rx="6" fill="#d3e3fd"/>
  <text x="482" y="275" font-size="12.5" font-weight="700" fill="#001d35">Organize &#8594; Add shortcut to Drive</text>
  <text x="482" y="308" font-size="12.5" fill="#334155">Download</text>
  <rect x="732" y="172" width="26" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="466" y="252" width="260" height="36" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="408" y1="270" x2="458" y2="270" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "12_trash_recovery.svg",
        "Restore or Empty Trash",
        drive_2026_shell("Trash", "Trash", show_chips=False, show_view_toggle=False) + '''
  <rect x="200" y="136" width="566" height="36" rx="10" fill="#fef3c7" stroke="#fcd34d"/>
  <text x="218" y="159" font-size="12" font-weight="600" fill="#92400e">Items in Trash are deleted forever after 30 days (still count toward storage until emptied).</text>
  <rect x="200" y="186" width="566" height="42" rx="10" fill="#f0f4f9" stroke="#cbd5e1"/>
  <text x="220" y="212" font-size="13" font-weight="600" fill="#0f172a">Important-Notes.docx</text>
  <text x="742" y="213" font-size="18" font-weight="700" fill="#1e293b">&#8942;</text>
  <rect x="520" y="234" width="210" height="92" rx="10" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="528" y="242" width="194" height="32" rx="6" fill="#d3e3fd"/>
  <text x="544" y="263" font-size="13" font-weight="700" fill="#001d35">&#8634; Restore</text>
  <text x="544" y="302" font-size="12.5" fill="#dc2626">Delete forever</text>
  <rect x="732" y="190" width="26" height="32" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="524" y="238" width="202" height="40" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="464" y1="258" x2="516" y2="258" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()
    for filename, badge, body in DIAGRAMS:
        step_num = int(filename.split("_")[0])
        svg_text = wrap_svg(step_num, badge, body)
        (OUT_DIR / filename).write_text(svg_text, encoding="utf-8")
    print(f"Generated {len(DIAGRAMS)} 2026-style annotated SVG diagrams -> {OUT_DIR}")


if __name__ == "__main__":
    main()
