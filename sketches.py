"""Hand-drawn "how it works" sketches for the service page heroes (used by build.py).

Each sketch shows 3 steps (card -> card -> card) with handwritten notes in Caveat.
Icons are drawn around (0, 0) and placed in the centre of each card.
"""
from html import escape

INK = "#1A1A1A"
CREAM = "#FFFFEB"

I = {
    # chat / people
    "question": f'<path d="M-9 -12 c0-10 18-10 18 0 c0 7 -9 7 -9 14"/><circle cx="0" cy="12" r="1.8" fill="{INK}"/>',
    "robot": (f'<rect x="-22" y="-14" width="44" height="34" rx="10" fill="{CREAM}"/>'
              f'<circle cx="-9" cy="1" r="3.5" fill="{INK}" stroke="none"/><circle cx="9" cy="1" r="3.5" fill="{INK}" stroke="none"/>'
              '<path d="M-7 11 q7 5 14 0"/><path d="M0 -14 v-8"/><circle cx="0" cy="-25" r="3"/>'),
    "calendar": (f'<rect x="-24" y="-20" width="48" height="42" rx="6" fill="{CREAM}"/>'
                 '<path d="M-24 -8 h48 M-12 -26 v10 M12 -26 v10"/><path d="M-10 6 l7 7 l14 -15"/>'),
    "chat": (f'<path d="M-24 -20 h48 a8 8 0 0 1 8 8 v20 a8 8 0 0 1 -8 8 h-34 l-10 10 v-10 h-4 a8 8 0 0 1 -8 -8 v-20 a8 8 0 0 1 8 -8z" fill="{CREAM}"/>'
             f'<circle cx="-12" cy="-2" r="2" fill="{INK}"/><circle cx="0" cy="-2" r="2" fill="{INK}"/><circle cx="12" cy="-2" r="2" fill="{INK}"/>'),
    "gear": (f'<circle cx="0" cy="0" r="14" fill="{CREAM}"/>'
             '<path d="M0 -22 v6 M0 16 v6 M-22 0 h6 M16 0 h6 M-15.5 -15.5 l4 4 M11.5 11.5 l4 4 M15.5 -15.5 l-4 4 M-11.5 11.5 l-4 4"/>'
             f'<path d="M2 -9 l-7 10 h6 l-3 9 l8 -11 h-6z" fill="{INK}" stroke-width="1.4"/>'),
    "receipt": (f'<path d="M-18 -24 h36 v48 l-6 -4 l-6 4 l-6 -4 l-6 4 l-6 -4 l-6 4z" fill="{CREAM}"/>'
                '<path d="M-10 -14 h20 M-10 -6 h14"/><path d="M-8 6 l6 6 l12 -12"/>'),
    "person": (f'<circle cx="-6" cy="-10" r="9" fill="{CREAM}"/><path d="M-24 22 c0 -14 8 -20 18 -20 s18 6 18 20z" fill="{CREAM}"/>'
               '<path d="M14 -4 l6 6 l12 -12"/>'),
    # search / growth
    "search": (f'<rect x="-34" y="-11" width="50" height="22" rx="11" fill="{CREAM}"/><path d="M-24 0 h22"/>'
               '<circle cx="23" cy="-4" r="9"/><path d="M29 3 l7 8"/>'),
    "rank": (f'<path d="M-28 22 h56"/><rect x="-24" y="8" width="12" height="14" fill="{CREAM}"/>'
             f'<rect x="-6" y="-2" width="12" height="24" fill="{CREAM}"/><rect x="12" y="-10" width="12" height="32" fill="{INK}"/>'
             '<path d="M-26 -6 l16 -12 l10 5 l16 -14"/><path d="M8 -28 h8 v8"/>'),
    "phone_ring": (f'<rect x="-14" y="-24" width="28" height="48" rx="6" fill="{CREAM}"/><path d="M-4 -18 h8"/><circle cx="0" cy="17" r="2"/>'
                   '<path d="M20 -8 q6 8 0 16 M27 -13 q10 13 0 26 M-20 -8 q-6 8 0 16 M-27 -13 q-10 13 0 26"/>'),
    "pin": f'<path d="M0 26 c-12 -14 -18 -22 -18 -30 a18 18 0 0 1 36 0 c0 8 -6 16 -18 30z" fill="{CREAM}"/><circle cx="0" cy="-4" r="6"/>',
    "map": (f'<path d="M-30 -18 l18 -6 l22 6 l20 -6 v40 l-20 6 l-22 -6 l-18 6z" fill="{CREAM}"/><path d="M-12 -24 v40 M10 -18 v40"/>'
            f'<path d="M20 -4 c-4 -5 -6 -8 -6 -11 a6 6 0 0 1 12 0 c0 3 -2 6 -6 11z" fill="{INK}"/>'),
    "store": (f'<path d="M-26 -6 v28 h52 v-28" fill="{CREAM}"/>'
              f'<path d="M-30 -6 l6 -18 h48 l6 18 q-7 8 -15 0 q-8 8 -15 0 q-8 8 -15 0 q-8 8 -15 0z" fill="{CREAM}"/>'
              '<rect x="-8" y="6" width="16" height="16"/>'),
    "trend": '<path d="M-28 22 h56 M-28 22 v-46"/><path d="M-22 12 l12 -10 l10 6 l20 -20"/><path d="M12 -12 h8 v8"/>',
    # ads / leads
    "megaphone": (f'<path d="M-26 -8 v14 h10 l26 14 v-42 l-26 14z" fill="{CREAM}"/><path d="M-14 6 l4 16 h8 l-3 -13"/>'
                  '<path d="M18 -8 q5 6 0 12 M24 -14 q10 12 0 24"/>'),
    "funnel": (f'<path d="M-28 -18 h56 l-20 22 v16 l-16 8 v-24z" fill="{CREAM}"/>'
               f'<circle cx="-12" cy="-28" r="3" fill="{INK}"/><circle cx="0" cy="-30" r="3" fill="{INK}"/><circle cx="12" cy="-27" r="3" fill="{INK}"/>'),
    # shop
    "phone_grid": (f'<rect x="-16" y="-26" width="32" height="52" rx="6" fill="{CREAM}"/>'
                   '<rect x="-10" y="-18" width="9" height="9"/><rect x="1" y="-18" width="9" height="9"/>'
                   '<rect x="-10" y="-5" width="9" height="9"/><rect x="1" y="-5" width="9" height="9"/><path d="M-4 17 h8"/>'),
    "cart": (f'<rect x="-6" y="-16" width="14" height="12" fill="{CREAM}"/><path d="M-30 -20 h8 l8 28 h28 l6 -20 h-38"/>'
             '<circle cx="-8" cy="18" r="4"/><circle cx="12" cy="18" r="4"/>'),
    "parcel": f'<path d="M-24 -10 l24 -12 l24 12 v26 l-24 12 l-24 -12z" fill="{CREAM}"/><path d="M-24 -10 l24 12 l24 -12 M0 2 v26"/>',
    # design / build
    "wireframe": (f'<rect x="-30" y="-22" width="60" height="44" rx="4" fill="{CREAM}" stroke-dasharray="4 5"/>'
                  '<path d="M-22 -12 h20 M-22 -4 h30"/><rect x="-22" y="4" width="18" height="11"/><rect x="2" y="4" width="20" height="11"/>'),
    "palette": (f'<path d="M2 -24 c-18 0 -30 12 -30 26 c0 14 12 22 24 22 c6 0 6 -6 3 -9 c-3 -4 0 -8 5 -8 h8 c10 0 16 -6 16 -14 c0 -10 -12 -17 -26 -17z" fill="{CREAM}"/>'
                f'<circle cx="-14" cy="-3" r="3.5" fill="{INK}" stroke="none"/><circle cx="-4" cy="-14" r="3.5" fill="#E8A0A0" stroke="none"/>'
                '<circle cx="10" cy="-14" r="3.5" fill="#CFE8D5"/>'),
    "screen_check": (f'<rect x="-28" y="-22" width="56" height="36" rx="4" fill="{CREAM}"/><path d="M-8 22 h16 M0 14 v8"/>'
                     '<path d="M-10 -5 l7 7 l14 -14"/>'),
    "notebook": (f'<rect x="-22" y="-24" width="44" height="48" rx="4" fill="{CREAM}"/><path d="M-22 -14 h-5 M-22 -2 h-5 M-22 10 h-5"/>'
                 '<path d="M-12 -12 h24 M-12 -2 h18"/><path d="M-12 12 l8 -6 l6 6 l10 -8"/>'),
    "code": f'<rect x="-30" y="-22" width="60" height="44" rx="6" fill="{CREAM}"/><path d="M-12 -8 l-10 8 l10 8 M12 -8 l10 8 l-10 8 M4 -12 l-8 24"/>',
    "phone_star": (f'<rect x="-16" y="-26" width="32" height="52" rx="6" fill="{CREAM}"/><path d="M-4 -20 h8"/>'
                   f'<path d="M0 -10 l3.5 7 l7.5 1 l-5.5 5 l1.5 7.5 l-7 -3.5 l-7 3.5 l1.5 -7.5 l-5.5 -5 l7.5 -1z" fill="{INK}" stroke-width="1.2"/>'),
    "wp_logo": (f'<circle cx="0" cy="0" r="25" fill="{CREAM}"/><path d="M-16 -9 l7 19 l9 -17 l9 17 l7 -19"/>'),
    "edit_screen": (f'<rect x="-28" y="-22" width="56" height="36" rx="4" fill="{CREAM}"/><path d="M-8 22 h16 M0 14 v8"/>'
                    f'<path d="M-12 7 l15 -15 l5 5 l-15 15 h-5z" fill="{CREAM}" stroke-width="1.8"/><path d="M8 -4 h10 M10 2 h8"/>'),
    # writing
    "bulb": (f'<path d="M0 -26 c-12 0 -20 8 -20 18 c0 8 6 12 8 18 h24 c2 -6 8 -10 8 -18 c0 -10 -8 -18 -20 -18z" fill="{CREAM}"/>'
             '<path d="M-8 16 h16 M-6 22 h12"/><path d="M-26 -28 l5 5 M26 -28 l-5 5 M0 -34 v5"/>'),
    "doc_pen": (f'<path d="M-24 -26 h30 l10 10 v42 h-40z" fill="{CREAM}"/><path d="M6 -26 v10 h10"/>'
                '<path d="M-16 -8 h22 M-16 0 h22 M-16 8 h14"/>'
                f'<path d="M14 20 l14 -22 l6 4 l-14 22 l-7 3z" fill="{CREAM}" stroke-width="1.8"/>'),
    # care
    "shield": f'<path d="M0 -26 l22 8 v12 c0 16 -10 26 -22 32 c-12 -6 -22 -16 -22 -32 v-12z" fill="{CREAM}"/><path d="M-9 0 l6 6 l12 -12"/>',
    "refresh": '<path d="M18 -8 a20 20 0 0 0 -36 -4 M-18 8 a20 20 0 0 0 36 4"/><path d="M-20 -24 v12 h12 M20 24 v-12 h-12"/>',
    "pulse": f'<rect x="-30" y="-22" width="60" height="44" rx="6" fill="{CREAM}"/><path d="M-24 2 h10 l5 -12 l8 22 l6 -16 l4 6 h15"/>',
}

