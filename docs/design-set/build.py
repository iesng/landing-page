#!/usr/bin/env python3
"""IES NG Designset – Generator.

Erzeugt alle Icons (regular/bold/badge), Hero-Visuals, Spot-Illustrationen,
einen SVG-Sprite und eine Vorschauseite aus einer einzigen Quelle, damit Raster,
Strich und Farben konsistent bleiben.

Regeln (design/cd-bund.md, Icon-Set IES NG v0.2):
- 24 x 24 px, Live-Area 4–20 px, linienartig, eher eckig, einfarbig, flat
- Strich 0.75 (regular, Darstellung ab 32 px) bzw. 1.5 (bold, Darstellung 16–24 px)
- Farbe über currentColor; kein Bundesrot, kein Schweizerkreuz, kein Wappen
- Namensschema ies-<begriff>, kebab-case, ohne Umlaute
"""
import math
import os
import shutil

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- Tokens
BLUE = "#0090DA"       # BABS-Blau: Flächen, Icons, grosse Schrift
BLUE_TEXT = "#006FA8"  # (A) AA-konformer Text
DARK = "#2f4356"       # Secondary-600
LIGHT = "#F0F4F7"      # Secondary-50
TINT = "#DCEFF9"       # BABS-Tint
LINE = "#D5DCE4"       # Linien
MUTED = "#828e9a"      # Secondary-300
GOLIVE = "#CD3E47"     # nur Go-Live


def star(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}"/>'


F = 'fill="currentColor" stroke="none"'  # gefüllte Detailformen

