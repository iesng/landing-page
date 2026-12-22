# IES NG Designset

**Stand:** 22.12.2026 · **Version:** 0.4 (Entwurf, nicht durch Fachstelle CD Bund geprüft)

**Grundlagen:**
- `design/cd-bund.md` und `design/tokens.css` aus dem Projekt «BABS IES NG»
- Stakeholder-Engagement
- `icon-illustration-bedarf.md`

## Inhalt

| Ordner | Inhalt | Einsatz |
|---|---|---|
| `icons/regular/` | 88 Icons, 24 × 24, Strich 0.75 | Feature-Icons, Darstellung 32–48 px |
| `icons/bold/` | 88 Icons, 24 × 24, Strich 1.5 | UI-Icons, Darstellung 16–24 px |
| `icons/badge/` | 88 Icons, weiss im BABS-Blau-Kreis, 64 px | Feature-Kacheln; gleicher Baustein wie in den Decks |
| `sprite/ies-icons.svg` | Alle Icons als `<symbol>` | Inline-Einsatz mit `<use href="#ies-…">` |
| `hero/` | Rettungskette P0–P6 (Breitformat 1440 × 560, Mobile 640 × 960), 3 Hero-Icons (96 px) | Hero-Sektion |
| `spots/` | 9 Spot-Illustrationen, 320 × 240 | Über IES, HMP, App, Involvierung, News |
| `preview.html` | Übersicht aller Grafiken | Abnahme |
| `build.py` | Generator (Python 3, ohne Abhängigkeiten) | Änderungen nur hier, dann `python3 build.py` |

## Regeln (CD Bund 12.1, Icon-Set IES NG v0.2)

**Icons:**
- 24-px-Raster, Live-Area 4–20 px
- Linienartig, eckig (`stroke-linecap="square"`, `stroke-linejoin="miter"`)
- Einfarbig über `currentColor`

**Farben:**
- Icons: Standard `#2f4356`, aktiv `#0090DA`, deaktiviert `#828e9a`, negativ weiss
- Kein Bundesrot, kein Schweizerkreuz, kein Wappen
- Das Kreuz in `ies-klinik`, `ies-praeklinik` und `ies-phase-schadenplatz` erbt die Textfarbe. **Nie rot auf weiss einfärben** (Rotkreuzgesetz).
- Rot (`#CD3E47`) nur für `ies-status-golive`

**Barrierefreiheit:**
- Jedes Icon hat ein `<title>`.
- Dekorativ eingesetzt: `aria-hidden="true"` setzen und das Label im Text führen.
- Icons nie allein und Status nie nur über Farbe zeigen.

**Illustrationen:**
- Palette: Blaugrau, BABS-Blau, Tint `#DCEFF9`, Light `#F0F4F7`
- Keine Verläufe, kein Text in der Grafik
- Darkmode über `prefers-color-scheme` direkt im SVG

**Kontrast:**
- Weiss auf `#0090DA` erreicht 3.5:1. Das genügt für Grafik (≥ 3:1), aber nicht für Fliesstext.

## Einbindung

**CSS-Farbe:** Inline-SVG oder Sprite verwenden. Bei `<img>` greift `currentColor` nicht.

```html
<svg class="w-6 h-6 text-[#2f4356]" aria-hidden="true"><use href="/icons/ies-icons.svg#ies-klinik"/></svg>
```

**Spots im CMS:** in `content/uploads/` ablegen. Ausgeliefert werden sie dann unter `/images/uploads/`.

| Content-Datei | Feld `illustration` |
|---|---|
| `about/patient-tracking.md` | `spot-patientenverfolgung.svg` |
| `about/hospital-capacity.md` | `spot-spitalkapazitaet.svg` |
| `about/mission-coordination.md` | `spot-einsatzkoordination.svg` |
| `about/situation-overview.md` | `spot-lageuebersicht.svg` |
| `about/hmp.md` | `spot-heilmittelplattform.svg` |
| `about/mhp.md` | offen (Inhalt MHP unklar) |
| News ohne Bild | `spot-news.svg` |
| Involvierung | `spot-mitwirkung.svg`, `spot-legitimationskette.svg` |

## Icon-Zuordnung zur Landing Page