# slug -> three (icon, [line 1, line 2]) steps
SKETCHES = {
    "ecommerce-website-development": [("phone_grid", ["shopper finds", "your product"]), ("cart", ["smooth", "checkout"]), ("parcel", ["order paid,", "ready to ship"])],
    "seo": [("search", ["someone searches", "on Google"]), ("rank", ["your page", "climbs up"]), ("phone_ring", ["they visit", "and call you"])],
    "local-seo": [("pin", ['"near me"', "search"]), ("map", ["you show up", "on the map"]), ("store", ["they walk in", "or call"])],
    "ui-design": [("wireframe", ["rough idea", "& wireframe"]), ("palette", ["polished", "design"]), ("screen_check", ["ready for", "developers"])],
    "ai-chatbots": [("question", ["customer asks", "at 2 am"]), ("robot", ["bot answers", "& qualifies"]), ("calendar", ["appointment", "booked"])],
    "whatsapp-automation": [("chat", ["customer", "messages you"]), ("gear", ["instant reply", "& follow-up"]), ("receipt", ["order or", "booking done"])],
    "lead-generation": [("megaphone", ["ads reach the", "right people"]), ("funnel", ["leads get", "filtered"]), ("person", ["warm leads", "for your team"])],
    "wordpress-website-design": [("wireframe", ["pages planned", "& designed"]), ("wp_logo", ["clean, fast", "WordPress"]), ("edit_screen", ["you edit it", "yourself"])],
    "app-development": [("notebook", ["your idea", "& plan"]), ("code", ["design", "& build"]), ("phone_star", ["live on", "the stores"])],
    "content-writing": [("bulb", ["topic", "research"]), ("doc_pen", ["written for", "your readers"]), ("trend", ["more visitors", "& enquiries"])],
    "website-maintenance": [("shield", ["backups", "& security"]), ("refresh", ["updates", "& fixes"]), ("pulse", ["site stays", "fast & live"])],
}