# ---------------------------------------------------------------- Icons
# Jedes Icon: (Kategorie, Titel DE, SVG-Inhalt im 24er-Raster)
ICONS = {
    # --- Hero / Kernthemen
    "ies-ereignisbewaeltigung": ("hero", "Ereignisbewältigung",
        '<path d="M7.5 17v-5a4.5 4.5 0 0 1 9 0v5"/><path d="M5 17h14v3H5z"/>'
        '<path d="M12 4v1.5M5.5 7.5l1.2 1M18.5 7.5l-1.2 1"/><path d="M12 10v4"/>'),
    "ies-mobile-app": ("hero", "Mobile App",
        '<path d="M7 4h10v16H7z"/><path d="M7 7h10M7 17h10"/>'),
    "ies-heilmittelplattform": ("hero", "Heilmittelplattform",
        '<g transform="rotate(-45 12 12)"><rect x="8.5" y="4" width="7" height="16" rx="3.5"/>'
        '<path d="M8.5 12h7"/></g>'),

    # --- Stufen (Pyramide, aktive Ebene gefüllt)
    "ies-stufe-strategisch": ("stufen", "Strategische Ebene",
        f'<path d="M12 4l8 15H4z"/><path d="M9.33 9h5.34M6.67 14h10.66"/><path {F} d="M12 4l2.67 5H9.33z"/>'),
    "ies-stufe-taktisch": ("stufen", "Taktische Ebene",
        f'<path d="M12 4l8 15H4z"/><path d="M9.33 9h5.34M6.67 14h10.66"/><path {F} d="M9.33 9h5.34l2.66 5H6.67z"/>'),
    "ies-stufe-operativ": ("stufen", "Operative Ebene",
        f'<path d="M12 4l8 15H4z"/><path d="M9.33 9h5.34M6.67 14h10.66"/><path {F} d="M6.67 14h10.66L20 19H4z"/>'),

    # --- Domänen
    "ies-praeklinik": ("domaenen", "Präklinik",
        '<path d="M4 16.5V7.5h10v9"/><path d="M14 10h3.5l2.5 3v3.5"/>'
        '<path d="M4 16.5h2M9 16.5h6M18 16.5h2"/><circle cx="7.5" cy="16.5" r="1.5"/>'
        '<circle cx="16.5" cy="16.5" r="1.5"/><path d="M9 10v4M7 12h4"/>'),
    "ies-klinik": ("domaenen", "Klinik",
        '<path d="M4 20h16"/><path d="M6 20V7h12v13"/><path d="M12 9v4M10 11h4"/>'
        '<path d="M10.5 20v-3.5h3V20"/><path d="M9 4h6v3H9z"/>'),
    "ies-polizei-stab": ("domaenen", "Polizei / Stab / Dritte",
        '<path d="M12 4l7 2.5v5c0 4.5-3 7.5-7 8.5-4-1-7-4-7-8.5v-5z"/>'
        + star(12, 11.6, 3.4, 1.45).replace("<polygon", f"<polygon {F}")),
    "ies-armee": ("domaenen", "Armee",
        '<path d="M5.5 5l6.5 4 6.5-4M5.5 10.5l6.5 4 6.5-4M5.5 16l6.5 4 6.5-4"/>'),

    # --- Gefässe Stakeholder-Engagement
    "ies-po-workshop": ("gefaesse", "PO-Workshop (online)",
        '<path d="M4 5h16v11H4z"/><path d="M12 16v4M8.5 20h7"/>'
        '<circle cx="12" cy="9" r="1.75"/><path d="M8.75 14a3.25 2.75 0 0 1 6.5 0"/>'),
    "ies-fachtesting": ("gefaesse", "Fachtesting (vor Ort)",
        '<path d="M6 6h12v14H6z"/><path d="M9.5 4h5v3.5h-5z"/><path d="M9 13.5l2 2 4-4"/>'),
    "ies-prozess-review": ("gefaesse", "Prozess-Review",
        '<path d="M18.5 10A6.75 6.75 0 0 0 5.6 9.5"/><path d="M18.5 5.5v4.5H14"/>'
        '<path d="M5.5 14a6.75 6.75 0 0 0 12.9.5"/><path d="M5.5 18.5V14H10"/>'),

    # --- Legitimationskette
    "ies-kanton": ("legitimation", "Kanton",
        '<path d="M4 7.5l5-2.5 6 2.5 5-2.5v11.5l-5 2.5-6-2.5-5 2.5z"/><path d="M9 5v11.5M15 7.5V19"/>'),
    "ies-fachvertretung": ("legitimation", "Fachvertreter:innen",
        '<circle cx="10" cy="9" r="3"/><path d="M4 20a6 5.5 0 0 1 12 0"/>'
        '<path d="M14.5 4H20v4.5h-2.5L16 10V8.5h-1.5z"/>'),
    "ies-fachverantwortung": ("legitimation", "Fachverantwortliche",
        '<circle cx="10" cy="9" r="3"/><path d="M4 20a6 5.5 0 0 1 12 0"/>'
        '<path d="M14.5 7l2 2 3.5-3.5"/>'),

    # --- App
    "ies-app-operativ": ("app", "Operative App",
        '<path d="M7 4h10v16H7z"/><path d="M11 18h2"/>'
        '<path d="M8.5 11h1.5l1-2 2 4 1-2h1.5"/>'),
    "ies-app-training": ("app", "Trainings-App",
        '<path d="M7 4h10v16H7z"/><path d="M11 18h2"/>'
        '<path d="M12 9.5v5M12 9.5C11 8.75 9.75 8.5 9 8.5v5c.75 0 2 .25 3 1 1-.75 2.25-1 3-1v-5c-.75 0-2 .25-3 1z"/>'),

    # --- Roadmap-Linien
    "ies-patientenweg": ("roadmap", "Patientenweg",
        '<circle cx="6" cy="6" r="2"/><circle cx="18" cy="18" r="2"/>'
        '<path d="M8 6h7.5a3 3 0 0 1 0 6h-7a3 3 0 0 0 0 6H16"/>'),

    # --- Ereignisphasen P0–P6
    "ies-phase-vorbereitung": ("phasen", "P0 Vorbereitung",
        '<path d="M4.5 5.5h3v3h-3zM4.5 10.5h3v3h-3zM4.5 15.5h3v3h-3z"/><path d="M10 7h10M10 12h10M10 17h7"/>'),
    "ies-phase-alarmierung": ("phasen", "P1 Alarmierung",
        '<path d="M6.5 16v-5a5.5 5.5 0 0 1 11 0v5l1.5 2h-14z"/><path d="M10 20.5h4"/><path d="M12 4v1.5"/>'),
    "ies-phase-schadenplatz": ("phasen", "P2 Schadenplatz",
        '<path d="M12 20s-6-5.2-6-10a6 6 0 0 1 12 0c0 4.8-6 10-6 10z"/><path d="M12 7.5v5M9.5 10h5"/>'),
    "ies-phase-transport": ("phasen", "P3 Transport und Zuweisung",
        '<path d="M4 16.5V7.5h10v9"/><path d="M14 10h3.5l2.5 3v3.5"/>'
        '<path d="M4 16.5h2M9 16.5h6M18 16.5h2"/><circle cx="7.5" cy="16.5" r="1.5"/>'
        '<circle cx="16.5" cy="16.5" r="1.5"/><path d="M7 12h4.5M9.5 10l2 2-2 2"/>'),
    "ies-phase-klinik": ("phasen", "P4 Klinische Aufnahme",
        '<path d="M4 7v13M20 13.5V20M4 16.5h16"/><path d="M6 11.5h4v2.5H6z"/><path d="M11.5 14v-2h6.5a2 2 0 0 1 2 2"/>'),
    "ies-phase-verlegung": ("phasen", "P5 Verlegung und Repatriierung",
        '<path d="M4 9h14M14.5 5.5L18 9l-3.5 3.5"/><path d="M20 15H6M9.5 11.5L6 15l3.5 3.5"/>'),
    "ies-phase-nachbereitung": ("phasen", "P6 Nachbereitung",
        '<path d="M4 5h16v4H4z"/><path d="M5.5 9v11h13V9"/><path d="M10 12.5h4"/>'),

    # --- Themenfelder (6, gemäss Präsentationen)
    "ies-einsatzleitung": ("themenfelder", "Einsatzleitung",
        '<path d="M4 5h16v11H4z"/><path d="M12 16v4M8 20h8"/><path d="M7 13l3-3 3 2 4-4"/><path d="M14.5 8H17v2.5"/>'),
    "ies-snz": ("themenfelder", "Sanitätsnotrufzentrale (SNZ)",
        '<path d="M5 14v-2a7 7 0 0 1 14 0v2"/><path d="M4 13h3v5H4zM17 13h3v5h-3z"/><path d="M18.5 18a2 2 0 0 1-2 2H13"/>'),
    "ies-notfallstation": ("themenfelder", "Notfallstationen",
        '<path d="M4 9l2-4h12l2 4z"/><path d="M6 9v11M18 9v11M4 20h16"/>'
        '<path d="M10 20v-3.5h4V20"/><path d="M12 10v3M10.5 11.5h3"/>'),
    "ies-spezialbereiche": ("themenfelder", "Spezialbereiche",
        f'<path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4z"/><path {F} d="M13 13h7v7h-7z"/>'),
    "ies-polizei-stab-dritte": ("themenfelder", "Polizei / Stab / Dritte",
        '<path d="M8.5 4L13 5.5v3c0 2.6-1.8 4.4-4.5 5-2.7-.6-4.5-2.4-4.5-5v-3z"/>'
        '<circle cx="16.5" cy="13" r="2"/><path d="M13 20a3.5 3.5 0 0 1 7 0"/><path d="M4 20a3.5 3.5 0 0 1 7 0"/>'),
    "ies-nachbereitung": ("themenfelder", "Archivierung / Statistik / Nachbereitung",
        '<path d="M4 5h16v4H4z"/><path d="M5.5 9v11h13V9"/><path d="M9 17v-2.5M12 17v-5M15 17v-3.5"/>'),

    # --- Fachbereiche (12, gemäss Fachbereichsliste)
    "ies-luftrettung": ("fachbereiche", "Luftrettung Koordination",
        '<path d="M4 5h16M12 5v3"/><path d="M7 8h7a5 5 0 0 1 5 5v1H9l-2-2z"/><path d="M14 8v4h5"/>'
        '<path d="M7 10H4M4 8v4"/><path d="M8.5 17.5h11M11 14v3.5M16.5 14v3.5"/>'),
    "ies-repatriierung": ("fachbereiche", "Koordination Verlegungen international (Repatriierung)",
        '<path d="M12 4c.8 0 1.2.8 1.2 2v4l6.3 3.5v1.8l-6.3-1.8v3.6l2 1.5V20l-3.2-.9-3.2.9v-1.4l2-1.5v-3.6l-6.3 1.8v-1.8L10.8 10V6c0-1.2.4-2 1.2-2z"/>'),
    "ies-datenmanagement": ("fachbereiche", "Datenmanagement",
        '<ellipse cx="12" cy="6.5" rx="7" ry="2.5"/><path d="M5 6.5v11c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-11"/>'
        '<path d="M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>'),
    "ies-schnittstelle": ("fachbereiche", "Technik / Umsystembetreiber",
        '<path d="M9 4v4M15 4v4"/><path d="M6.5 8h11v3a5.5 5.5 0 0 1-11 0z"/><path d="M12 16.5V20"/>'),
    "ies-bi": ("fachbereiche", "Businessanalyst / BI-Datennutzer",
        '<path d="M4 20h16"/><path d="M6 20v-5h3v5M10.5 20v-9h3v9M15 20V6h3v14"/>'),

    # --- Teilaufgaben (27)
    "ies-lage": ("teilaufgaben", "Lage",
        '<path d="M12 4l8 4-8 4-8-4z"/><path d="M4 12l8 4 8-4"/><path d="M4 16l8 4 8-4"/>'),
    "ies-taktik": ("teilaufgaben", "Taktik / Operationen",
        '<path d="M4.5 4.5l3 3M7.5 4.5l-3 3"/><circle cx="17" cy="17" r="2.5"/>'
        '<path d="M7 10c1 4 3.5 6.5 6.5 7"/><path d="M11.5 15.5l2 1.5-1.5 2"/>'),
    "ies-ressourcen": ("teilaufgaben", "Ressourcen",
        '<path d="M4 13h7v7H4zM13 13h7v7h-7zM8.5 5h7v7h-7z"/>'),
    "ies-praeklinische-behandlung": ("teilaufgaben", "Präklinische Behandlung",
        '<path d="M4 8h16v12H4z"/><path d="M9 8V5h6v3"/><path d="M12 11v6M9 14h6"/>'),
    "ies-koordination": ("teilaufgaben", "Koordination / Führungsunterstützung",
        '<circle cx="12" cy="6" r="2"/><circle cx="6" cy="17" r="2"/><circle cx="18" cy="17" r="2"/>'
        '<path d="M11 7.75L7 15.25M13 7.75l4 7.5M8 17h8"/>'),
    "ies-walk-in": ("teilaufgaben", "Koordination Walk-in",
        '<path d="M14 4h6v16"/><circle cx="8.5" cy="5.5" r="1.5"/>'
        '<path d="M8.5 8.5l-1 5 2.5 2.5V20M7.5 13.5L5.5 20M5 11l3-2.5 2.5 2 2 .5"/>'),
    "ies-schockraum": ("teilaufgaben", "Schockräume",
        '<path d="M4 4h16v16H4z"/><path d="M13.5 6.5L9 13h3.5L11 17.5l4.5-6.5H12z"/>'),
    "ies-kapazitaet": ("teilaufgaben", "Lage / Behandlungskapazität",
        '<path d="M4.5 16a7.5 7.5 0 0 1 15 0"/><path d="M12 16l3.5-4.5"/>'
        '<path d="M12 8.5V10M6.7 10.7l1 1M17.3 10.7l-1 1"/><path d="M4 19.5h16"/>'),
    "ies-verbrennung": ("teilaufgaben", "Verbrennung",
        '<path d="M12 20a6 6 0 0 0 6-6c0-4-3-6-3.5-10-2.5 1.5-4 4-4 6.5-1-.5-1.5-1.5-1.5-3C7 9 6 11.5 6 14a6 6 0 0 0 6 6z"/>'
        '<path d="M12 20a2.5 2.5 0 0 1-2.5-2.5c0-1.8 2.5-3.5 2.5-3.5s2.5 1.7 2.5 3.5A2.5 2.5 0 0 1 12 20z"/>'),
    "ies-op": ("teilaufgaben", "OP / Anästhesie",
        '<path d="M12 4v4"/><path d="M5 14h14a7 6 0 0 0-14 0z"/><path d="M8 17l-1 2.5M12 17v3M16 17l1 2.5"/>'),
    "ies-ips": ("teilaufgaben", "Intensiv (IPS)",
        '<path d="M12 4v7M12 9l-2.5 2M12 9l2.5 2"/>'
        '<path d="M9 8c-2.5 0-4 4-4 8.5 0 2 1 3 2.5 3S10 18 10 16.5V10a2 2 0 0 0-1-2z"/>'
        '<path d="M15 8c2.5 0 4 4 4 8.5 0 2-1 3-2.5 3S14 18 14 16.5V10a2 2 0 0 1 1-2z"/>'),
    "ies-koro": ("teilaufgaben", "Koro (Herzkatheterlabor)",
        '<path d="M12 19.5s-7.5-4.4-7.5-9.6A4 4 0 0 1 12 7.6a4 4 0 0 1 7.5 2.3c0 5.2-7.5 9.6-7.5 9.6z"/>'
        '<path d="M7.5 12.5h2.5l1.25-2 2 4 1.25-2h2"/>'),
    "ies-cbrn": ("teilaufgaben", "CBRN",
        '<path d="M10.40 9.23L8.00 5.07A8 8 0 0 1 16.00 5.07L13.60 9.23A3.2 3.2 0 0 0 10.40 9.23zM15.20 12.00L20.00 12.00A8 8 0 0 1 16.00 18.93L13.60 14.77A3.2 3.2 0 0 0 15.20 12.00zM10.40 14.77L8.00 18.93A8 8 0 0 1 4.00 12.00L8.80 12.00A3.2 3.2 0 0 0 10.40 14.77z"/>'
        f'<circle {F} cx="12" cy="12" r="1.5"/>'),
    "ies-betreuung": ("teilaufgaben", "Betreuung (Care)",
        '<path d="M12 11s-3.5-2.1-3.5-4.6A1.9 1.9 0 0 1 12 5.5a1.9 1.9 0 0 1 3.5.9c0 2.5-3.5 4.6-3.5 4.6z"/>'
        '<path d="M4 12.5l4 5h8l4-5"/><path d="M8 17.5V20M16 17.5V20"/>'),
    "ies-vermisstenmanagement": ("teilaufgaben", "Vermisstenmanagement",
        '<circle cx="9" cy="8" r="3"/><path d="M4 19.5a5.5 5 0 0 1 8-4.5"/>'
        '<circle cx="16" cy="14.5" r="2.75"/><path d="M18 16.5l2 2"/>'),
    "ies-streugut": ("teilaufgaben", "Streugut",
        '<path d="M4 8h10v12H4z"/><path d="M4 11.5h10"/><path d="M15.5 6H20v6h-4.5L14 9z"/>'),
    "ies-hotline": ("teilaufgaben", "Angehörigen-Hotline",
        '<path d="M4 5h16v11h-9l-4 4v-4H4z"/>'
        '<path d="M9.5 7.5H8v1.5c0 2.5 2 4.5 4.5 4.5H14v-1.5l-1.5-.6-.8.8a3.5 3.5 0 0 1-1.9-1.9l.8-.8z"/>'),
    "ies-bedarfsplanung": ("teilaufgaben", "Bedarfsplanung",
        '<path d="M4 4v16h16"/><path d="M7 15l3-3 3 2"/><path d="M13 14l5-6" stroke-dasharray="2 2"/>'),
    "ies-datenexport": ("teilaufgaben", "Datenexport",
        '<path d="M14 20H6V4h8l4 4v3"/><path d="M14 4v4h4"/><path d="M11 16h9M17 13l3 3-3 3"/>'),
    "ies-aar": ("teilaufgaben", "AAR (After Action Review)",
        '<path d="M4 5h11v8H8l-4 3z"/><path d="M17 9h3v8l-3-2.5h-6V13"/>'),
    "ies-archivierung": ("teilaufgaben", "Datenarchivierung / Aufbewahrung",
        '<path d="M4 5h16v4H4z"/><path d="M5.5 9v11h13V9"/><path d="M10 12.5h4"/>'),

    # --- Fachtesting-Ablauf
    "ies-vorbereiten": ("ablauf", "Vorbereiten",
        '<path d="M6 4h9l3 3v13H6z"/><path d="M15 4v3h3"/><path d="M9 11h6M9 14h6M9 17h4"/>'),
    "ies-testen": ("ablauf", "Testen",
        '<circle cx="10.5" cy="10.5" r="5.5"/><path d="M14.5 14.5L20 20"/>'),
    "ies-erfassen": ("ablauf", "Erfassen",
        '<path d="M15 4.5l4.5 4.5-10 10H5v-4.5z"/><path d="M12.5 7l4.5 4.5"/><path d="M13 20h7"/>'),
    "ies-empfehlen": ("ablauf", "Empfehlen (Abnahmeempfehlung)",
        '<circle cx="12" cy="9.5" r="5.5"/><path d="M8.75 14l-1.75 6 5-2 5 2-1.75-6"/><path d="M9.75 9.5l1.5 1.5 3-3"/>'),

    # --- Status Roadmap
    "ies-status-completed": ("status", "Abgeschlossen",
        '<circle cx="12" cy="12" r="8"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
    "ies-status-current": ("status", "Aktuell",
        f'<circle cx="12" cy="12" r="8"/><circle {F} cx="12" cy="12" r="3.5"/>'),
    "ies-status-future": ("status", "Geplant",
        '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>'),
    "ies-status-golive": ("status", "Go-Live",
        '<path d="M6 4v16"/><path d="M6 5h12l-2.5 3.5L18 12H6"/>'),

    # --- Status Einführung Kantone
    "ies-rollout-planning": ("rollout", "Planung",
        '<path d="M6 4h12v16H6z"/><path d="M9 8.5h6M9 12h6M9 15.5h3.5"/>'),
    "ies-rollout-pilot": ("rollout", "Pilot",
        '<path d="M9.5 4v6l-5 8.5V20h15v-1.5l-5-8.5V4"/><path d="M8 4h8M7 15h10"/>'),
    "ies-rollout-training": ("rollout", "Schulung",
        '<path d="M12 5l8 4-8 4-8-4z"/><path d="M7.5 10.75v4.25c2.5 2 6.5 2 9 0v-4.25"/><path d="M20 9v5"/>'),
    "ies-rollout-live": ("rollout", "In Betrieb",
        f'<circle {F} cx="12" cy="12" r="1.75"/><path d="M8.75 8.75a4.6 4.6 0 0 0 0 6.5M15.25 8.75a4.6 4.6 0 0 1 0 6.5"/>'
        '<path d="M6 6a8.5 8.5 0 0 0 0 12M18 6a8.5 8.5 0 0 1 0 12"/>'),

    # --- UI
    "ies-menu": ("ui", "Menü", '<path d="M4 7h16M4 12h16M4 17h16"/>'),
    "ies-close": ("ui", "Schliessen", '<path d="M6 6l12 12M18 6L6 18"/>'),
    "ies-chevron-down": ("ui", "Aufklappen", '<path d="M6 9l6 6 6-6"/>'),
    "ies-chevron-up": ("ui", "Zuklappen", '<path d="M6 15l6-6 6 6"/>'),
    "ies-chevron-right": ("ui", "Weiter", '<path d="M9 6l6 6-6 6"/>'),
    "ies-arrow-right": ("ui", "Pfeil rechts", '<path d="M4 12h15M13 6l6 6-6 6"/>'),
    "ies-external-link": ("ui", "Externer Link",
        '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v6H4V6h6"/>'),
    "ies-globe": ("ui", "Sprache",
        '<circle cx="12" cy="12" r="8"/><ellipse cx="12" cy="12" rx="3.5" ry="8"/><path d="M4 12h16M5.3 8h13.4M5.3 16h13.4"/>'),
    "ies-login": ("ui", "Login", '<path d="M14 4h6v16h-6"/><path d="M4 12h11M11 8l4 4-4 4"/>'),
    "ies-download": ("ui", "Download", '<path d="M12 4v11M7 10l5 5 5-5"/><path d="M4 16v4h16v-4"/>'),
    "ies-mail": ("ui", "E-Mail", '<path d="M4 6h16v12H4z"/><path d="M5 7l7 6 7-6"/>'),
    "ies-phone": ("ui", "Telefon",
        '<path d="M8.5 4H5v3.5C5 14.4 9.6 19 16.5 19H20v-3.5l-4-1.5-2 2a9.5 9.5 0 0 1-5-5l2-2z"/>'),
    "ies-calendar": ("ui", "Kalender",
        '<path d="M4 6h16v14H4z"/><path d="M4 10h16M8 4v4M16 4v4"/>'),
    "ies-info": ("ui", "Information",
        f'<circle cx="12" cy="12" r="8"/><path d="M12 11v5.5"/><rect {F} x="11.25" y="7.25" width="1.5" height="1.5"/>'),
    "ies-warning": ("ui", "Warnung",
        f'<path d="M12 4.5l8.5 15h-17z"/><path d="M12 10v4.5"/><rect {F} x="11.25" y="16" width="1.5" height="1.5"/>'),
    "ies-plus": ("ui", "Öffnen", '<path d="M12 5v14M5 12h14"/>'),
    "ies-minus": ("ui", "Schliessen (FAQ)", '<path d="M5 12h14"/>'),
    "ies-annahme": ("ui", "Annahme (A)",
        f'<circle cx="12" cy="12" r="8" stroke-dasharray="2.2 2"/>'
        '<path d="M9.75 9.75a2.25 2.25 0 1 1 3.4 1.95c-.7.4-1.15.9-1.15 1.6v.45"/>'
        f'<rect {F} x="11.25" y="15.5" width="1.5" height="1.5"/>'),
}

CATEGORY_TITLES = {
    "hero": "Kernthemen (Hero)", "stufen": "Stufen", "domaenen": "Domänen",
    "gefaesse": "Gefässe", "legitimation": "Legitimationskette", "app": "Mobile App",
    "roadmap": "Roadmap", "phasen": "Ereignisphasen P0–P6", "themenfelder": "Themenfelder", "fachbereiche": "Fachbereiche (nur neue Motive)", "teilaufgaben": "Teilaufgaben",
    "ablauf": "Ablauf Fachtesting", "status": "Status Roadmap", "rollout": "Status Einführung",
    "ui": "UI",
}


def icon_svg(name, body, stroke, title):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        f'fill="none" stroke="currentColor" stroke-width="{stroke}" stroke-linecap="square" '
        f'stroke-linejoin="miter" role="img" aria-label="{title}">'
        f'<title>{title}</title>{body}</svg>\n'
    )


