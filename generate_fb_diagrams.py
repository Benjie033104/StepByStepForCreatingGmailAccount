"""Generate 8 crisp annotated SVG UI diagrams for the Setting Up a Facebook Page (2026 New Pages Experience) guide."""
import html
from pathlib import Path

OUT_DIR = Path(r"C:\Users\USER\.gemini\antigravity\scratch\exp004-digital-readiness-guide\annotated_facebook")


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
  <rect x="0" y="0" width="800" height="460" rx="12" fill="#f0f2f5" stroke="#cbd5e1" stroke-width="2"/>
  <!-- Top Browser Chrome Bar -->
  <rect x="0" y="0" width="800" height="38" rx="12" fill="#e4e6eb"/>
  <rect x="0" y="22" width="800" height="16" fill="#e4e6eb"/>
  <circle cx="20" cy="19" r="5.5" fill="#ef4444"/>
  <circle cx="38" cy="19" r="5.5" fill="#f59e0b"/>
  <circle cx="56" cy="19" r="5.5" fill="#22c55e"/>
  <rect x="82" y="7" width="560" height="24" rx="12" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="100" y="23" font-size="11.5" fill="#334155">facebook.com/pages/create</text>
  <!-- Facebook Top Nav -->
  <rect x="0" y="38" width="800" height="44" fill="#ffffff"/>
  <line x1="0" y1="82" x2="800" y2="82" stroke="#dce0e6"/>
  <circle cx="30" cy="60" r="15" fill="#1877f2"/>
  <text x="30" y="66" font-size="20" font-weight="800" fill="#ffffff" text-anchor="middle">f</text>
  <rect x="54" y="47" width="160" height="26" rx="13" fill="#f0f2f5"/>
  <text x="72" y="64" font-size="11.5" fill="#65676b">Search Facebook</text>
  <circle cx="726" cy="60" r="13" fill="#e4e6eb"/>
  <text x="726" y="64" font-size="12" font-weight="700" fill="#050505" text-anchor="middle">&#8943;</text>
  <circle cx="766" cy="60" r="14" fill="#1877f2"/>
  <text x="766" y="64.5" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">J</text>
  {body}
  <!-- Step Badge -->
  <rect x="16" y="414" width="{badge_w:.0f}" height="32" rx="16" fill="#ef2323" stroke="#ffffff" stroke-width="2.5"/>
  <text x="{16 + badge_w / 2:.1f}" y="435" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Step {step_num}: {escaped_badge}</text>
</svg>
'''


def fb_create_split(step_label: str, left_body: str, preview_name: str = "Page name", preview_cat: str = "Category") -> str:
    return f'''
  <!-- Left Creation Form Panel -->
  <rect x="0" y="82" width="278" height="378" fill="#ffffff"/>
  <line x1="278" y1="82" x2="278" y2="460" stroke="#dce0e6"/>
  <text x="18" y="106" font-size="11" font-weight="600" fill="#65676b">Pages &#8250; Create a Page</text>
  <text x="18" y="128" font-size="16" font-weight="700" fill="#050505">{html.escape(step_label)}</text>
  <rect x="12" y="90" width="188" height="46" rx="8" fill="none" stroke="#ef2323" stroke-width="2.5"/>
  {left_body}
  <!-- Right Live Preview Card -->
  <rect x="304" y="98" width="472" height="332" rx="12" fill="#ffffff" stroke="#dce0e6" filter="url(#shadow)"/>
  <text x="322" y="120" font-size="11.5" font-weight="700" fill="#65676b">Desktop preview</text>
  <rect x="322" y="130" width="436" height="120" rx="8" fill="#e4e6eb"/>
  <circle cx="372" cy="246" r="34" fill="#ffffff" stroke="#dce0e6" stroke-width="3"/>
  <circle cx="372" cy="246" r="28" fill="#dbeafe"/>
  <text x="418" y="272" font-size="17" font-weight="700" fill="#050505">{html.escape(preview_name)}</text>
  <text x="418" y="292" font-size="12" fill="#65676b">{html.escape(preview_cat)}</text>
  <line x1="322" y1="312" x2="758" y2="312" stroke="#e4e6eb"/>
  <text x="332" y="334" font-size="12" font-weight="600" fill="#1877f2">Posts</text>
  <text x="384" y="334" font-size="12" fill="#65676b">About</text>
  <text x="436" y="334" font-size="12" fill="#65676b">Photos</text>
  <text x="494" y="334" font-size="12" fill="#65676b">Videos</text>