# card frames: (x, y, w, h, fill) and where each note goes
CARDS = [(24, 22, 104, 74, "#F5F4E6"), (204, 108, 92, 74, "#F0D7FF"), (24, 204, 104, 74, "#CFE8D5")]
NOTES = [(148, 34), (308, 140), (146, 264)]
ARROWS = ('<path d="M138 60 c34 0 60 12 78 40"/><path d="M207 94 l9 7 l3 -11"/>'
          '<path d="M238 192 c-18 30 -50 44 -96 48"/><path d="M152 232 l-10 8 l11 5"/>')


def sketch(slug):
    steps = SKETCHES.get(slug)
    if not steps:
        return ""
    cards = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}"/>'
        f'<g transform="translate({x + w // 2} {y + h // 2})">{I[icon]}</g>'
        for (x, y, w, h, fill), (icon, _) in zip(CARDS, steps))
    notes = "".join(
        f'<text x="{x}" y="{y}">{escape(a)}</text><text x="{x}" y="{y + 21}">{escape(b)}</text>'
        for (x, y), (_, (a, b)) in zip(NOTES, steps))
    label = "How it works: " + ", then ".join(" ".join(t) for _, t in steps).replace("&", "and")
    return (f'<svg class="sp-sketch" viewBox="0 0 400 300" fill="none" stroke="{INK}" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="{escape(label)}">'
            '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="3"/>'
            '<feDisplacementMap in="SourceGraphic" scale="2.6"/></filter>'
            f'<g filter="url(#rough)">{cards}{ARROWS}</g>'
            f'<g class="sp-sketch-notes" fill="{INK}" stroke="none">{notes}</g></svg>')