def badge_svg(body, title, size=64):
    # Deck-Baustein: weisses Icon im blauen Kreis, Innenabstand 26 %
    inner = size * (1 - 2 * 0.26)
    s = inner / 24
    off = size * 0.26
    sw = 1.6 / s
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}" '
        f'role="img" aria-label="{title}"><title>{title}</title>'
        f'<circle cx="{size/2}" cy="{size/2}" r="{size/2}" fill="{BLUE}"/>'
        f'<g transform="translate({off:.2f} {off:.2f}) scale({s:.4f})" fill="none" stroke="#fff" color="#fff" '
        f'stroke-width="{sw:.3f}" stroke-linecap="square" stroke-linejoin="miter">{body}</g></svg>\n'
    )


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


# ---------------------------------------------------------------- Illustrationen
STYLE = f"""<style>
.bg{{fill:{LIGHT}}}.tint{{fill:{TINT}}}.blue{{fill:{BLUE}}}.dark{{fill:{DARK}}}.white{{fill:#fff}}.grey{{fill:{LINE}}}.navy{{fill:{DARK}}}
.st{{stroke:{DARK};stroke-width:2;stroke-linejoin:round;stroke-linecap:round;fill:none}}
.stb{{stroke:{BLUE};stroke-width:2;stroke-linecap:round;fill:none}}
.dash{{stroke:{BLUE};stroke-width:2;stroke-dasharray:2 6;stroke-linecap:round;fill:none}}
.topo{{stroke:{LINE};stroke-width:1.5;fill:none}}
.wst{{stroke:#fff;stroke-width:2;stroke-linecap:square;fill:none}}
.white.st{{fill:#fff}}
.route{{stroke:{TINT};fill:none;stroke-linecap:round}}
@media (prefers-color-scheme:dark){{
.bg{{fill:#1c2834}}.tint{{fill:#0b3a55}}.white{{fill:#263645}}.grey{{fill:#46596b}}.dark{{fill:{LIGHT}}}
.st{{stroke:{LIGHT}}}.white.st{{fill:#263645}}.navy{{fill:#596978}}.route{{stroke:#0b3a55}}.topo{{stroke:#263645}}}}
</style>"""