'''


DIAGRAMS = [
    (
        "01_open_create_page.svg",
        "Open Pages → Create new Page",
        '''
  <!-- Left Facebook Menu -->
  <rect x="0" y="82" width="220" height="378" fill="#ffffff"/>
  <line x1="220" y1="82" x2="220" y2="460" stroke="#dce0e6"/>
  <text x="20" y="114" font-size="13" font-weight="600" fill="#050505">Friends</text>
  <text x="20" y="142" font-size="13" font-weight="600" fill="#050505">Groups</text>
  <rect x="10" y="156" width="200" height="34" rx="8" fill="#e7f3ff"/>
  <text x="20" y="178" font-size="13.5" font-weight="700" fill="#1877f2">Pages</text>
  <text x="20" y="210" font-size="13" font-weight="600" fill="#050505">Marketplace</text>
  <!-- Pages Main Area -->
  <text x="248" y="118" font-size="20" font-weight="700" fill="#050505">Pages</text>
  <rect x="248" y="138" width="220" height="38" rx="8" fill="#e7f3ff" stroke="#1877f2" stroke-width="1.5"/>
  <text x="358" y="162" font-size="13.5" font-weight="700" fill="#1877f2" text-anchor="middle">+ Create new Page</text>
  <rect x="248" y="194" width="510" height="70" rx="10" fill="#ffffff" stroke="#dce0e6"/>
  <text x="268" y="224" font-size="13" font-weight="600" fill="#050505">Or go directly to facebook.com/pages/create</text>
  <text x="268" y="246" font-size="12" fill="#65676b">You must be signed in to your personal Facebook account first.</text>
  <!-- Red Highlights -->
  <rect x="6" y="152" width="208" height="42" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="244" y="134" width="228" height="46" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="540" y1="157" x2="478" y2="157" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "02_name_category_bio.svg",
        "Enter Name, Category & Bio",
        fb_create_split(
            "Create a Page",
            '''
  <rect x="18" y="146" width="242" height="38" rx="6" fill="#ffffff" stroke="#1877f2" stroke-width="1.8"/>
  <text x="28" y="170" font-size="12.5" fill="#050505">Sunrise Bakery PH</text>
  <rect x="18" y="196" width="242" height="38" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="28" y="220" font-size="12.5" fill="#050505">Bakery &#8226; Cafe</text>
  <rect x="18" y="246" width="242" height="62" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="28" y="268" font-size="11.5" fill="#334155">Freshly baked bread &amp; pastries daily.</text>
  <rect x="18" y="348" width="242" height="36" rx="8" fill="#1877f2"/>
  <text x="139" y="371" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Create Page</text>
  <!-- Red Highlights -->
  <rect x="14" y="142" width="250" height="170" rx="8" fill="#ef2323" fill-opacity="0.10" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="14" y="344" width="250" height="44" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="330" y1="366" x2="270" y2="366" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
            preview_name="Sunrise Bakery PH",
            preview_cat="Bakery",
        ),
    ),
    (
        "03_contact_hours.svg",
        "Add Contact, Location & Hours",
        fb_create_split(
            "Finish setting up",
            '''
  <text x="18" y="148" font-size="11.5" font-weight="700" fill="#334155">Contact &amp; Location (Optional)</text>
  <rect x="18" y="158" width="242" height="32" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="28" y="179" font-size="11.5" fill="#475569">Website (if you have one)</text>
  <rect x="18" y="198" width="242" height="32" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="28" y="219" font-size="11.5" fill="#475569">Phone number (+63...)</text>
  <rect x="18" y="238" width="242" height="32" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="28" y="259" font-size="11.5" fill="#475569">Business email address</text>
  <rect x="18" y="278" width="242" height="40" rx="6" fill="#f0f2f5" stroke="#cbd5e1"/>
  <text x="28" y="302" font-size="11.5" font-weight="600" fill="#050505">Hours: Open at selected hours</text>
  <rect x="18" y="348" width="242" height="36" rx="8" fill="#1877f2"/>
  <text x="139" y="371" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Next</text>
  <!-- Red Highlights -->
  <rect x="14" y="154" width="250" height="168" rx="8" fill="#ef2323" fill-opacity="0.10" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="14" y="344" width="250" height="44" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="330" y1="366" x2="270" y2="366" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
            preview_name="Sunrise Bakery PH",
            preview_cat="Bakery",
        ),
    ),
    (
        "04_profile_cover_photo.svg",
        "Add Profile & Cover Photo",
        fb_create_split(
            "Customize your Page",
            '''
  <rect x="18" y="150" width="242" height="44" rx="8" fill="#e7f3ff" stroke="#1877f2"/>
  <text x="139" y="177" font-size="12.5" font-weight="700" fill="#1877f2" text-anchor="middle">+ Add profile picture</text>
  <rect x="18" y="206" width="242" height="44" rx="8" fill="#e7f3ff" stroke="#1877f2"/>
  <text x="139" y="233" font-size="12.5" font-weight="700" fill="#1877f2" text-anchor="middle">+ Add cover photo</text>
  <rect x="18" y="266" width="242" height="40" rx="8" fill="#f0f2f5" stroke="#cbd5e1"/>
  <text x="139" y="291" font-size="12.5" font-weight="600" fill="#050505" text-anchor="middle">Add Action Button</text>
  <rect x="18" y="348" width="242" height="36" rx="8" fill="#1877f2"/>
  <text x="139" y="371" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Next</text>
  <!-- Red Highlights -->
  <rect x="14" y="146" width="250" height="108" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="318" y="126" width="444" height="128" rx="8" fill="none" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="334" y="208" width="76" height="76" rx="38" fill="none" stroke="#ef2323" stroke-width="3"/>
  <line x1="296" y1="196" x2="268" y2="196" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
            preview_name="Sunrise Bakery PH",
            preview_cat="Bakery",
        ),
    ),
    (
        "05_action_button.svg",
        "Set Up Action Button",
        '''
  <!-- Modal: Add Action Button -->
  <rect x="190" y="96" width="420" height="316" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <text x="216" y="130" font-size="16" font-weight="700" fill="#050505">Choose an action button</text>
  <rect x="216" y="148" width="368" height="40" rx="8" fill="#e7f3ff" stroke="#1877f2" stroke-width="1.5"/>
  <text x="234" y="173" font-size="13" font-weight="700" fill="#050505">Send message (Messenger)</text>
  <rect x="216" y="196" width="368" height="38" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="234" y="220" font-size="13" fill="#334155">Send WhatsApp message</text>
  <rect x="216" y="242" width="368" height="38" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="234" y="266" font-size="13" fill="#334155">Call now / View shop / Visit website</text>
  <text x="454" y="384" font-size="13" font-weight="600" fill="#65676b">Back</text>
  <rect x="504" y="362" width="80" height="34" rx="8" fill="#1877f2"/>
  <text x="544" y="384" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">Save</text>
  <!-- Red Highlights -->
  <rect x="208" y="104" width="224" height="36" rx="8" fill="none" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="212" y="144" width="376" height="48" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="500" y="358" width="88" height="42" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="140" y1="168" x2="204" y2="168" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="646" y1="379" x2="594" y2="379" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "06_invite_friends.svg",
        "Invite Friends & Click Done",
        fb_create_split(
            "Build your audience",
            '''
  <text x="18" y="152" font-size="12" fill="#475569">Invite personal friends to like your new Page:</text>
  <rect x="18" y="168" width="242" height="40" rx="8" fill="#e7f3ff" stroke="#1877f2"/>
  <text x="139" y="193" font-size="13" font-weight="700" fill="#1877f2" text-anchor="middle">Invite friends</text>
  <rect x="18" y="224" width="242" height="46" rx="8" fill="#f0f2f5" stroke="#cbd5e1"/>
  <text x="30" y="251" font-size="12" font-weight="600" fill="#050505">Page notifications on profile: ON</text>
  <rect x="18" y="348" width="242" height="36" rx="8" fill="#1877f2"/>
  <text x="139" y="371" font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">Done</text>
  <!-- Red Highlights -->
  <rect x="14" y="164" width="250" height="48" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="14" y="344" width="250" height="44" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="330" y1="188" x2="270" y2="188" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="330" y1="366" x2="270" y2="366" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
            preview_name="Sunrise Bakery PH",
            preview_cat="Bakery",
        ),
    ),
    (
        "07_switch_profile_page.svg",
        "Switch Between Profile & Page",
        '''
  <!-- Page Header Background -->
  <rect x="110" y="94" width="420" height="290" rx="12" fill="#ffffff" stroke="#dce0e6"/>
  <text x="134" y="130" font-size="16" font-weight="700" fill="#050505">Using Facebook as your Page</text>
  <text x="134" y="156" font-size="12.5" fill="#475569">Click your top-right avatar anytime to switch</text>
  <text x="134" y="176" font-size="12.5" fill="#475569">between your Personal Profile and your Page.</text>
  <!-- Account Switcher Dropdown -->
  <rect x="520" y="88" width="260" height="236" rx="12" fill="#ffffff" stroke="#cbd5e1" filter="url(#shadow)"/>
  <rect x="534" y="102" width="232" height="50" rx="8" fill="#f0f2f5"/>
  <circle cx="560" cy="127" r="16" fill="#1877f2"/>
  <text x="586" y="124" font-size="13" font-weight="700" fill="#050505">Sunrise Bakery PH</text>
  <text x="586" y="140" font-size="11" fill="#16a34a">Active Page</text>
  <rect x="534" y="162" width="232" height="44" rx="8" fill="#e7f3ff" stroke="#1877f2"/>
  <text x="550" y="189" font-size="12.5" font-weight="700" fill="#1877f2">See all profiles &#8596;</text>
  <text x="546" y="234" font-size="12.5" fill="#334155">Settings &amp; privacy</text>
  <text x="546" y="262" font-size="12.5" fill="#334155">Meta Business Suite</text>
  <text x="546" y="290" font-size="12.5" fill="#334155">Log out</text>
  <!-- Red Highlights -->
  <rect x="530" y="98" width="240" height="58" rx="10" fill="none" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="748" y="42" width="36" height="36" rx="18" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <rect x="530" y="158" width="240" height="52" rx="8" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="464" y1="184" x2="522" y2="184" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
''',
    ),
    (
        "08_first_post_security.svg",
        "Publish Post & Manage Access",
        '''
  <!-- Live Page View -->
  <rect x="70" y="92" width="660" height="314" rx="12" fill="#ffffff" stroke="#dce0e6" filter="url(#shadow)"/>
  <rect x="70" y="92" width="660" height="92" rx="12" fill="#dbeafe"/>
  <circle cx="128" cy="184" r="36" fill="#ffffff" stroke="#dce0e6" stroke-width="3"/>
  <circle cx="128" cy="184" r="30" fill="#1877f2"/>
  <text x="128" y="191" font-size="20" font-weight="800" fill="#ffffff" text-anchor="middle">S</text>
  <text x="178" y="206" font-size="18" font-weight="700" fill="#050505">Sunrise Bakery PH</text>
  <rect x="520" y="192" width="118" height="30" rx="6" fill="#1877f2"/>
  <text x="579" y="211" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">Professional dashboard</text>
  <rect x="646" y="192" width="66" height="30" rx="6" fill="#e4e6eb"/>
  <text x="679" y="211" font-size="12" font-weight="700" fill="#050505" text-anchor="middle">&#8943; Edit</text>
  <!-- Post Composer Box -->
  <rect x="100" y="252" width="600" height="62" rx="10" fill="#f0f2f5" stroke="#dce0e6"/>
  <text x="124" y="288" font-size="13.5" fill="#65676b">What's on your mind? Write your welcome post here...</text>
  <!-- Security Reminder Strip -->
  <rect x="100" y="330" width="600" height="44" rx="8" fill="#dcfce7" stroke="#86efac"/>
  <text x="120" y="357" font-size="12.5" font-weight="700" fill="#166534">Tip: Open Professional dashboard &#8594; Page access to add a backup Admin &amp; turn on 2FA.</text>
  <!-- Red Highlights -->
  <rect x="172" y="182" width="184" height="34" rx="6" fill="none" stroke="#ef2323" stroke-width="2.5"/>
  <rect x="96" y="248" width="608" height="70" rx="10" fill="#ef2323" fill-opacity="0.10" stroke="#ef2323" stroke-width="3"/>
  <rect x="516" y="188" width="126" height="38" rx="6" fill="#ef2323" fill-opacity="0.14" stroke="#ef2323" stroke-width="3"/>
  <line x1="458" y1="207" x2="508" y2="207" stroke="#ef2323" stroke-width="3.5" marker-end="url(#arrow)"/>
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
    print(f"Generated {len(DIAGRAMS)} 2026 Facebook Page SVG diagrams -> {OUT_DIR}")


if __name__ == "__main__":
    main()
