## v2.0.66 — December 3, 2026

- Reconcile the 17 Gold/Oscar in-game release records (November 22) and verified acquisition descriptions. Site collection eligibility was already active; all 338 collectible entries remain unchanged.
- Preserve original images, IDs, backgrounds, CSS, UI behaviour, game assets, and installed-app identity. No inferred numerical drop rates or summon costs.
- Refresh stale regression expectations and add exact v2.0.65 preservation checks. QA outcomes are recorded by GitHub Actions, not assumed here.
- Sources: [Epic Captain’s Day](https://communities.epicgames.com/thread/captains-day-oscar-november-22/eOQD), [Fortnite.GG](https://fortnite.gg/sprites), [Insider Gaming gameplay guide](https://insider-gaming.com/week-4-sprites-fortnite-treasure-hunters/). The latter supplies additional acquisition routes; no guaranteed drops are asserted.

## v2.0.65 — November 16, 2026

- Show real, original pink Zee portrait and proper name immediately in Treasure Hunters and Locker, regardless of owned or missing status; Zee remains classified secret-rare and retains its independent ownership/level controls. Removed effective mystery-gating without any progress reset.
- Verified Sweet Dreams against Fortnite.GG's individual entry /sprites/301-sweet-dreams: corrected rarity from Unverified to **Mythic** and restored the documented level-up description. Confirmed Base only; existing portrait visually matches genuine source artwork and is unchanged.
- Archive data, all sprite IDs, variant icons, art, backgrounds, Vault layout and persisted keys remain unchanged. Denominators stay 59 Treasure Hunters and 338 combined.
- Source and responsive-browser tests updated.

## v2.0.64 — November 16, 2026 (owner-approved artwork catalogue policy)

- Verified and locally imported all 14 individual Gold portraits and Sir Oscar the Second's four portraits (17 newly imported assets, including Gold Sir Oscar).
- Enabled the 17 previously preview-only records for ownership, leveling, detail, export and Vault with exact canonical source artwork. Fortnite.GG's not-yet-obtainable status is preserved in source metadata; site status is now `released` and `Collectible` per owner direction.
- Complete C7S5 collection **59/59 authentic assets** across 17 families; combined site catalogue **338** (117 + 162 + 59).
- Original 316 records and the seven newly-added Sprite IDs remain unchanged; no existing progress or saved keys were reset; Zee intentionally stays masked until marked discovered.
- Previous label `42 collectible` now refers only to in-game obtainable total, not the user's artwork-driven Locker denominator.
- See documentation and browser acceptance tests.

## v2.0.63 — November 16, 2026

- Imported 7 authentic 512px source WebP portraits from Fortnite.GG: Mini Miku Base/Fortune/Cursed; Squiplash Base/Fortune/Cursed; Zee Base. No generated or recoloured replacement artwork.
- Added seven collectible C7S5 records, corrected already-catalogued Cursed Kelper to collectible, and reconciled **42 collectible C7S5 / 321 total**. Records now: 59 catalogued for C7S5, including 17 unreleased.
- Catalogued all **14 Gold** variants as unreleased, and Sir Oscar the Second in four unreleased forms. No bogus drop rates or costs.
- Secret-rare Zee appears as an undiscovered mystery in the Treasure Hunters grid and is excluded from the Locker until ownership is recorded.
- Preserved prior season records, stable IDs 1–537, previous progress/storage keys, backgrounds, approved variant icons and Vault layout; updated PWA cache and release metadata.
- See `docs/C7S5-NOV-16-2026-ROSTER-QA.md` for evidence and constraints.

## v2.0.55 — November 9, 2026 (review branch)

- Reconciled C7S5 to the live Fortnite.GG **34 obtainable / 35 catalogued** Treasure Hunters entries, of which Cursed Kelper is explicitly unreleased. Overall collectible count is **313** (117 + 162 + 34), not the alert's 312.
- Added Lil' Uzi Vert Jr. Base, Fortune and Cursed (new IDs 534–536) and Transponder Snail Base (new ID 537) with individually verified authentic source portraits. The four new images are verified individual 512px source WebPs, now downloaded, checksum-verified and stored under local assets.
- Kept all nine other Cursed variants collectible and preserved all prior legitimate IDs, owned/mastered state keys, variant columns, artwork, approved icons and background behavior.
- Retained verified Cursed Kelper art and metadata, marked it Unreleased and non-counting while leaving it viewable in the family row/detail/Locker.
- Removed unverified Fortune and Cursed Sweet Dreams catalogue records without deleting storage keys or existing asset files.
- Left all 281 C7S3/C7S4 records byte-identical, updated version manifest/service worker and did static syntax and roster integrity checks. See `docs/C7S5-NOV-09-2026-ROSTER-AUDIT.md` for sources, scope and remaining manual QA.
- **Review branch:** real browser tests underway; merge when interactions, transitions, ownership/mastery and PNG export pass.

## v2.0.52 — November 1, 2026

- Implemented the approved Runners and Override overview treatments from the supplied working sources, with real canonical Sprite images and native live collection controls.
- Unified the existing four-tab navigation in C7S3 / C7S4 / C7S5 / Locker order, with two-line season labels, distinct active accents and fully visible 44px controls. C7S5 remains the default.
- Registered the black dashed treasure route to the responsive map image. It draws once, reveals a red X only at completion and stays settled; original sea bubbles remain intact.
- Added image-registered amber lantern breathing light and restrained magical chest glow, with native pause/offscreen/reduced-motion support.
- Preserved the complete application core, all 314 Sprite records, canonical portrait bytes, ownership/mastery IDs, scene backgrounds and export logic.
- Expanded local and production QA for seven viewport sizes, real independent season persistence, artwork provenance, animation geometry, native navigation, Locker and PNG export.

## v2.0.51 — November 1, 2026

- Replaced stretched concept crops with original detailed map, underwater-ruin and haunted-tavern environments, responsive local WebP, live typography and licensed local fonts.
- Added progressively revealed SVG treasure route, sea bubbles/refraction, and restrained lantern/mist motion; system reduced motion, persistent pause control and offscreen suspension included.
- Refined C7S5 parchment, sea-glass and walnut/brass surfaces. The existing four-genre table fits phones and fills desktop width without the old blank gutter.
- Preserved every Sprite record, approved genre icon, ownership/mastery ID and storage key; no changes to C7S3/C7S4, Locker, scene backgrounds or export logic.
- Added repeatable browser regressions across portrait, landscape, tablet and desktop, including collection persistence and real PNG exports.

## 2.0.45 — 2026-10-22
- **2D Sprite Platformer:** every level keeps its original route, gems and checkpoints and gains a pad-launched high road with its own gem trail and a sniper, a gated vault (bricks, boulders or crystals) holding a gem cache, and a perch or final stand. Every gem and tube is proven reachable by the level validator.
- **3D Sprite Arena:** landings are bigger and sized for what they host; monsters can no longer enter the landing pocket, only fight on their own island after a short notice delay, and knockback never carries you off the island; spikes and saws are kept out of the landing pocket.
- **Dash** (the 3D hero) now fights with **Star Burst**: a ring of stars that hits every monster around him.
- No changes to the collection, Sprite records, artwork, layouts, Locker, exports or saved progress (the games keep their own storage).

## 2.0.44 — 2026-10-21
- Added a **Play Sprite Games** button (top bar on desktop, its own row on phones) that opens a chooser for the 2D Sprite Platformer and the 3D Sprite Arena.
- New self-contained `games/` folder; games never read or change collection data, and keep their own progress in separate browser storage.
- No changes to the collection, Sprite records, artwork, layouts, Locker, exports or any existing interaction (non-regression rule honoured).
- Updated PWA/service-worker version to 2.0.44.

## 2.0.31 — 2026-10-07
- Added all 23 remaining confirmed Trick or Treat Sprite variants as normal live, trackable C7S4 collectibles using the confirmed 512px Fortnite.GG Sprite artwork.
- C7S4 collection total is now 145: 25 Base + 24 Gold + 24 Cheat Master + 24 Loot Hacker + 24 Bounty Hunter + 24 Trick or Treat.
- No preview, coming-soon, or unreleased treatment is used for confirmed Sprite artwork.
- Unknown Trick or Treat summon/drop values display as TBD rather than invented values.
- Added Trick or Treat/Bounty Hunter export labels, bonuses, and variant colors; enabled CORS-aware loading for confirmed remote Sprite artwork in export rendering.

## 2.0.27 — 2026-09-10
- Fixed portrait-only family artwork/name overlap by increasing internal label clearance; landscape remains untouched.
- Added an explicit non-regression rule: unrelated updates must not alter known-good layouts, orientations, data, artwork mappings, or interactions.
- Preserved all 15 live Loot Hacker variants and the publish-immediately asset rule.

## 2.0.26 — 2026-09-10
- Marked Jonesy, Adventure, Bush, Sonic, Tails, Shadow, 8-Bit, Jackrabbit, Killswitch, Klombo, Overshield, X-Ray, Onigiri, and Storm Scout Loot Hacker variants live.
- Validated all 14 entries have distinct finished local artwork before publication; Crown remains live, completing 15 Loot Hacker variants.
- Adopted the publication rule: confirmed Sprite + available finished asset = publish immediately with safe/default details, then refine metadata later.
- Preserved the C7S3 Legacy-row removal while retaining Dash/Superman in Locker/preview.

## 2.0.25 — 2026-09-10
- Marked Loot Hacker Crown as verified released/live.
- Marked the other 14 finished Loot Hacker variants as officially announced for Sept. 10 pending live acquisition verification.
- Removed the custom Legacy row from the C7S3 main collection view only. Dash and Superman remain available in Locker and featured preview/detail modes.
- Preserved C7S4 permanent catalogue totals and Mega Man Base-only treatment.

## v2.0.24 — 2026-09-05
- Removed the three unverified Mega Man variant silhouette placeholders. Mega Man remains Base-only; no catalogue/count/progress data changed.

## v2.0.23 — 2026-09-05
- Fixed the later-loading mobile C7S4 CSS that still hard-coded three variant lanes.
- Portrait now keeps Base, Cheat, Hacker, and Gold in one compact horizontal row with the same tight spacing approach used by C7S3.
- Corrected the C7S4 detail variant rail from three lanes to four.
- No Sprite data, artwork, totals, progress, leveling, or saved-state changes.

## v2.0.22 — 2026-09-04
- Preserved v2.0.21 data, 61 C7S4 entries and Base/Cheat/Hacker/Gold layout.
- Moved embedded artwork into deterministic local repository assets; no external runtime image dependency.
- Reduced HTML size for direct GitHub-connected maintenance.

## 2.0.21 — 2026-09-04
- Fixed C7S4 main collection grid to use four aligned variant columns: Base, Cheat Master, Loot Hacker, Gold.
- Removed the accidental fourth-item wrap that placed Gold beneath the family column.
- Updated C7S4 detail variant grid to four columns, including mobile sizing.
- No Sprite data, artwork, totals, progress, leveling, or saved-state changes.

# Changelog

## 2.0.20 — 2026-09-03
- Expanded C7S4 permanent catalogue from 36 to 61 counting entries across 16 families.
- Added Mega Man, Overshield, X-Ray, and Onigiri families with verified v42.10 powers and finished embedded artwork.
- Added Loot Hacker as a C7S4 variant row and catalogued every finished Loot Hacker asset immediately under the permanent inclusion rule, regardless of current obtainability.
- Added verified v42.10 Sprite Dust summon costs and mastered resummon display at 50% of the base cost.
- Added the verified Loot Hacker perk: increased chance of items spawning from Loot Hacks.
- Preserved Very Rare for unpublished Sprite Chest rates.
- Carried forward the detail-card cleanup: full text wrapping, dynamic fact boxes, and duplicate-description suppression while keeping the rainbow power/bonus treatment.
- All Sprite artwork remains self-contained in the HTML; no fortnite.gg or other runtime asset dependency was introduced.

## 2.0.18 — 2026-08-28
- Updated all 36 C7S4 Sprite Dust summon costs to current family/variant values.
- Replaced C7S4 placeholder Sprite Chest `0%` values with `Very Rare`.
- Updated Crown Sprite progression wording: one Victory Royale while carrying Crown now fully masters it and grants the next variant.
- Kept all 36 C7S4 Sprites counting; no Sprite, artwork, row, layout, or tracker-function changes.
- Retained fully embedded/self-contained Sprite artwork with no Fortnite.gg runtime asset dependency.
- Updated PWA/service-worker version to 2.0.18.

## 2.0.15 — 2026-08-20
- Added C7S4 as the default season tab with 36 live sprites across 12 families.
- Added C7S4 Base, Cheat Master, and Gold variants.
- Renamed the prior main collection to C7S3 and kept its progress independent.
- Corrected C7S3 to the current 117 released/countable sprites.
- Expanded Locker data to include C7S4 families and variants.
- Preserved Legacy unchanged under C7S3 only and outside completion totals.
- Removed generated John Wick variant silhouettes; John Wick remains Base-only.
- Retained Llama Holofoil-to-Gem correction and Grim Gem/Holofoil additions.
- Normalized John Wick, Ironmouse, Pollo, and Vini Jr visual scale.
- Added Cheat Master styling and export color treatment.
- Updated PWA/service-worker version to 2.0.15.