def illu(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{STYLE}{body}</svg>\n')


def badge_at(name, cx, cy, r, fill="blue"):
    size = 2 * r * (1 - 2 * 0.26)
    s = size / 24
    return (f'<circle class="{fill}" cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<g transform="translate({cx - size/2:.2f} {cy - size/2:.2f}) scale({s:.4f})" fill="none" '
            f'stroke="#fff" color="#fff" stroke-width="{max(1.6, r * 0.075) / s:.3f}" '
            f'stroke-linecap="square">{ICONS[name][2]}</g>')


# Gestaltungsregeln (Version 0.3):
# - Bühne: Kreis Light (r 92) + Bodenellipse Tint, Motiv zentriert im 8-px-Raster
# - EIN Hauptmotiv, höchstens zwei Nebenelemente, kein Blindtext-Gewimmel
# - Flächen mit flachem Versatz (Tint, +6 px) statt Schatten
# - Kontur 2 px Blaugrau, Radius 6; BABS-Blau nur für den Fokus
# - Kennzeichnungs-Badge aus dem Icon-Set immer oben rechts (252/56, r 18)

GROUND = '<ellipse class="tint" cx="160" cy="204" rx="112" ry="8"/>'
BACK = '<circle class="bg" cx="160" cy="112" r="92"/>'
STAGE = BACK + GROUND


def panel(x, y, w, h, extra="", r=6):
    return (f'<rect class="tint" x="{x + 6}" y="{y + 6}" width="{w}" height="{h}" rx="{r}"/>'
            f'<rect class="white st" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>{extra}')


def tag(name):
    return badge_at(name, 252, 56, 18)


def person(cx, cy, s=1.0, cls="blue"):
    # Kopf + Oberkörper (Halbkreis), Mittelpunkt Schulterlinie = cy
    return (f'<circle class="{cls}" cx="{cx}" cy="{cy - 9 * s:.1f}" r="{5 * s:.1f}"/>'
            f'<path class="{cls}" d="M{cx - 8 * s:.1f} {cy + 6 * s:.1f}a{8 * s:.1f} {8 * s:.1f} 0 0 1 {16 * s:.1f} 0z"/>')


def pin(x, y, cls="blue"):
    # Spitze bei (x, y)
    return (f'<path class="{cls}" d="M{x} {y}s-12-10.5-12-20a12 12 0 0 1 24 0c0 9.5-12 20-12 20z"/>'
            f'<circle class="white" cx="{x}" cy="{y - 20}" r="4.5"/>')


# Jeder Spot besteht aus benannten Ebenen (DOM-Reihenfolge = Zeichenreihenfolge).
# Ebenen: stage (Bühne), support (Nebenelemente), main (Hauptmotiv), badge (Kennzeichnung).
# Für Film und Motion Design: Ebenen in der Reihenfolge stage → main → support → badge einblenden.
SPOT_LAYERS = {}


def spot(name, title, *layers):
    SPOT_LAYERS[name] = (title, [("stage", STAGE)] + list(layers))


# 1 Patientenverfolgung: Patientendossier mit Verlauf, darunter der Weg Schadenplatz -> Spital
spot("spot-patientenverfolgung", "Patientenverfolgung",
    ("main", panel(76, 56, 168, 88,
            '<circle class="tint" cx="106" cy="84" r="16"/>' + person(106, 90, 1.0)
            + '<rect class="dark" x="132" y="76" width="72" height="7" rx="3"/>'
            '<rect class="grey" x="132" y="89" width="48" height="6" rx="3"/>'
            '<path class="stb" d="M100 124h96" style="stroke:#D5DCE4"/><path class="stb" d="M100 124h48"/>'
            '<circle class="blue" cx="100" cy="124" r="5"/><circle class="blue" cx="124" cy="124" r="5"/>'
            '<circle class="white" cx="148" cy="124" r="6"/><circle class="stb" cx="148" cy="124" r="6"/>'
            '<circle class="grey" cx="172" cy="124" r="5"/><circle class="grey" cx="196" cy="124" r="5"/>')),
    ("support", '<path class="dash" d="M98 186c24 0 30-10 62-10s40 10 64 10"/>'
            + pin(86, 196)
            + '<rect class="white st" x="226" y="166" width="30" height="34" rx="3"/>'
            '<path class="stb" d="M241 174v12M235 180h12"/><path class="st" d="M220 200h42"/>'),
    ("badge", tag("ies-patientenweg")))

# 2 Spitalkapazität: Fassade, Fenster = Betten (belegt/frei), daneben Auslastungsanzeige
_win = ""
_occ = [1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0]
for j in range(4):
    for i in range(4):
        cls = "blue" if _occ[j * 4 + i] else "tint"
        _win += f'<rect class="{cls}" x="{100 + i * 20}" y="{92 + j * 22}" width="12" height="12" rx="2"/>'
spot("spot-spitalkapazitaet", "Spitalkapazität",
    ("main", '<rect class="tint" x="94" y="70" width="88" height="134" rx="3"/>'
            '<rect class="white st" x="88" y="64" width="88" height="140" rx="3"/>'
            '<rect class="tint" x="120" y="72" width="24" height="14" rx="2"/><path class="stb" d="M132 75v8M128 79h8"/>'
            + _win
            + '<path class="st" d="M122 204v-14h20v14"/><path class="st" d="M72 204h120"/>'),
    ("support", panel(184, 112, 80, 64,
            '<path d="M200 160a24 24 0 0 1 48 0" style="fill:none;stroke:#D5DCE4;stroke-width:8"/>'
            '<path d="M200 160a24 24 0 0 1 40.97-16.97" style="fill:none;stroke:#0090DA;stroke-width:8"/>'
            '<path class="st" d="M224 160l12-14"/><circle class="navy" cx="224" cy="160" r="3.5"/>')),
    ("badge", tag("ies-kapazitaet")))

# 3 Einsatzkoordination: Führungsknoten im Zentrum, Einsatzmittel auf dem Lagering
_ring = '<circle cx="160" cy="116" r="64" style="fill:none;stroke:#D5DCE4;stroke-width:2;stroke-dasharray:3 6"/>' \
        '<circle cx="160" cy="116" r="36" style="fill:none;stroke:#D5DCE4;stroke-width:2"/>'
_units = [("ies-praeklinik", 160 - 64 * math.cos(math.radians(35)), 116 - 64 * math.sin(math.radians(35))),
          ("ies-luftrettung", 160 + 64 * math.cos(math.radians(35)), 116 - 64 * math.sin(math.radians(35))),
          ("ies-klinik", 160 + 64 * math.cos(math.radians(30)), 116 + 64 * math.sin(math.radians(30))),
          ("ies-polizei-stab", 160 - 64 * math.cos(math.radians(30)), 116 + 64 * math.sin(math.radians(30)))]
spot("spot-einsatzkoordination", "Einsatzkoordination",
    ("support", _ring
            + "".join(f'<path class="dash" d="M160 116L{x:.1f} {y:.1f}"/>' for _, x, y in _units)
            + "".join(f'<circle class="white" cx="{x:.1f}" cy="{y:.1f}" r="21"/>'
                      + badge_at(n, round(x, 1), round(y, 1), 17, fill="navy") for n, x, y in _units)),
    ("main", '<circle class="tint" cx="160" cy="116" r="30"/>' + badge_at("ies-koordination", 160, 116, 24)))

# 4 Lageübersicht: Lagebild am Bildschirm, ein markierter Brennpunkt, Kennzahlenkarte
spot("spot-lageuebersicht", "Lageübersicht",
    ("main", '<rect class="tint" x="70" y="58" width="180" height="112" rx="6"/>'
            '<rect class="white st" x="64" y="52" width="180" height="112" rx="6"/>'
            '<rect class="tint" x="74" y="62" width="160" height="92" rx="3"/>'
            '<path d="M74 128c22-12 36 2 58-10s34-22 62-14 28-4 40-8M74 100c24-8 38 6 60-6s30-16 58-10 30-6 42-10" '
            'style="fill:none;stroke:#fff;stroke-width:2"/>'
            '<path class="st" d="M154 164v24M128 190h52"/>'
            + pin(108, 120, "navy") + pin(196, 134, "navy")
            + '<circle class="pulse" cx="150" cy="114" r="16" style="fill:none;stroke:#0090DA;stroke-width:2;stroke-dasharray:3 4"/>'
            + pin(150, 122)),
    ("support", panel(196, 70, 56, 40,
            '<rect class="blue" x="206" y="80" width="6" height="20" rx="1"/><rect class="blue" x="216" y="86" width="6" height="14" rx="1"/>'
            '<rect class="grey" x="226" y="90" width="6" height="10" rx="1"/><rect class="grey" x="236" y="94" width="6" height="6" rx="1"/>', r=4)),
    ("badge", tag("ies-lage")))

# 5 Heilmittelplattform: Packung, Blister mit Lücken (Engpass), sinkender Bestand
_pills = ""
_have = [1, 1, 1, 0, 1, 0, 0, 0]
for k in range(8):
    cx, cy = 170 + (k % 4) * 16, 146 + (k // 4) * 18
    _pills += (f'<circle class="blue" cx="{cx}" cy="{cy}" r="5.5"/>' if _have[k]
               else f'<circle cx="{cx}" cy="{cy}" r="5.5" style="fill:none;stroke:#828e9a;stroke-width:1.5;stroke-dasharray:2 2"/>')
spot("spot-heilmittelplattform", "Heilmittelplattform",
    ("main", '<path class="tint" d="M78 104l10-14h64l10 14z"/><path class="st" d="M78 104l10-14h64l10 14"/>'
            '<rect class="tint" x="84" y="110" width="78" height="94" rx="3"/>'
            '<rect class="white st" x="78" y="104" width="78" height="96" rx="3"/>'
            '<rect class="tint" x="78" y="126" width="78" height="34"/><path class="st" d="M78 126h78M78 160h78"/>'
            '<path class="stb" d="M117 134v18M108 143h18"/>'),
    ("support", panel(156, 132, 72, 46, _pills, r=8)
            + panel(176, 52, 88, 60,
            '<path class="st" d="M188 100h64"/><path d="M188 76h64" style="fill:none;stroke:#828e9a;stroke-width:1.5;stroke-dasharray:3 3"/>'
            '<path class="stb trend" d="M190 66l16 6 14 14 14 4 14 6"/><circle class="blue" cx="248" cy="96" r="3.5"/>', r=4)),
    ("badge", badge_at("ies-warning", 252, 46, 16)))

# 6 Mobile App: Smartphone mit Patientenerfassung, Scan der Patientenkarte
spot("spot-mobile-app", "Mobile App",
    ("main", '<rect class="tint" x="130" y="42" width="72" height="152" rx="12"/>'
            '<rect class="white st" x="124" y="36" width="72" height="152" rx="12"/>'
            '<rect class="tint" x="132" y="50" width="56" height="122" rx="3"/>'
            '<rect class="blue" x="132" y="50" width="56" height="16" rx="3"/><path class="st" d="M152 180h16"/>'
            '<rect class="white" x="138" y="74" width="44" height="30" rx="3"/>'
            + person(150, 92, 0.65)
            + '<rect class="dark" x="160" y="82" width="18" height="4" rx="2"/><rect class="grey" x="160" y="90" width="14" height="4" rx="2"/>'
            '<rect class="white" x="138" y="110" width="44" height="12" rx="3"/><rect class="blue" x="142" y="114" width="16" height="4" rx="2"/>'
            '<rect class="white" x="138" y="126" width="44" height="12" rx="3"/><rect class="navy" x="142" y="130" width="22" height="4" rx="2"/>'
            '<rect class="blue" x="138" y="152" width="44" height="12" rx="3"/>'),
    ("support", panel(64, 92, 48, 48,
            '<path class="stb" d="M72 108v-8h8M104 108v-8h-8M72 124v8h8M104 124v8h-8"/>'
            '<rect class="navy" x="80" y="108" width="6" height="6"/><rect class="navy" x="90" y="108" width="6" height="6"/>'
            '<rect class="navy" x="80" y="118" width="6" height="6"/><rect class="blue" x="90" y="118" width="6" height="6"/>', r=4)),
    ("badge", tag("ies-app-operativ")))

# 7 Mitwirkung: Fachvertreter:innen am Tisch, umgeben von den drei Gefässen
spot("spot-mitwirkung", "Mitwirkung",
    ("support", '<path class="dash" d="M84 92A84 84 0 0 1 236 92M236 140A84 84 0 0 1 84 140"/>'),
    ("main", person(132, 122, 1.25, "navy") + person(188, 122, 1.25, "navy") + person(160, 114, 1.45, "blue")
            + '<rect class="tint" x="110" y="134" width="112" height="14" rx="3"/>'
            '<rect class="white st" x="104" y="128" width="112" height="14" rx="3"/>'),
    ("badge", badge_at("ies-po-workshop", 72, 116, 22)
            + badge_at("ies-fachtesting", 248, 116, 22)
            + badge_at("ies-prozess-review", 160, 186, 20)))

# 8 Legitimationskette: Kanton delegiert Fachvertreter:innen, diese wählen fünf Fachverantwortliche
_POS = [(-18, 0), (0, 0), (18, 0), (-9, 26), (9, 26)]
_group = "".join(person(155 + dx, 110 + dy, 0.7, "grey") for dx, dy in _POS)
_chosen = "".join(person(239 + dx, 110 + dy, 0.7, "blue") for dx, dy in _POS)
spot("spot-legitimationskette", "Legitimationskette",
    ("main", badge_at("ies-kanton", 72, 116, 26, fill="navy")
            + '<path class="dash" d="M104 116h14"/><path class="stb" d="M116 110l6 6-6 6"/>'
            + panel(126, 84, 58, 62, _group)),
    ("support", '<path class="dash" d="M190 116h14"/><path class="stb" d="M202 110l6 6-6 6"/>'
            + panel(210, 84, 58, 62, _chosen)),
    ("badge", '<circle class="white" cx="266" cy="84" r="12"/>' + badge_at("ies-empfehlen", 266, 84, 10)))

# 9 Meldung (Fallback News, leere Zustände)
spot("spot-news", "Meldung",
    ("support", '<rect class="white st" x="100" y="44" width="128" height="150" rx="6" transform="rotate(6 164 119)"/>'),
    ("main", panel(88, 48, 128, 150,
            '<rect class="tint" x="100" y="60" width="104" height="58" rx="3"/>'
            '<path d="M100 110l26-22 18 14 18-12 42 26" style="fill:none;stroke:#fff;stroke-width:2"/>'
            '<circle class="white" cx="184" cy="78" r="7"/>'
            '<rect class="dark" x="100" y="130" width="80" height="8" rx="3"/>'
            '<rect class="grey" x="100" y="148" width="104" height="5" rx="2"/>'
            '<rect class="grey" x="100" y="160" width="72" height="5" rx="2"/>')),
    ("badge", tag("ies-calendar")))

SPOTS = {n: (t, "".join(c for _, c in layers)) for n, (t, layers) in SPOT_LAYERS.items()}


# ---------------------------------------------------------------- Film
# 16:9-Versionen der Spot-Illustrationen für Film und Video (Erklärfilm, Präsentationsvideo).
# - 1920 x 1080, sRGB, ohne Text in der Grafik (Untertitel/Sprache bleiben frei)
# - Ebenen als benannte Gruppen (layer-stage, layer-main, layer-support, layer-badge)
# - Kein Darkmode-Umschalten: Film braucht deterministische Farben
# - Ebenen getrennt, damit Motion Design sie einzeln animieren kann
FILM_W, FILM_H = 1920, 1080
FILM_STYLE = STYLE.split("@media")[0].rstrip() + "\n</style>"
LAYER_ORDER = ("stage", "main", "support", "badge")

# Platzierung im Bild (Spot-Raster 320 x 240)
FILM_LAYOUTS = {
    # Vollbild: Motiv zentriert, innerhalb Title-Safe (90 %)
    "full": dict(scale=760 / 240, x=(FILM_W - 320 * 760 / 240) / 2, y=(FILM_H - 760) / 2, bg="#ffffff"),
    # Links: Motiv im linken Drittel, rechts Platz für Titel/Text
    "left": dict(scale=624 / 240, x=192, y=(FILM_H - 624) / 2, bg="#ffffff"),
    # Alpha: transparenter Hintergrund zum Compositing über Filmmaterial
    "alpha": dict(scale=760 / 240, x=(FILM_W - 320 * 760 / 240) / 2, y=(FILM_H - 760) / 2, bg=None),
}


def film_svg(name, layout):
    title, layers = SPOT_LAYERS[name]
    L = FILM_LAYOUTS[layout]
    groups = "".join(f'<g id="layer-{lid}">{content}</g>' for lid, content in layers)
    bg = f'<rect id="layer-background" width="{FILM_W}" height="{FILM_H}" fill="{L["bg"]}"/>' if L["bg"] else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FILM_W} {FILM_H}" width="{FILM_W}" height="{FILM_H}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{FILM_STYLE}{bg}'
            f'<g transform="translate({L["x"]:.2f} {L["y"]:.2f}) scale({L["scale"]:.4f})">{groups}</g></svg>\n')