| Sektion | Icons |
|---|---|
| Hero | `hero-icon-ereignisbewaeltigung`, `hero-icon-mobile-app`, `hero-icon-heilmittelplattform` |
| Involvierung: Ebenen | `ies-stufe-strategisch`, `ies-stufe-taktisch`, `ies-stufe-operativ` |
| Involvierung: Partner (ersetzt Platzhalter-Logos) | `ies-praeklinik`, `ies-klinik`, `ies-polizei-stab`, `ies-armee` |
| Involvierung: Gefässe (ersetzt Pools) | `ies-po-workshop`, `ies-fachtesting`, `ies-prozess-review` |
| Legitimationskette | `ies-kanton`, `ies-fachvertretung`, `ies-fachverantwortung` |
| Mobile App | `ies-app-operativ`, `ies-app-training`, `ies-warning` |
| Roadmap | `ies-patientenweg`, `ies-heilmittelplattform`, `ies-status-*` |
| Einführung Kantone | `ies-rollout-planning`, `-pilot`, `-training`, `-live` |
| FAQ | `ies-plus`, `ies-minus` bzw. `ies-chevron-down`, `-up` |
| Navigation, Footer | `ies-menu`, `ies-close`, `ies-globe`, `ies-login`, `ies-external-link`, `ies-mail`, `ies-phone` |
| Stakeholder-Daten | `ies-annahme` für Zuordnungen mit (A) |

## Spot-Illustrationen (ab Version 0.3)

Gestaltungsregeln:
- **Bühne:** Hellgrauer Kreis (r 92) und Bodenellipse in Tint. Motiv zentriert, 8-px-Raster, Format 320 × 240.
- **Ein Hauptmotiv**, höchstens zwei Nebenelemente, kein Blindtext-Gewimmel.
- **Tiefe:** Flächen mit flachem Versatz in Tint (+6 px), keine Schatten, keine Verläufe.
- **Kontur:** 2 px Blaugrau, Radius 6. BABS-Blau nur für den Fokus.
- **Kennzeichnung:** Badge aus dem Icon-Set immer oben rechts (252/56, r 18). So bleiben Spot und Icon verbunden.
- **Darkmode:** Flächen, Konturen und dunkle Badges schalten über `prefers-color-scheme` um.

| Spot | Aussage | Badge |
|---|---|---|
| Patientenverfolgung | Dossier mit Verlauf, Weg vom Schadenplatz ins Spital | `ies-patientenweg` |
| Spitalkapazität | Fenster = Betten (belegt/frei), Auslastungsanzeige | `ies-kapazitaet` |
| Einsatzkoordination | Führungsknoten, Einsatzmittel auf dem Lagering | zentral `ies-koordination` |
| Lageübersicht | Lagebild mit markiertem Brennpunkt, Kennzahlen | `ies-lage` |
| Heilmittelplattform | Blister mit Lücken, sinkender Bestand unter Schwelle | `ies-warning` |
| Mobile App | Erfassung am Smartphone, Scan der Patientenkarte | `ies-app-operativ` |
| Mitwirkung | Fachvertreter:innen, umgeben von PO-Workshop, Fachtesting, Prozess-Review | Gefässe |
| Legitimationskette | Kanton → Fachvertreter:innen → 5 gewählte Fachverantwortliche | `ies-empfehlen` |
| Meldung | News-Fallback, leere Zustände | `ies-calendar` |

## Film-Versionen der Spots (ab Version 0.4)

Entwürfe zur Integration in Erklär- oder Präsentationsfilme. Ordner `film/`.

| Ordner | Inhalt |
|---|---|
| `film/svg/` | 9 Spots × 3 Layouts, 1920 × 1080, Vektor |
| `film/png/` | dieselben als PNG 3840 × 2160 (4K), Alpha-Kanal |
| `film/guides/` | Safe-Area-Vorlage (Action-Safe 93 %, Title-Safe 90 %, Drittellinie) |

Layouts:
- **`-full`:** Motiv zentriert, weisser Grund. Für Vollbild-Einblender.
- **`-left`:** Motiv im linken Drittel, rechts Platz für Titel/Untertitel. Für Kapitel- und Erklärsequenzen.
- **`-alpha`:** Motiv zentriert, transparenter Grund. Für Compositing über Realfilm.

Regeln:
- **Kein Text in der Grafik:** Titel, Untertitel und Sprachversionen (DE/FR/IT/EN) setzt der Schnitt.
- **Kein Darkmode:** Farben sind fest, damit das Bild in jedem Player gleich aussieht.
- **Ebenen:** Jede SVG enthält benannte Gruppen `layer-background`, `layer-stage`, `layer-main`, `layer-support`, `layer-badge`. Import in After Effects/Premiere (via Illustrator) oder Figma ergibt getrennte Ebenen.
- **Empfohlene Einblendfolge:** stage → main → support → badge, ruhige Ease-out-Bewegungen, kein Federn (CD Bund: professionell, seriös).
- **Sanitätskreuz/Bundeslogo:** nicht ergänzen. Abspann mit Bundeslogo liefert die Kommunikation BABS.
- **PNG neu erzeugen:** `python3 build.py`, danach `NODE_PATH=$(npm root -g) node render_film_png.js` (Playwright).

## EPS-Versionen (ab Version 0.4)

Ordner `eps/`, erzeugt mit `python3 export_eps.py` (benötigt `pip install cairosvg`).

| Ordner | Inhalt |
|---|---|
| `eps/spots/` | 9 Spots, Hellmodus, 1 px = 1 pt, BoundingBox eng ums Motiv, transparenter Grund |
| `eps/film/` | 27 Film-Versionen (full, left, alpha), 1920 × 1080 pt |

- Reine Vektordaten (EPSF-3.0, PostScript Level 2), keine eingebetteten Bilder, keine Schriften.
- Farben in RGB. CMYK-Umwandlung erst in der Druckvorstufe mit dem Profil der Druckerei.
- Darkmode entfällt (EPS kennt keine Medienabfragen).
- Ebenen-Namen gehen im EPS verloren. Für Motion Design die SVG aus `film/svg/` verwenden.

## Themenfelder und Fachbereiche

Beide Listen sind abgedeckt, weil offen ist, welche gilt (OFFENE_PUNKTE I3).

**6 Themenfelder (Präsentationen)**

| Themenfeld | Icon |
|---|---|
| Einsatzleitung | `ies-einsatzleitung` |
| Sanitätsnotrufzentrale (SNZ) | `ies-snz` |
| Notfallstationen | `ies-notfallstation` |
| Spezialbereiche | `ies-spezialbereiche` |
| Polizei / Stab / Dritte | `ies-polizei-stab-dritte` (Domäne bleibt `ies-polizei-stab`) |
| Archivierung / Statistik / Nachbereitung | `ies-nachbereitung` |

**12 Fachbereiche und 27 Teilaufgaben (Fachbereichsliste)**

| Fachbereich | Icon | Teilaufgaben |
|---|---|---|
| Präklinik Einsatzleitung | `ies-einsatzleitung` | Lage `ies-lage` · Taktik/Operationen `ies-taktik` · Ressourcen `ies-ressourcen` · Präklinische Behandlung `ies-praeklinische-behandlung` |
| Präklinik Front | `ies-praeklinik` | Transportausführung `ies-phase-transport` |
| Luftrettung Koordination | `ies-luftrettung` | Luftrettung `ies-luftrettung` |
| Koordination Verlegungen international | `ies-repatriierung` | Repatriierung `ies-repatriierung` |
| Koordination Verlegungen national | `ies-phase-verlegung` | Sekundärverlegungen `ies-phase-verlegung` |
| Sanitätsnotrufzentrale (SNZ) | `ies-snz` | Alarmierung `ies-phase-alarmierung` · Koordination/FU `ies-koordination` · Lage `ies-lage` |
| Notfallstationen | `ies-notfallstation` | Koordination Walk-in `ies-walk-in` · Schockräume `ies-schockraum` · Lage/Behandlungskapazität `ies-kapazitaet` |
| Klinik | `ies-klinik` | Verbrennung `ies-verbrennung` · OP/Anästhesie `ies-op` · Intensiv (IPS) `ies-ips` · Koro `ies-koro` · CBRN `ies-cbrn` |
| Polizei / Stab / Dritte | `ies-polizei-stab-dritte` | Betreuung `ies-betreuung` · Vermisstenmanagement `ies-vermisstenmanagement` · Streugut `ies-streugut` · Hotline `ies-hotline` |
| Datenmanagement | `ies-datenmanagement` | Bedarfsplanung `ies-bedarfsplanung` · Datenexport `ies-datenexport` · AAR `ies-aar` · Datenarchivierung `ies-archivierung` |
| Technik | `ies-schnittstelle` | Umsystembetreiber `ies-schnittstelle` |
| Businessanalyst | `ies-bi` | BI-Datennutzer `ies-bi` |

**Hinweise:**
- `ies-archivierung` ist motivgleich mit `ies-phase-nachbereitung`. Das Doppel ist gewollt, damit die Namen fachlich stimmen.
- `ies-cbrn` nutzt das Gefahrensymbol (Trefoil) einfarbig, nie in Warngelb oder Rot.
- In Version 0.1 trug das Herz-Icon den Namen `ies-spezialbereiche`, das Balken-Icon den Namen `ies-nachbereitung`. Sie heissen jetzt `ies-koro` und `ies-bi`. Die beiden alten Namen führen neue Motive.

## Offen

1. Freigabe durch die Fachstelle CD Bund bzw. BABS-Kommunikation.
2. Abgleich mit den SVG-Dateien des Icon-Sets v0.2 (D4). Doppelte Motive dort zusammenführen.
3. Begriff MHP klären; danach Spot ergänzen.
4. `involvement-settings` auf das neue Engagement-Modell umstellen, bevor die Icons eingebaut werden.
5. Themenfelder bereinigen (I3). Beide Listen sind abgedeckt; Icons der nicht gewählten Liste können entfallen.