def safe_area_guide():
    def box(p, cls):
        w, h = FILM_W * p, FILM_H * p
        return (f'<rect class="{cls}" x="{(FILM_W - w) / 2:.0f}" y="{(FILM_H - h) / 2:.0f}" '
                f'width="{w:.0f}" height="{h:.0f}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FILM_W} {FILM_H}" width="{FILM_W}" height="{FILM_H}">'
            '<title>Safe Areas 1920 x 1080</title><style>rect{fill:none;stroke-width:2}.a{stroke:#0090DA}'
            '.t{stroke:#0090DA;stroke-dasharray:12 8}.c{stroke:#828e9a}</style>'
            + box(0.93, "a") + box(0.90, "t")
            + f'<path class="c" d="M{FILM_W/2} {FILM_H/2 - 20}v40M{FILM_W/2 - 20} {FILM_H/2}h40" style="stroke:#828e9a;stroke-width:2"/>'
            + f'<rect class="c" x="{FILM_W*2/3:.0f}" y="0" width="0" height="{FILM_H}"/></svg>\n')


def build_film():
    shutil.rmtree(os.path.join(OUT, "film", "svg"), ignore_errors=True)
    shutil.rmtree(os.path.join(OUT, "film"), ignore_errors=True)
    for name in SPOT_LAYERS:
        for layout in FILM_LAYOUTS:
            write(f"film/svg/{name}-{layout}.svg", film_svg(name, layout))
    write("film/guides/safe-areas-1920x1080.svg", safe_area_guide())


# ---------------------------------------------------------------- Hero
PHASES = ["ies-phase-vorbereitung", "ies-phase-alarmierung", "ies-phase-schadenplatz",
          "ies-phase-transport", "ies-phase-klinik", "ies-phase-verlegung", "ies-phase-nachbereitung"]


def topo_lines(w, h, n, amp, seed=0.0):
    out = []
    for i in range(n):
        y0 = h * (i + 1) / (n + 1)
        d = f"M0 {y0:.1f}"
        steps = 12
        for k in range(1, steps + 1):
            x = w * k / steps
            y = y0 + amp * math.sin(k * 0.9 + i * 0.7 + seed) + amp * 0.5 * math.cos(k * 0.4 + i)
            xc = x - w / steps / 2
            yc = y0 + amp * math.sin((k - 0.5) * 0.9 + i * 0.7 + seed)
            d += f" Q{xc:.1f} {yc:.1f} {x:.1f} {y:.1f}"
        out.append(f'<path class="topo" d="{d}"/>')
    return "".join(out)


def hero_wide():
    w, h = 1440, 560
    body = f'<rect class="bg" width="{w}" height="{h}"/>' + topo_lines(w, h, 9, 18)
    xs = [180 + i * 180 for i in range(7)]
    ys = [300 + 70 * math.sin(i * 0.95) for i in range(7)]
    d = f"M{xs[0]} {ys[0]:.1f}"
    for i in range(1, 7):
        mx = (xs[i - 1] + xs[i]) / 2
        d += f" C{mx} {ys[i-1]:.1f} {mx} {ys[i]:.1f} {xs[i]} {ys[i]:.1f}"
    body += f'<path class="route" d="{d}" style="stroke-width:28"/>'
    body += f'<path class="dash" d="{d}" style="stroke-width:3"/>'
    for i, (x, y) in enumerate(zip(xs, ys)):
        r = 52 if i in (2, 3, 4) else 44
        body += f'<circle class="white" cx="{x}" cy="{y:.1f}" r="{r + 10}"/>'
        body += badge_at(PHASES[i], x, round(y, 1), r, fill="blue" if i not in (0, 6) else "navy")
    return illu(w, h, "Rettungskette: Vorbereitung bis Nachbereitung", body)


def hero_tall():
    w, h = 640, 960
    body = f'<rect class="bg" width="{w}" height="{h}"/>' + topo_lines(w, h, 12, 14, 1.3)
    ys = [100 + i * 126 for i in range(7)]
    xs = [320 + 140 * math.sin(i * 1.2) for i in range(7)]
    d = f"M{xs[0]:.1f} {ys[0]}"
    for i in range(1, 7):
        my = (ys[i - 1] + ys[i]) / 2
        d += f" C{xs[i-1]:.1f} {my} {xs[i]:.1f} {my} {xs[i]:.1f} {ys[i]}"
    body += f'<path class="route" d="{d}" style="stroke-width:24"/>'
    body += f'<path class="dash" d="{d}" style="stroke-width:3"/>'
    for i, (x, y) in enumerate(zip(xs, ys)):
        body += f'<circle class="white" cx="{x:.1f}" cy="{y}" r="50"/>'
        body += badge_at(PHASES[i], round(x, 1), y, 42, fill="blue" if i not in (0, 6) else "navy")
    return illu(w, h, "Rettungskette: Vorbereitung bis Nachbereitung", body)


# ---------------------------------------------------------------- Build
def main():
    for d in ("icons", "hero", "spots", "sprite"):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)

    sprite = ['<svg xmlns="http://www.w3.org/2000/svg" style="display:none">']
    for name, (cat, title, body) in ICONS.items():
        write(f"icons/regular/{name}.svg", icon_svg(name, body, 0.75, title))
        write(f"icons/bold/{name}.svg", icon_svg(name, body, 1.5, title))
        write(f"icons/badge/{name}.svg", badge_svg(body, title))
        sprite.append(f'<symbol id="{name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                      f'stroke-linecap="square" stroke-linejoin="miter"><title>{title}</title>{body}</symbol>')
    sprite.append("</svg>\n")
    write("sprite/ies-icons.svg", "".join(sprite))

    for name in ("ies-ereignisbewaeltigung", "ies-mobile-app", "ies-heilmittelplattform"):
        write(f"hero/hero-icon-{name[4:]}.svg", badge_svg(ICONS[name][2], ICONS[name][1], 96))
    write("hero/hero-rettungskette-wide.svg", hero_wide())
    write("hero/hero-rettungskette-tall.svg", hero_tall())

    for name, (title, body) in SPOTS.items():
        write(f"spots/{name}.svg", illu(320, 240, title, body))

    build_film()
    build_preview()
    print(f"{len(ICONS)} Icons x 3 Varianten, {len(SPOTS)} Spots, 2 Hero-Visuals, 3 Hero-Icons")


def build_preview():
    cats = {}
    for name, (cat, title, _) in ICONS.items():
        cats.setdefault(cat, []).append((name, title))
    icon_rows = ""
    for cat, items in cats.items():
        cells = "".join(
            f'<figure><div class="ic"><img src="icons/regular/{n}.svg" width="48" height="48" alt="">'
            f'<img src="icons/bold/{n}.svg" width="24" height="24" alt="">'
            f'<img src="icons/badge/{n}.svg" width="48" height="48" alt=""></div>'
            f'<figcaption>{t}<code>{n}</code></figcaption></figure>' for n, t in items)
        icon_rows += f'<h3>{CATEGORY_TITLES[cat]}</h3><div class="grid">{cells}</div>'
    spots = "".join(f'<figure class="spot"><img src="spots/{n}.svg" alt=""><figcaption>{t}<code>{n}.svg</code></figcaption></figure>'
                    for n, (t, _) in SPOTS.items())
    html = f"""<!doctype html><html lang="de-CH"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>IES NG Designset</title>
<style>
:root{{--fg:{DARK};--bg:#fff;--surface:{LIGHT};--line:{LINE};--muted:#6B7785}}
@media (prefers-color-scheme:dark){{:root{{--fg:{LIGHT};--bg:#131b22;--surface:#1c2834;--line:#263645;--muted:#acb4bd}}
.ic img{{filter:invert(1) hue-rotate(180deg)}}.ic img:last-child{{filter:none}}}}
body{{margin:0;font-family:'Noto Sans','Hind',Arial,sans-serif;color:var(--fg);background:var(--bg)}}
main{{max-width:1544px;margin:0 auto;padding:32px 16px}}
h1{{font-size:2rem;margin:0 0 4px}}h2{{font-size:1.625rem;margin:48px 0 8px;border-bottom:1px solid var(--line);padding-bottom:8px}}
h3{{font-size:1rem;margin:28px 0 12px;color:var(--muted);text-transform:uppercase;letter-spacing:.04em}}
p{{max-width:72ch;line-height:1.5}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}}
figure{{margin:0;background:var(--surface);border-radius:3px;padding:14px}}
.ic{{display:flex;align-items:center;gap:14px;color:var(--fg)}}
figcaption{{font-size:.8125rem;margin-top:10px;line-height:1.35}}code{{display:block;color:var(--muted);font-size:.75rem;word-break:break-all}}
.spots{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}.spot img{{width:100%;height:auto;display:block}}
.hero img{{width:100%;height:auto;display:block;border-radius:3px}}.hero-row{{display:grid;grid-template-columns:2fr 1fr;gap:16px;align-items:start}}
.hi{{display:flex;gap:24px;margin-top:16px}}
@media (max-width:768px){{.hero-row{{grid-template-columns:1fr}}}}
</style></head><body><main>
<h1>IES NG Designset</h1>
<p>Stand 22.12.2026 · Version 0.3 (Entwurf). Icons nach CD Bund 12.1 und Icon-Set IES NG v0.2: 24-px-Raster, Live-Area 4–20 px, linienartig, eckig, <code style="display:inline">currentColor</code>. Pro Icon: regular (0.75, ab 32 px), bold (1.5, 16–24 px), Badge (weiss im BABS-Blau-Kreis).</p>
<h2>Hero</h2>
<div class="hero-row"><figure class="hero"><img src="hero/hero-rettungskette-wide.svg" alt=""><figcaption>Rettungskette P0–P6, Breitformat<code>hero-rettungskette-wide.svg</code></figcaption></figure>
<figure class="hero"><img src="hero/hero-rettungskette-tall.svg" alt=""><figcaption>Mobile<code>hero-rettungskette-tall.svg</code></figcaption></figure></div>
<div class="hi"><img src="hero/hero-icon-ereignisbewaeltigung.svg" width="96" alt=""><img src="hero/hero-icon-mobile-app.svg" width="96" alt=""><img src="hero/hero-icon-heilmittelplattform.svg" width="96" alt=""></div>
<h2>Spot-Illustrationen</h2><div class="spots">{spots}</div>
<h2>Icons</h2>{icon_rows}
</main></body></html>
"""
    write("preview.html", html)


if __name__ == "__main__":
    main()
