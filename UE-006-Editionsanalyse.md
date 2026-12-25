# UE-006 · BPRUE 2.0 – Inventar und Vorschlag zur Editionskonsolidierung

25.12.2026 · BPRUpgradesExpanded · Basis `89700adfedf57339df52115d0456f52742e705e5` (Tag `2.0`, main) · Research für UE-001. Keine Produktionsfreigabe.

**Empfehlung:** Ein gemeinsam versioniertes Hauptpaket aus Basis, DLC1 und den drei Besitzvarianten erstellen. Die bestehenden Ladebereiche und IDs beibehalten. OXA ausschließlich als passenden optionalen Patch ausliefern. Vor Festlegung des Paketmanifests muss Moritz über das bisher separat wählbare Armor-Modul entscheiden. Die Machbarkeit einer einzigen physischen PAK für alle Besitzstände ist offen.

## 1. Was tatsächlich im Repository liegt

Die Ordner sind überwiegend Ergänzungen zu einem gemeinsamen Bestand. Deluxe, PreOrder und Ultimate sind schon jetzt Eingaben **eines** Editions-Builds. Es gibt keine drei vollständigen Kopien der Basis. Die vier Skripte unter `Packaging/` beschreiben Sollpakete, im Git-Stand liegen keine gebauten PAKs. Die Release-Dateien selbst wurden daher nicht als identisch mit diesem Tag vorausgesetzt.

| Quelle relativ zum Content-Root | CFGs | Inhalt und Abgrenzung |
|---|---:|---|
| `GameLite/GameData` und `GameLite/ModGameData/BPRUpgradesExpanded` | 36 | Basis einschließlich Uniques, 73 Waffen-Setups, 1.358 Waffen-Upgrades, Effekte, Sektionen, Techniker, Händler, Konversionen, Quests und Shakes. |
| `GameLite/DLCGameData/DLC1` | 4 | 12 Setups, 246 Upgrades, 25 Effekte und 5 Item-Patches. Eigener DLC1-Build. Techniker bereits in der Basis. |
| `Editions/GameLite/DLCGameData/Deluxe` | 3 | 6 Setups, 104 Upgrades, 5 Item-Patches. Gabion, Logarithm, Monolith AR/Pistole/Schrotflinte und Zvirolov. |
| `…/PreOrder` | 3 | 1 Setup, 23 Upgrades, 1 Item-Patch. Veteran folgt Gvintar. |
| `…/Ultimate` | 3 | 4 Setups, 61 Upgrades, 3 Item-Patches. Margach, ModelSpecial, Novator und SMGMonolith. |
| `Editions/GameLite/GameData` | 1 | Gemeinsame Technikerlisten für alle 188 Editions-Upgrades. |
| `Armor/GameLite` | 7 | Eigenes optionales Rüstungsmodul mit 785 Upgrades und 196 Effekten. Fünf zusätzliche Rüstungsziele in den drei Besitzbereichen. |
| `Compat/OXA/GameLite` | 9 | Vier DLC-/Editionsprojektionen, zwei Basis-Kompatibilitätsdateien, drei Dateien für OXA-eigene Waffen inklusive 47 Upgrades. |

Die Zuordnungen stehen in [edition_weapons.json](Python/CFGGenerators/Common/edition_weapons.json) und [dlc_weapons.json](Python/CFGGenerators/Common/dlc_weapons.json). Unterschiedliche Zahlen von Setup- und Item-Patches sind kein automatischer Fehler. Der Item-Patch ändert nur erforderliche Sektionen. Beispielsweise setzen Deluxe und Ultimate zusätzlich bei zwei bzw. einem Setup die Feuerstoßlänge. Die OXA-Listen dürfen solche anderen Felder nicht verdrängen.

**Beleggrenze:** [edition_output_audit.json](Python/Analysis/Reports/edition_output_audit.json) zählt 185 Upgrades, davon 20 für PreOrder. Die CFGs und das neu im Speicher aufgebaute Editionsmodell liefern 188 bzw. 23. [dlc_output_audit.json](Python/Analysis/Reports/dlc_output_audit.json) zählt 217 für DLC1 und umfasst auch andere Pakete. Heute sind es 246 für DLC1. Vor dem Build die Audits auf denselben Quellstand beziehen. Keine älteren Zähler als Abnahmekriterium übernehmen.

## 2. Zusammenführbare Inhalte und Alternativen

- **Direkt in ein Manifest übernehmbar:** Die 66 CFGs besitzen nach Abbildung auf `GameLite/…` 66 verschiedene relative Pfade und unterschiedliche Dateiinhalte. Die 1.839 eigentlichen Waffen-Upgrade-SIDs einschließlich OXA sind disjunkt. Bewahren, ebenso die getrennten DLC-Unterordner. Die neun OXA-Dateien erhalten ein eigenes Manifest. Referenzdaten, .gitkeep, Analyseberichte und alte PAKs ausschließen.
- **Gleiches Feature, anderes Profil:** 161 verschiedene Suffixe nach `_Upgrade_BPRUE_`, davon 94 in mehreren Waffenpaketen. Bei 76 dieser 94 unterscheiden sich mindestens Text, Hint, Preis, Reparaturfaktor, Zielteil oder geordnete Effektliste. Das ist ein Vergleichshinweis, keine Liste von 76 Fehlern. Anhang C weist jedes gemeinsame Profil aus. Positionen und gegenseitige Ausschlüsse zusätzlich je Waffe erhalten.
- **Beispiel:** `AdditionalCaliber_762x39` kostet bei AK74, Gvintar und PreOrder Veteran jeweils 2600 mit Reparaturfaktor 0,25. Die AK74-Variante verwendet unter anderem DamagePos5 und FlatnessPenalty10. Gvintar und Veteran verwenden stattdessen ProjectileSpeedPos5 und DropOffLengthPos5. Keine globale Vereinheitlichung nach Anzeigename oder Preis. Umgekehrt bleibt auch bei identischem Profil wie mehrfach verwendeten Burst-Modulen die waffenspezifische SID bestehen.

## 3. Technische Konflikte vor UE-007

1. **Abweichende Definition im Basisbestand:** `BPRUE_DurabilityPerShotNeg15Effect` in F39 Zeile 245 und F47 Zeile 327. Beide setzen 15 %, F39 erbt von `DurabilityPerShotTemplate`, F47 von `[0]` mit explizitem Typ und Permanenz. Gleicher Zahlenwert belegt keine gleiche Vererbung. Effektive Eigenschaften einschließlich Stacking vergleichen. Erst danach eine verantwortliche Generatorquelle für dieselbe SID bestimmen. Prüfen in Basis, Deluxe und DLC1. Quellen sind die AR- und Sniper-Generatoren unter `Python/CFGGenerators/`.
2. **Identische Definitionen:** 14 gemeinsame Effekte in F42/F43 sowie fünf mehrfach emittierte Waffen-Modulvorlagen (Anhang B). F43 enthält exklusiv `BPRUE_Shared_ArmorPiercingPenalty20Effect`, F42 sechs weitere exklusive SIDs. Keine ganze Datei verwerfen. Für denselben Laderaum je SID eine Quelle vorsehen. Vorlagen in getrennten DLC-Kontexten erst nach erfolgreicher refkey-Auflösung zentralisieren. F35 enthält nur Kommentare.
3. **Techniker:** Basis, Editions, Armor und OXA patchen 14 gemeinsame NPC-Ziele mit unterschiedlich benannten Upgrade-Listen. Dazu kommen Banzai in der Basis und Hors in Armor. Die 1.604 verschiedenen Referenzen in F34 enthalten bereits 246 DLC1-Upgrades. F25 bringt 188, F12 weitere 47. Listen je Techniker und Upgrade-SID vergleichen, abweichende Freischaltungen erhalten. Keine globale Vereinigung aller Händler oder Techniker. Bei fehlendem DLC auf verwaiste Registrierungen prüfen.
4. **Armor-Abweichung:** F06 hat 785 Upgrade-SIDs ohne Vorlage, F05 registriert 729 unterschiedliche davon. Je 14 fehlen für `Newbee_Neutral_Armor`, `Anomaly_Scientific_Armor_PSY_preinstalled`, `SkinJacket_Bandit_Armor` und `Battle_Dolg_End_Armor`. Vor einer Änderung die effektive Freischaltung und beabsichtigte Ausnahmen prüfen. Keine automatische Nachregistrierung.

## 4. OXA als separater Patch

[OXA-Workflow](Python/OXA/README.md) und F14 verwenden die OXA-Grundlage plus BPRUE-Erweiterungen gegenüber Vanilla. Ein blindes Aneinanderhängen indexierter Arrays kann entfernte Inhalte wiedereinführen. Die Inputs unter `Python/VanillaReference/OxaData` (StandardA_P und StandardC_P) sind Referenzen, keine Auslieferungsdateien.

| Upgrade-Listen | Gemeinsame Ziele | Gleiche Reihenfolge und Werte | In der OXA-Projektion entfallende Ziel/SID-Paare |
|---|---:|---:|---:|
| Basis | 70 | 15 | 155 |
| DLC1 | 10 | 1 | 18 |
| Deluxe | 6 | 1 | 14 |
| PreOrder | 1 | 0 | 1 |
| Ultimate | 4 | 1 | 7 |

Unter diesen 91 Paaren von Listen gibt es keine ausschließlich in der OXA-Liste zusätzlich auftretende Upgrade-SID. Die drei neuen Setups `GunAKS74N_G2_ST`, `GunGlock17_HG` und `GunP30L_HG` laufen separat über F12–F15. Die 47 OXA-Upgrades verwenden auch Effekte und Bilder der Basis. Der Patch benötigt daher den passenden Hauptstand und OXA. Im übrigen CFG-Bestand fand sich kein wörtlicher OXA-Verweis. Das ist kein Laufzeitbeweis.

**Drei absichtlich ungeklärte Gruppen:** Der statische Prüfer meldet VALID für 99 von 102 Gruppen des Basisvergleichs. In den folgenden drei Fällen passen der Index und der Kommentar in den OXA-Referenzen nicht zusammen. Keine dieser Listen erhält eine automatische Projektion. Vor Freigabe den tatsächlichen OXA-Zielstand und die beabsichtigte Entfernung bestätigen.

| Setup | Index | Index verweist auf | Kommentar meint |
|---|---|---|---|
| GunDefender_SG | 22 | GunD12_Upgrade_Attachment_Laser_HP | GunM860_Upgrade_Attachment_Laser_HP |
| GunSPSA_Sniper_SG | 17 | GunSPSA_Upgrade_Attachment_Laser_HP | GunM860_Upgrade_Attachment_Laser_HP |
| Gun_Silence_SMG_GS | 0 | GunAKU_Upgrade_Handguard_1_1 | GunAKU_Upgrade_Attachment_AutMuz |

Die weiteren Basisziele `GunAK74_Phantom_ST` und `GunAK74_Strelok_ST` haben ebenfalls keine eigene Projektion, gehören aber nicht zu den drei gemeldeten Ausnahmen. Der separate Editionsprüfer bestätigt alle elf Projektionen. Die Basisanalyse zählt 477 Konflikt-Einträge **vor** Anwendung der Kompatibilität, keine 477 nachgewiesenen Restfehler. Siehe [Konfliktbericht](Python/Analysis/Reports/oxa_conflicts.json), insbesondere Zeilen 1103–1133.

**Besondere Regressionen:** Bei SVDM, SVU, M701, Cavalier, Lynx, Whip und Zvirolov entfällt außer Attachment-Einträgen auch ein Barrel-Upgrade 3_2. Gegen F36 die wechselseitige Sperre von Munition und Konversion prüfen. In F14 erscheinen sechs Setup-Namen zweimal, einmal für CompatibleAttachments und einmal für UpgradePrototypeSIDs. Beide Felder erhalten. F32 ergänzt 13 FittingWeaponsSIDs-Listen, F11 setzt explizite Listen. Viper fehlt dort gegenüber den Ergänzungen für EN_GoloScope_1 und EN_Silen_2, AKU für RU_ColimScope_1. Mit OXA-Zielverhalten abgleichen. Keine pauschale Rücknahme dieser Differenzen.

## 5. Localization, Assets und Spielstände

- **Localization:** 13 Dateien unter `Python/Localization/*_Localization.json`, 529 verschiedene SIDs mit Sprachfeldern für Englisch, Russisch und vereinfachtes Chinesisch. Der Importer berücksichtigt auch Armor, obwohl die README-Liste es auslässt. 452 unterschiedliche BPRUE-Schlüssel in Text, Hint oder LocalizationSID, davon 433 direkt im JSON. Die 19 übrigen Namen sind als Zeichenfolgen in `Localization/L_BPRUpgradesExpanded.uasset` auffindbar (Anhang B). Weder ein fehlender JSON-Eintrag noch ein Binärtreffer beweist die Darstellung. Unverwaltete Einträge erhalten. Kein Import, keine Sprach- oder Localization-Validierung durchgeführt.
- **Assets:** 60 UAssets unter GameLite, je sieben in Quests und Shakes, das Localization-Asset und `BPRUpgradesExpanded.uasset`. Alle 41 verschiedenen direkt zitierten eigenen Objektpfade aus CFGs besitzen eine getrackte UAsset-Datei. Zusätzlich 74 Pfade unter `/Game/` und 295 unter `/Standard/`. Letztere ausschließlich in F14, also OXA-seitig belassen. Binäre Soft- und Hard-Referenzen sowie Cook-Verfügbarkeit sind offen. Keine Bereinigung aufgrund fehlender Texttreffer.
- **Persistenz:** Sechs eigene Pistol-Slot-Prototypen (F50) und sieben Questketten. F55 führt von `Gun_RatKiller_SMG` zu `BPRUE_GunZubr_Pistol_PP`, F57 ebenfalls zum Zubr-Ziel. Das belegt einen vorhandenen Sonderfall im Quellstand, keine allgemeine Unique-Unterstützung und keinen Erweiterungsauftrag für BPRUE-03. Zugehörige Item-, Quest-, Kit- und Shake-IDs unverändert lassen. Vorher/nachher Inventar, Slot, montierte Teile und aktive Questzustände vergleichen.
- **Altstände:** [Release-Checkliste](Python/Design/BalancingReview/ReleaseValidationChecklist.md) und [Changelog](CHANGELOG.md) nennen die Umstellung des Vintar auf Sniper/DMR. Ältere AR-Module können bereits vorher inkompatibel sein. Gegen denselben Altspielstand mit bisherigem Paket testen, um Vorschäden von neuen Regressionen zu trennen. Keine Neunummerierung, kein stilles Austauschen von Upgrade-Knoten oder Blocker-IDs. Alte und neue PAKs mit identischen Mount-Zielen nicht gemeinsam aktiv lassen.

## 6. Vorschlag und Entscheidungsbedarf

| Entscheidung von Moritz | Empfehlung und Konsequenz |
|---|---|
| Soll Armor im gemeinsamen Hauptpaket immer aktiv sein? | [Armor/README.md](Armor/README.md) und [Generatorvorgaben](Python/CFGGenerators/Armor/README.md) sehen Abwahl vor. Bis zur Entscheidung den Modulbereich erhalten. Für ein Hauptpaket mit bisheriger Wahlmöglichkeit eine getrennt aktivierbare Komponente im selben Download prüfen. Keine ungefragte Aktivierung oder Entfernung. |
| Ist ein Download mit getrennten internen PAKs zulässig? | Eine Version und ein Installationsangebot bevorzugen. Erst nach Tests ohne Zusatzbesitz und mit den jeweiligen Besitzkombinationen entscheiden, ob ein physisches Archiv sicher ist. Bei unbedingten Referenzen wie F34 müssen Besitzer ohne DLC geschützt werden. |
| Welche OXA-Fassung und welcher Umgang mit den drei Ausnahmen? | Zielversion gegen die mitgelieferten Referenzen prüfen. Bei weiterem Widerspruch die betroffenen Ziele ausdrücklich entscheiden. Keine Priorität aus Dateinamen ableiten. |

### Empfohlene Reihenfolge nach Freigabe

1. **UE-007:** Erst das Soll aus UE-002 bis UE-004 und die Entscheidungen oben festhalten. Je Paket Version, relative Mount-Pfade, SID-Mengen, Technikerbeziehungen und Referenzen als Vergleich sichern. Für die spätere Erzeugung die JSON-/Python-Quellen verwenden. [generate_all_cfg.py](Python/generate_all_cfg.py) erzeugt unter anderem Basis, DLC1 und Editions sowie gemeinsame Effekte. Armor hat eine eigene Pipeline. Keine generierten CFGs von Hand verschmelzen.
2. **UE-007:** Die Ausgaben auf gemeinsame Mount-Pfade abbilden. Die bestehenden Skripte unter `Packaging/{DLC1,Editions,Armor,OXA}/` definieren getrennte Wurzeln. DLC1 liegt schon unter GameLite, daher nicht zweimal einsammeln. Zusätzlich bei Buildzeit vorhandenes `Packaging/DLC1/generated` berücksichtigen (im Tag nicht enthalten). Identische Wiederholungen pro Laderaum und abweichende Vererbungen getrennt behandeln. Bei jeder fehlenden oder veränderten produktiven SID den Build zur Gegenprüfung zurückstellen.
3. **UE-008:** Erst gegen den stabilen Hauptstand den separaten Patch ableiten. Die Reihenfolge aus [generate_all_oxa.py](Python/OXA/generate_all_oxa.py) beachten. Nur die Kompatibilitätsausgaben aus `Compat/OXA/GameLite` aufnehmen. Tatsächliche Ladepriorität mit Vanilla, Hauptpaket und OXA prüfen. Standalone muss ohne den Patch funktionieren.
4. **UE-005:** Pro Besitzkombination und bisheriger Installation einen neuen und einen vorhandenen Spielstand testen. Basis ohne Extras, PreOrder, Deluxe, Ultimate, DLC1, Armor an/aus gemäß Entscheidung und unterstützte Kombinationen jeweils ohne OXA sowie mit OXA und Patch vergleichen. Techniker, Freischaltungen, gegenseitige Sperren in beiden Reihenfolgen, Händler, UI-Hotspots (BPRUE-01/02), Effekte, Texte, Icons und Speichern/Neuladen prüfen. Paketmanifest und genaue Dateiversionen festhalten.
5. **UE-009:** Erst nach bestandener Regression und ausdrücklicher Freigabe durch Moritz den geprüften Stand veröffentlichen. Wechselanleitung mit alten Paketnamen, Abhängigkeiten, Sicherung und Rückkehr zum vorherigen Paketstand mit zugehörigem Save bereitstellen.

## 7. Prüfmethode und Grenzen

Nur Git-Stand 2.0, kein Build. 147 getrackte CFGs, davon 81 unter Python/VanillaReference (58 OXA, 23 übrige) und 66 Ausgabedateien mit 181.193 Zeilen. Unindizierte äußere `Name : struct.begin`-Blöcke bis zum nicht eingerückten `struct.end` ausgewertet. 3.642 Blöcke, darunter 466 bpatch-Blöcke. 3.118 äußere SID-Deklarationen mit 3.087 verschiedenen Werten. Weitere 49 verschachtelte SID-Zeilen in den Questketten sind keine zusätzlichen äußeren Definitionen. Gleichnamige Item- und Setup-Ziele gehören zu unterschiedlichen Prototypfamilien. Textvergleiche ohne Kommentare und Leerraum ersetzen keine Auswertung der Vererbung.

Lesend reproduzierbar mit Python aus dem Repository-Root:

```powershell
py -B Python/Analysis/validate_oxa_compat.py
py -B Python/OXA/Analysis/validate_oxa_edition_compat.py
```

Zusätzlich den Basisvergleich im Speicher mit `analyze_oxa_conflicts.analyze(collect(DEFAULT_BPRUE_ROOT), collect(DEFAULT_OXA_ROOT), collect_vanilla(DEFAULT_VANILLA_ROOT))` und `validate_oxa_compat.validate` gegen DEFAULT_COMPAT wiederholt. Dasselbe Ergebnis wie mit dem abgelegten Report. Kein Generatorlauf mit Dateiausgabe. **ZoneKit, Localization, Cook, Ingame und Spielstandmigration bleiben offen.** Die folgenden Tabellen sind statische Befunde, keine Bestätigung der installierten Mod.

## Anhang A · Alle produktiven CFGs

F-Nummern entsprechen der Sortierung der getrackten Pfade mit Python pathlib unter Windows. SIDs zählen äußere Deklarationen. Listen ohne SID werden separat über die Blockzahl erfasst.

| F | Datei | Blöcke | bpatch | SIDs |
|---|---|---:|---:|---:|
| F00 | [ItemPrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/DLCGameData/Deluxe/ItemPrototypes/ItemPrototypes_patch_BPRUE_Armor.cfg) | 3 | 3 | 0 |
| F01 | [ItemPrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/DLCGameData/PreOrder/ItemPrototypes/ItemPrototypes_patch_BPRUE_Armor.cfg) | 1 | 1 | 0 |
| F02 | [ItemPrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/DLCGameData/Ultimate/ItemPrototypes/ItemPrototypes_patch_BPRUE_Armor.cfg) | 1 | 1 | 0 |
| F03 | [EffectPrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/GameData/EffectPrototypes/EffectPrototypes_patch_BPRUE_Armor.cfg) | 196 | 0 | 196 |
| F04 | [ArmorPrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/GameData/ItemPrototypes/ArmorPrototypes/ArmorPrototypes_patch_BPRUE_Armor.cfg) | 51 | 51 | 0 |
| F05 | [NPCPrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/GameData/NPCPrototypes/NPCPrototypes_patch_BPRUE_Armor.cfg) | 30 | 15 | 0 |
| F06 | [UpgradePrototypes_patch_BPRUE_Armor.cfg](Armor/GameLite/GameData/UpgradePrototypes/UpgradePrototypes_patch_BPRUE_Armor.cfg) | 786 | 0 | 786 |
| F07 | [WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Editions.cfg](Compat/OXA/GameLite/DLCGameData/Deluxe/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Editions.cfg) | 6 | 6 | 0 |
| F08 | [WeaponGeneralSetupPrototypes_patch_BPRUE_OXA.cfg](Compat/OXA/GameLite/DLCGameData/DLC1/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE_OXA.cfg) | 10 | 10 | 0 |
| F09 | [WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Editions.cfg](Compat/OXA/GameLite/DLCGameData/PreOrder/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Editions.cfg) | 1 | 1 | 0 |
| F10 | [WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Editions.cfg](Compat/OXA/GameLite/DLCGameData/Ultimate/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Editions.cfg) | 4 | 4 | 0 |
| F11 | [AttachPrototypes_patch_BPRUE_OXA.cfg](Compat/OXA/GameLite/GameData/ItemPrototypes/AttachPrototypes/AttachPrototypes_patch_BPRUE_OXA.cfg) | 13 | 13 | 0 |
| F12 | [NPCPrototypes_patch_BPRUE_OXA_Weapons.cfg](Compat/OXA/GameLite/GameData/NPCPrototypes/NPCPrototypes_patch_BPRUE_OXA_Weapons.cfg) | 28 | 14 | 0 |
| F13 | [UpgradePrototypes_patch_BPRUE_OXA_Weapons.cfg](Compat/OXA/GameLite/GameData/UpgradePrototypes/UpgradePrototypes_patch_BPRUE_OXA_Weapons.cfg) | 49 | 0 | 49 |
| F14 | [WeaponGeneralSetupPrototypes_patch_BPRUE_OXA.cfg](Compat/OXA/GameLite/GameData/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE_OXA.cfg) | 76 | 76 | 0 |
| F15 | [WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Weapons.cfg](Compat/OXA/GameLite/GameData/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE_OXA_Weapons.cfg) | 3 | 3 | 0 |
| F16 | [ItemPrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/Deluxe/ItemPrototypes/ItemPrototypes_patch_BPRUE.cfg) | 5 | 5 | 0 |
| F17 | [UpgradePrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/Deluxe/UpgradePrototypes/UpgradePrototypes_patch_BPRUE.cfg) | 109 | 0 | 109 |
| F18 | [WeaponGeneralSetupPrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/Deluxe/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE.cfg) | 6 | 6 | 0 |
| F19 | [ItemPrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/PreOrder/ItemPrototypes/ItemPrototypes_patch_BPRUE.cfg) | 1 | 1 | 0 |
| F20 | [UpgradePrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/PreOrder/UpgradePrototypes/UpgradePrototypes_patch_BPRUE.cfg) | 25 | 0 | 25 |
| F21 | [WeaponGeneralSetupPrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/PreOrder/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE.cfg) | 1 | 1 | 0 |
| F22 | [ItemPrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/Ultimate/ItemPrototypes/ItemPrototypes_patch_BPRUE.cfg) | 3 | 3 | 0 |
| F23 | [UpgradePrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/Ultimate/UpgradePrototypes/UpgradePrototypes_patch_BPRUE.cfg) | 65 | 0 | 65 |
| F24 | [WeaponGeneralSetupPrototypes_patch_BPRUE.cfg](Editions/GameLite/DLCGameData/Ultimate/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE.cfg) | 4 | 4 | 0 |
| F25 | [NPCPrototypes_patch_BPRUE_Editions.cfg](Editions/GameLite/GameData/NPCPrototypes/NPCPrototypes_patch_BPRUE_Editions.cfg) | 28 | 14 | 0 |
| F26 | [EffectPrototypes_patch_BPRUE.cfg](GameLite/DLCGameData/DLC1/EffectPrototypes/EffectPrototypes_patch_BPRUE.cfg) | 25 | 0 | 25 |
| F27 | [ItemPrototypes_patch_BPRUE.cfg](GameLite/DLCGameData/DLC1/ItemPrototypes/ItemPrototypes_patch_BPRUE.cfg) | 5 | 5 | 0 |
| F28 | [UpgradePrototypes_patch_BPRUE.cfg](GameLite/DLCGameData/DLC1/UpgradePrototypes/UpgradePrototypes_patch_BPRUE.cfg) | 249 | 0 | 249 |
| F29 | [WeaponGeneralSetupPrototypes_patch_BPRUE.cfg](GameLite/DLCGameData/DLC1/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE.cfg) | 12 | 12 | 0 |
| F30 | [EffectPrototypes_patch_BPRUE_UI.cfg](GameLite/GameData/EffectPrototypes/EffectPrototypes_patch_BPRUE_UI.cfg) | 14 | 14 | 0 |
| F31 | [DynamicItemGenerator_patch_BPRUE.cfg](GameLite/GameData/ItemGeneratorPrototypes/DynamicItemGenerator/DynamicItemGenerator_patch_BPRUE.cfg) | 6 | 6 | 0 |
| F32 | [AttachPrototypes_patch_BPRUE.cfg](GameLite/GameData/ItemPrototypes/AttachPrototypes/AttachPrototypes_patch_BPRUE.cfg) | 13 | 13 | 0 |
| F33 | [WeaponPrototypes_patch_BPRUE.cfg](GameLite/GameData/ItemPrototypes/WeaponPrototypes/WeaponPrototypes_patch_BPRUE.cfg) | 92 | 92 | 0 |
| F34 | [NPCPrototypes_patch_BPRUE.cfg](GameLite/GameData/NPCPrototypes/NPCPrototypes_patch_BPRUE.cfg) | 30 | 15 | 0 |
| F35 | [UpgradePrototypes_patch_BPRUE.cfg](GameLite/GameData/UpgradePrototypes/UpgradePrototypes_patch_BPRUE.cfg) | 0 | 0 | 0 |
| F36 | [UpgradePrototypes_patch_BPRUE_AmmoExclusions.cfg](GameLite/GameData/UpgradePrototypes/UpgradePrototypes_patch_BPRUE_AmmoExclusions.cfg) | 4 | 4 | 0 |
| F37 | [WeaponGeneralSetupPrototypes_patch_BPRUE.cfg](GameLite/GameData/WeaponData/WeaponGeneralSetupPrototypes/WeaponGeneralSetupPrototypes_patch_BPRUE.cfg) | 73 | 73 | 0 |
| F38 | [BPRUE_CameraShakePrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/CameraShakePrototypes/BPRUE_CameraShakePrototypes.cfg) | 7 | 0 | 7 |
| F39 | [BPRUE_EffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_EffectPrototypes.cfg) | 40 | 0 | 40 |
| F40 | [BPRUE_MachineGunEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_MachineGunEffectPrototypes.cfg) | 4 | 0 | 4 |
| F41 | [BPRUE_PistolEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_PistolEffectPrototypes.cfg) | 4 | 0 | 4 |
| F42 | [BPRUE_SharedEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_SharedEffectPrototypes.cfg) | 20 | 0 | 20 |
| F43 | [BPRUE_SharedSpecializationEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_SharedSpecializationEffectPrototypes.cfg) | 15 | 0 | 15 |
| F44 | [BPRUE_ShotgunEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_ShotgunEffectPrototypes.cfg) | 7 | 0 | 7 |
| F45 | [BPRUE_SMGConversionEffects.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_SMGConversionEffects.cfg) | 5 | 0 | 5 |
| F46 | [BPRUE_SMGEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_SMGEffectPrototypes.cfg) | 31 | 0 | 31 |
| F47 | [BPRUE_SniperEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_SniperEffectPrototypes.cfg) | 35 | 0 | 35 |
| F48 | [BPRUE_UniqueSignatureEffectPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_UniqueSignatureEffectPrototypes.cfg) | 21 | 0 | 21 |
| F49 | [BPRUE_AttachPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/ItemPrototypes/AttachPrototypes/BPRUE_AttachPrototypes.cfg) | 6 | 0 | 6 |
| F50 | [BPRUE_WeaponPrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/ItemPrototypes/WeaponPrototypes/BPRUE_WeaponPrototypes.cfg) | 6 | 0 | 6 |
| F51 | [Q_BPR_ConvertAKU.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertAKU.cfg) | 6 | 0 | 6 |
| F52 | [Q_BPR_ConvertBucket.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertBucket.cfg) | 6 | 0 | 6 |
| F53 | [Q_BPR_ConvertFora.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertFora.cfg) | 6 | 0 | 6 |
| F54 | [Q_BPR_ConvertIntegral.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertIntegral.cfg) | 6 | 0 | 6 |
| F55 | [Q_BPR_ConvertRatKiller.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertRatKiller.cfg) | 6 | 0 | 6 |
| F56 | [Q_BPR_ConvertViper.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertViper.cfg) | 6 | 0 | 6 |
| F57 | [Q_BPR_ConvertZubr.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestNodePrototypes/Q_BPR_ConvertZubr.cfg) | 6 | 0 | 6 |
| F58 | [Q_BPR_ConvertAKU.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertAKU.cfg) | 1 | 0 | 1 |
| F59 | [Q_BPR_ConvertBucket.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertBucket.cfg) | 1 | 0 | 1 |
| F60 | [Q_BPR_ConvertFora.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertFora.cfg) | 1 | 0 | 1 |
| F61 | [Q_BPR_ConvertIntegral.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertIntegral.cfg) | 1 | 0 | 1 |
| F62 | [Q_BPR_ConvertRatKiller.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertRatKiller.cfg) | 1 | 0 | 1 |
| F63 | [Q_BPR_ConvertViper.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertViper.cfg) | 1 | 0 | 1 |
| F64 | [Q_BPR_ConvertZubr.cfg](GameLite/ModGameData/BPRUpgradesExpanded/QuestPrototypes/Q_BPR_ConvertZubr.cfg) | 1 | 0 | 1 |
| F65 | [BPRUE_UpgradePrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/UpgradePrototypes/BPRUE_UpgradePrototypes.cfg) | 1364 | 0 | 1364 |

## Anhang B · Wiederholte Deklarationen und offene Textzuordnung

| SID | F:Zeile | Vergleich |
|---|---|---|
| BPRUE_DurabilityPerShotNeg15Effect | F39:245, F47:327 | abweichend |
| BPRUE_ModuleTemplate | F13:6, F17:6, F20:6, F23:16, F28:6, F65:6 | gleich |
| BPRUE_PistolModuleTemplate | F13:11, F17:16, F23:11, F65:21 | gleich |
| BPRUE_SMGModuleTemplate | F17:11, F23:21, F65:11 | gleich |
| BPRUE_Shared_AimingTimePenalty10Effect | F42:207, F43:159 | gleich |
| BPRUE_Shared_AimingTimePos8Effect | F42:195, F43:147 | gleich |
| BPRUE_Shared_DamagePenalty10Effect | F42:171, F43:123 | gleich |
| BPRUE_Shared_DispersionPenalty5Effect | F42:63, F43:63 | gleich |
| BPRUE_Shared_DurabilityPenalty15Effect | F42:183, F43:135 | gleich |
| BPRUE_Shared_DurabilityPerShotPenalty8Effect | F42:135, F43:99 | gleich |
| BPRUE_Shared_FireIntervalNeg12Effect | F42:75, F43:75 | gleich |
| BPRUE_Shared_FireIntervalPenalty10Effect | F42:123, F43:87 | gleich |
| BPRUE_Shared_FlatnessPenalty10Effect | F42:219, F43:171 | gleich |
| BPRUE_Shared_RecoilPenalty10Effect | F42:15, F43:15 | gleich |
| BPRUE_Shared_RecoilPenalty8Effect | F42:3, F43:3 | gleich |
| BPRUE_Shared_WeightDown12Effect | F42:51, F43:51 | gleich |
| BPRUE_Shared_WeightPenalty10Effect | F42:39, F43:39 | gleich |
| BPRUE_Shared_WeightPenalty5Effect | F42:27, F43:27 | gleich |
| BPRUE_ShotgunModuleTemplate | F17:21, F23:6, F28:11, F65:16 | gleich |
| BPRUE_SniperModuleTemplate | F17:26, F20:11, F28:16, F65:26 | gleich |

Zeichenfolgen im Localization-Asset ohne exakte JSON-Zuordnung unter den untersuchten BPRUE-Schlüsseln:

bprue_accuracy, bprue_aiming_movement, bprue_aiming_speed, bprue_aiming_stability, bprue_armor_piercing, bprue_damage, bprue_dispersion, bprue_durability, bprue_effective_range, bprue_fire_modes_burst_auto, bprue_fire_modes_semi_auto, bprue_fire_modes_semi_burst, bprue_fire_rate, bprue_pellet_count, bprue_recoil, bprue_recoil_recovery, bprue_reload_speed, bprue_weapon_wear, bprue_weight

## Anhang C · Gemeinsame Waffenprofile

Anzahl je Suffix und Herkunft. Varianten zählen unterschiedliche Kombinationen aus Text, Hint, BaseCost, RepairCostModifier, UpgradeTargetPart und geordneten EffectPrototypeSIDs. Null bedeutet kein entsprechendes Modul in dieser Quelle.

| Suffix | Basis | DLC1 | Deluxe | PreOrder | Ultimate | OXA | Varianten |
|---|---:|---:|---:|---:|---:|---:|---:|
| ARShared_ModuleAction_ControlledAction | 23 | 5 | 2 | 0 | 1 | 1 | 3 |
| ARShared_ModuleAction_HighCyclicSystem | 23 | 5 | 2 | 0 | 1 | 1 | 3 |
| ARShared_ModuleBallistics_ArmorPiercing | 23 | 5 | 2 | 0 | 1 | 1 | 3 |
| ARShared_ModuleBallistics_SoftTarget | 23 | 5 | 2 | 0 | 1 | 1 | 3 |
| ARShared_ModulePrecision_PrecisionTuning | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| ARShared_ModulePrecision_RecoilControl | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| ARShared_ModuleReliability_HardenedComponents | 23 | 5 | 2 | 0 | 1 | 1 | 3 |
| ARShared_ModuleReliability_LightweightComponents | 23 | 5 | 2 | 0 | 1 | 1 | 3 |
| Action_Controlled | 11 | 0 | 1 | 0 | 1 | 0 | 1 |
| Action_HighSpeed | 11 | 0 | 1 | 0 | 1 | 0 | 1 |
| AdditionalCaliber_762x39 | 8 | 1 | 0 | 1 | 0 | 1 | 2 |
| AdditionalCaliber_762x39_AP | 8 | 1 | 0 | 1 | 0 | 1 | 2 |
| AdditionalCaliber_762x39_Expanding | 8 | 1 | 0 | 1 | 0 | 1 | 2 |
| Caliber_762 | 6 | 1 | 0 | 0 | 0 | 1 | 1 |
| Caliber_762NATO | 8 | 2 | 1 | 0 | 0 | 0 | 1 |
| Caliber_762NATO_AP | 8 | 2 | 1 | 0 | 0 | 0 | 1 |
| Caliber_762NATO_Supersonic | 8 | 2 | 1 | 0 | 0 | 0 | 1 |
| Caliber_762_AP | 6 | 1 | 0 | 0 | 0 | 1 | 1 |
| Caliber_762_Supersonic | 6 | 1 | 0 | 0 | 0 | 1 | 1 |
| FireControl_Burst | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| FireControl_Precision | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| FireRate_Balanced | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| FireRate_HighSpeed | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| PistolShared_ModuleBallistics_ArmorPiercing | 13 | 0 | 1 | 0 | 1 | 2 | 8 |
| PistolShared_ModuleBallistics_SoftTarget | 13 | 0 | 1 | 0 | 1 | 2 | 8 |
| PistolShared_ModuleHandling_LightweightAssembly | 13 | 0 | 1 | 0 | 1 | 2 | 6 |
| PistolShared_ModuleHandling_ReinforcedAssembly | 13 | 0 | 1 | 0 | 1 | 2 | 6 |
| PistolShared_ModulePrecision_PrecisionTuning | 13 | 0 | 1 | 0 | 1 | 2 | 5 |
| PistolShared_ModulePrecision_RecoilControl | 13 | 0 | 1 | 0 | 1 | 2 | 5 |
| Pistol_Action_Balanced | 13 | 0 | 1 | 0 | 1 | 2 | 5 |
| Pistol_Action_Controlled | 13 | 0 | 1 | 0 | 1 | 2 | 5 |
| Pistol_Action_HighSpeed | 13 | 0 | 1 | 0 | 1 | 2 | 5 |
| Pistol_Handling_QuickDraw | 13 | 0 | 1 | 0 | 1 | 2 | 6 |
| Pistol_Handling_Stabilized | 13 | 0 | 1 | 0 | 1 | 2 | 6 |
| Pistol_Handling_Tactical | 13 | 0 | 1 | 0 | 1 | 2 | 6 |
| Readiness_QuickDraw | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| Readiness_Stabilized | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| Reload_Competition | 34 | 5 | 3 | 0 | 2 | 1 | 7 |
| Reload_Reinforced | 23 | 5 | 2 | 0 | 1 | 1 | 4 |
| Reload_Tactical | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| SGShared_ModuleHandling_LightweightAssembly | 9 | 3 | 1 | 0 | 1 | 0 | 8 |
| SGShared_ModuleHandling_ReinforcedAssembly | 9 | 3 | 1 | 0 | 1 | 0 | 8 |
| SGShared_ModuleRangeProfile_CqbConfiguration | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SGShared_ModuleRangeProfile_RangeConfiguration | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SGShared_ModuleReliability_HardenedComponents | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SGShared_ModuleReliability_LightweightComponents | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Action_HighSpeed | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Action_Reinforced | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Action_Tuned | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Handling_Combat | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Handling_Lightweight | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Handling_Stabilized | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Pattern_Breacher | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Pattern_FieldChoke | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SG_Pattern_FullChoke | 9 | 3 | 1 | 0 | 1 | 0 | 6 |
| SMGShared_ModuleAction_ControlledAction | 11 | 0 | 1 | 0 | 1 | 0 | 1 |
| SMGShared_ModuleAction_HighCyclicSystem | 11 | 0 | 1 | 0 | 1 | 0 | 1 |
| SMGShared_ModuleBallistics_ArmorPiercing | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| SMGShared_ModuleBallistics_SoftTarget | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| SMGShared_ModuleHandling_LightweightAssembly | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| SMGShared_ModuleHandling_ReinforcedAssembly | 11 | 0 | 1 | 0 | 1 | 0 | 3 |
| SMGShared_ModuleRangeProfile_CqbConfiguration | 11 | 0 | 1 | 0 | 1 | 0 | 2 |
| SMGShared_ModuleRangeProfile_RangeConfiguration | 11 | 0 | 1 | 0 | 1 | 0 | 2 |
| Signature_MatchFireControl | 1 | 1 | 0 | 0 | 0 | 0 | 2 |
| SniperShared_ModuleBallistics_ArmorPiercing | 14 | 4 | 1 | 1 | 0 | 0 | 12 |
| SniperShared_ModuleBallistics_SoftTarget | 14 | 4 | 1 | 1 | 0 | 0 | 12 |
| SniperShared_ModulePrecision_PrecisionTuning | 14 | 4 | 1 | 1 | 0 | 0 | 12 |
| SniperShared_ModulePrecision_RecoilControl | 14 | 4 | 1 | 1 | 0 | 0 | 12 |
| SniperShared_ModuleRangeProfile_CqbConfiguration | 14 | 4 | 1 | 1 | 0 | 0 | 11 |
| SniperShared_ModuleRangeProfile_RangeConfiguration | 14 | 4 | 1 | 1 | 0 | 0 | 11 |
| SniperShared_ModuleReliability_HardenedComponents | 14 | 4 | 1 | 1 | 0 | 0 | 10 |
| SniperShared_ModuleReliability_LightweightComponents | 14 | 4 | 1 | 1 | 0 | 0 | 10 |
| Sniper_Action_Precision | 14 | 4 | 1 | 1 | 0 | 0 | 8 |
| Sniper_Action_Rapid | 14 | 4 | 1 | 1 | 0 | 0 | 8 |
| Sniper_Action_Reinforced | 14 | 4 | 1 | 1 | 0 | 0 | 8 |
| Sniper_Ballistics_HeavyBarrel | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Ballistics_HighVelocity | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Ballistics_MatchBarrel | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Caliber_762NATO | 7 | 2 | 0 | 0 | 0 | 0 | 4 |
| Sniper_Caliber_762NATO_AP | 7 | 2 | 0 | 0 | 0 | 0 | 4 |
| Sniper_Caliber_762NATO_Supersonic | 7 | 2 | 0 | 0 | 0 | 0 | 4 |
| Sniper_Caliber_762Sniper | 5 | 2 | 1 | 0 | 0 | 0 | 3 |
| Sniper_Caliber_762Sniper_AP | 5 | 2 | 1 | 0 | 0 | 0 | 3 |
| Sniper_Caliber_762Sniper_Supersonic | 5 | 2 | 1 | 0 | 0 | 0 | 3 |
| Sniper_Marksman_Benchrest | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Marksman_FieldMarksman | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Marksman_SnapShooter | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Stock_AdjustableStock | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Stock_LightweightStock | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Sniper_Stock_PrecisionStock | 14 | 4 | 1 | 1 | 0 | 0 | 7 |
| Stock_Lightweight | 34 | 5 | 3 | 0 | 2 | 1 | 2 |
| Stock_Marksman | 23 | 5 | 2 | 0 | 1 | 1 | 1 |
| Stock_Stabilized | 34 | 5 | 3 | 0 | 2 | 1 | 2 |
| Stock_Tactical | 11 | 0 | 1 | 0 | 1 | 0 | 1 |

## Anhang D · Upgrade-Listen je Setup mit OXA-Projektion

Verglichen werden die expliziten UpgradePrototypeSIDs in den CFGs, keine simulierte Engine-Auswertung. Angegeben sind die Zeilen der Setup-Blöcke und die in der Projektion fehlenden Werte. Bei gleicher Liste können weitere Felder abweichen.

| Ohne / mit Patch | Setup | Anzahl vorher → nachher | In OXA entfallen |
|---|---|---|---|
| F37:7 / F14:7 | GunAK74_ST | 33 → 31 | GunAK74_Upgrade_Attachment_SinMuz, GunAK74_Upgrade_Attachment_Offset_Stock |
| F37:517 / F14:604 | GunAKU_PP | 30 → 28 | GunAKU_Upgrade_Attachment_AutMuz, GunAKU_Upgrade_Attachment_Offset_Stock |
| F37:1592 / F14:637 | GunAPB_HG | 27 → 26 | GunAPB_Upgrade_Attachment_Rail |
| F37:2172 / F14:668 | GunArevPrecise_AR_GS | 46 → 44 | GunArev_Upgrade_Attachment_Laser_HP, GunArev_Upgrade_Attachment_Offset_Stock |
| F37:210 / F14:717 | GunArev_ST_GS | 47 → 42 | GunArev_Upgrade_Attachment_AutMuz, GunArev_Upgrade_Attachment_SinMuz, GunArev_Upgrade_Attachment_Grip, GunArev_Upgrade_Attachment_Laser_HP, GunArev_Upgrade_Attachment_Offset_Stock |
| F37:625 / F14:1198 | GunBucket_PP | 38 → 35 | GunBucket_Upgrade_Attachment_AutMuz, GunBucket_Upgrade_Attachment_Laser_HP, GunBucket_Upgrade_Attachment_Offset_Stock |
| F37:1466 / F14:1238 | GunD12_SG | 41 → 39 | GunD12_Upgrade_Attachment_Laser_HP, GunD12_Upgrade_Attachment_Offset_Stock |
| F37:263 / F14:1282 | GunDnipro_ST | 39 → 35 | GunDnipro_Upgrade_Attachment_SinMuz, GunDnipro_Upgrade_Attachment_AutMuz, GunDnipro_Upgrade_Attachment_Laser_HP, GunDnipro_Upgrade_Attachment_Offset_Stock |
| F37:1135 / F14:2002 | GunFora230_PP_GS | 33 → 29 | GunFora230_Upgrade_Attachment_SinMuz, GunFora230_Upgrade_Attachment_Laser, GunFora230_Upgrade_Attachment_Laser_HP, GunFora230_Upgrade_Attachment_Offset_Stock |
| F37:46 / F14:2036 | GunFora_ST | 34 → 29 | GunFora_Upgrade_Attachment_SinMuz, GunFora_Upgrade_Attachment_AutMuz, GunFora_Upgrade_Attachment_Laser, GunFora_Upgrade_Attachment_Laser_HP, GunFora_Upgrade_Attachment_Offset_Stock |
| F37:2224 / F14:2070 | GunG37V2_ST | 35 → 33 | GunG37_Upgrade_Attachment_Laser_HP, GunG37_Upgrade_Attachment_Offset_Stock |
| F37:86 / F14:2108 | GunG37_ST | 38 → 33 | GunG37_Upgrade_Attachment_SinMuz, GunG37_Upgrade_Attachment_AutMuz, GunG37_Upgrade_Attachment_Laser, GunG37_Upgrade_Attachment_Laser_HP, GunG37_Upgrade_Attachment_Offset_Stock |
| F37:1960 / F14:2146 | GunGP3A_DMR_GS | 50 → 46 | GunGP3A_Upgrade_Attachment_SinMuz, GunGP3A_Upgrade_Attachment_AutMuz, GunGP3A_Upgrade_Attachment_Laser_HP, GunGP3A_Upgrade_Attachment_Offset_Stock |
| F37:2265 / F14:2197 | GunGonta_SP_GS | 34 → 33 | GunThreeLine_Upgrade_Attachment_SinMuz |
| F37:308 / F14:2235 | GunGrim_ST | 38 → 34 | GunGrim_Upgrade_Attachment_SinMuz, GunGrim_Upgrade_Attachment_AutMuz, GunGrim_Upgrade_Attachment_Laser_HP, GunGrim_Upgrade_Attachment_Offset_Stock |
| F37:2015 / F14:2274 | GunGvintar_ST | 38 → 36 | GunGvintar_Upgrade_Attachment_Laser_HP, GunGvintar_Upgrade_Attachment_Offset_Stock |
| F37:765 / F14:3004 | GunIntegral_PP | 36 → 31 | GunIntegral_Upgrade_Attachment_SinMuz, GunIntegral_Upgrade_Attachment_AutMuz, GunIntegral_Upgrade_Attachment_Grip, GunIntegral_Upgrade_Attachment_Laser_HP, GunIntegral_Upgrade_Attachment_Offset_Stock |
| F37:166 / F14:3040 | GunKharod_ST | 38 → 34 | GunKharod_Upgrade_Attachment_AutMuz, GunKharod_Upgrade_Attachment_Grip, GunKharod_Upgrade_Attachment_Laser, GunKharod_Upgrade_Attachment_Laser_HP |
| F37:1654 / F14:3079 | GunKora_HG | 22 → 22 | gleich |
| F37:352 / F14:3106 | GunLavina_ST | 37 → 33 | GunLavina_Upgrade_Attachment_Laser, GunLavina_Upgrade_Attachment_Rail, GunLavina_Upgrade_Attachment_Laser_HP, GunLavina_Upgrade_Attachment_Offset_Stock |
| F37:1314 / F14:3144 | GunM10_HG | 24 → 24 | gleich |
| F37:130 / F14:3173 | GunM16_ST | 30 → 28 | GunM16_Upgrade_Attachment_Grip, GunM16_Upgrade_Attachment_Offset_Stock |
| F37:1822 / F14:3206 | GunM701_SP | 41 → 37 | GunM701_Upgrade_Attachment_SinMuz, GunM701_Upgrade_Barrel_3_2, GunM701_Upgrade_Attachment_Laser_HP, GunM701_Upgrade_Attachment_Offset_Stock |
| F37:1395 / F14:3248 | GunM860_SG | 27 → 25 | GunM860_Upgrade_Attachment_Laser_HP, GunM860_Upgrade_Attachment_Offset_Stock |
| F37:1777 / F14:3278 | GunMark_SP | 40 → 37 | GunMark_Upgrade_Attachment_SinMuz, GunMark_Upgrade_Attachment_Laser_HP, GunMark_Upgrade_Attachment_Offset_Stock |
| F37:2304 / F14:3320 | GunNightStalker_HG | 22 → 22 | gleich |
| F37:1371 / F14:3347 | GunObrez_SG | 19 → 19 | gleich |
| F37:2331 / F14:3371 | GunPKP_Korshunov_MG_GS | 28 → 28 | gleich |
| F37:2058 / F14:3404 | GunPKP_MG | 29 → 29 | gleich |
| F37:1548 / F14:3438 | GunPM_HG | 16 → 16 | gleich |
| F37:1512 / F14:3459 | GunRam2_SG | 31 → 28 | GunRam2_Upgrade_Attachment_Laser, GunRam2_Upgrade_Attachment_Laser_HP, GunRam2_Upgrade_Attachment_Offset_Stock |
| F37:1624 / F14:3492 | GunRhino_HG | 25 → 25 | gleich |
| F37:1868 / F14:3522 | GunSKP_DMR_GS | 46 → 46 | gleich |
| F37:1427 / F14:3573 | GunSPSA_SG | 34 → 32 | GunSPSA_Upgrade_Attachment_Laser_HP, GunSPSA_Upgrade_Attachment_Offset_Stock |
| F37:1681 / F14:3610 | GunSVDM_SP | 37 → 33 | GunSVDM_Upgrade_Attachment_SinMuz, GunSVDM_Upgrade_Barrel_3_2, GunSVDM_Upgrade_Attachment_Laser_HP, GunSVDM_Upgrade_Attachment_Offset_Stock |
| F37:1723 / F14:3648 | GunSVU_SP | 49 → 45 | GunSVU_Upgrade_Attachment_SinMuz, GunSVU_Upgrade_Barrel_3_2, GunSVU_Upgrade_Attachment_Laser_HP, GunSVU_Upgrade_Attachment_Offset_Stock |
| F37:1343 / F14:3698 | GunTOZ_SG | 23 → 23 | gleich |
| F37:1919 / F14:3726 | GunThreeLine_SP_GS | 36 → 34 | GunThreeLine_Upgrade_Attachment_SinMuz, GunThreeLine_Upgrade_Attachment_Offset_Stock |
| F37:2364 / F14:3765 | GunUDP_Deadeye_HG | 18 → 18 | gleich |
| F37:1569 / F14:3788 | GunUDP_HG | 18 → 17 | GunUDP_Upgrade_Attachment_Laser |
| F37:395 / F14:4352 | GunViper_PP | 31 → 29 | GunViper_Upgrade_Attachment_Laser_HP, GunViper_Upgrade_Attachment_Offset_Stock |
| F37:958 / F14:4990 | GunZubr_PP | 42 → 38 | GunZubr_Upgrade_Attachment_SinMuz, GunZubr_Upgrade_Attachment_AutMuz, GunZubr_Upgrade_Attachment_Laser_HP, GunZubr_Upgrade_Attachment_Offset_Stock |
| F37:2387 / F14:5033 | Gun_Cavalier_SR_GS | 42 → 38 | GunM701_Upgrade_Attachment_SinMuz, GunM701_Upgrade_Barrel_3_2, GunM701_Upgrade_Attachment_Laser_HP, GunM701_Upgrade_Attachment_Offset_Stock |
| F37:2434 / F14:5076 | Gun_Combatant_AR_GS | 34 → 32 | GunAK74_Upgrade_Attachment_SinMuz, GunAK74_Upgrade_Attachment_Offset_Stock |
| F37:2474 / F14:5113 | Gun_Decider_AR_GS | 35 → 30 | GunFora_Upgrade_Attachment_SinMuz, GunFora_Upgrade_Attachment_AutMuz, GunFora_Upgrade_Attachment_Laser, GunFora_Upgrade_Attachment_Laser_HP, GunFora_Upgrade_Attachment_Offset_Stock |
| F37:2515 / F14:5148 | Gun_Drowned_AR_GS | 34 → 32 | GunAK74_Upgrade_Attachment_SinMuz, GunAK74_Upgrade_Attachment_Offset_Stock |
| F37:2555 / F14:5185 | Gun_Encourage_HG_GS | 28 → 27 | GunAPB_Upgrade_Attachment_Rail |
| F37:2588 / F14:5217 | Gun_GStreet_HG_GS | 25 → 25 | gleich |
| F37:2618 / F14:5247 | Gun_Kaimanov_HG_GS | 17 → 17 | gleich |
| F37:2640 / F14:5269 | Gun_Krivenko_HG_GS | 19 → 18 | GunUDP_Upgrade_Attachment_Laser |
| F37:2664 / F14:5292 | Gun_Lummox_AR_GS | 34 → 32 | GunAK74_Upgrade_Attachment_SinMuz, GunAK74_Upgrade_Attachment_Offset_Stock |
| F37:2704 / F14:5329 | Gun_Lynx_SR_GS | 38 → 34 | GunSVDM_Upgrade_Attachment_SinMuz, GunSVDM_Upgrade_Barrel_3_2, GunSVDM_Upgrade_Attachment_Laser_HP, GunSVDM_Upgrade_Attachment_Offset_Stock |
| F37:2747 / F14:5368 | Gun_Merc_AR_GS | 39 → 37 | GunGvintar_Upgrade_Attachment_Laser_HP, GunGvintar_Upgrade_Attachment_Offset_Stock |
| F37:2791 / F14:5410 | Gun_Partner_SR_GS | 39 → 36 | GunMark_Upgrade_Attachment_SinMuz, GunMark_Upgrade_Attachment_Laser_HP, GunMark_Upgrade_Attachment_Offset_Stock |
| F37:2835 / F14:5451 | Gun_Predator_SG_GS | 27 → 25 | GunM860_Upgrade_Attachment_Laser_HP, GunM860_Upgrade_Attachment_Offset_Stock |
| F37:2867 / F14:5481 | Gun_RatKiller_SMG_GS | 41 → 37 | GunZubr_Upgrade_Attachment_Laser, GunZubr_Upgrade_Attachment_Rail, GunZubr_Upgrade_Attachment_SinMuz, GunZubr_Upgrade_Attachment_Laser_HP |
| F37:2913 / F14:5523 | Gun_S15_AR | 38 → 35 | GunGrim_Upgrade_Attachment_AutMuz, GunGrim_Upgrade_Attachment_Laser_HP, GunGrim_Upgrade_Attachment_Offset_Stock |
| F37:2957 / F14:5563 | Gun_SOFMOD_AR_GS | 31 → 29 | GunM16_Upgrade_Attachment_Grip, GunM16_Upgrade_Attachment_Offset_Stock |
| F37:2994 / F14:5597 | Gun_Shakh_SMG_GS | 31 → 29 | GunViper_Upgrade_Attachment_Laser_HP, GunViper_Upgrade_Attachment_Offset_Stock |
| F37:3030 / F14:5631 | Gun_Sharpshooter_AR_GS | 31 → 30 | GunM16_Upgrade_Attachment_Grip |
| F37:3101 / F14:5666 | Gun_Sledgehammer_SG_GS | 34 → 32 | GunSPSA_Upgrade_Attachment_Laser_HP, GunSPSA_Upgrade_Attachment_Offset_Stock |
| F37:3140 / F14:5703 | Gun_Sotnyk_AR_GS | 30 → 28 | GunDnipro_Upgrade_Attachment_Laser_HP, GunDnipro_Upgrade_Attachment_Offset_Stock |
| F37:3176 / F14:5736 | Gun_Spitfire_SMG_GS | 30 → 28 | GunAKU_Upgrade_Attachment_AutMuz, GunAKU_Upgrade_Attachment_Offset_Stock |
| F37:3211 / F14:5769 | Gun_Spitter_SMG_GS | 38 → 35 | GunBucket_Upgrade_Attachment_AutMuz, GunBucket_Upgrade_Attachment_Laser_HP, GunBucket_Upgrade_Attachment_Offset_Stock |
| F37:3254 / F14:5809 | Gun_Star_HG_GS | 17 → 17 | gleich |
| F37:3276 / F14:5831 | Gun_Tank_MG_GS | 30 → 30 | gleich |
| F37:3311 / F14:5866 | Gun_Texas_SG_GS | 31 → 29 | GunRam2_Upgrade_Attachment_Laser, GunRam2_Upgrade_Attachment_Offset_Stock |
| F37:3347 / F14:5900 | Gun_Trophy_AR_GS | 37 → 33 | GunLavina_Upgrade_Attachment_Laser, GunLavina_Upgrade_Attachment_Laser_HP, GunLavina_Upgrade_Attachment_Rail, GunLavina_Upgrade_Attachment_Offset_Stock |
| F37:3390 / F14:5938 | Gun_Unknown_AR_GS | 31 → 29 | GunM16_Upgrade_Attachment_Grip, GunM16_Upgrade_Attachment_Offset_Stock |
| F37:3427 / F14:5972 | Gun_Whip_SR_GS | 50 → 46 | GunSVU_Upgrade_Attachment_SinMuz, GunSVU_Upgrade_Barrel_3_2, GunSVU_Upgrade_Attachment_Laser_HP, GunSVU_Upgrade_Attachment_Offset_Stock |
| F29:7 / F08:7 | GunAK9_ST_GS | 32 → 31 | GunAK74_Upgrade_Attachment_Offset_Stock |
| F29:45 / F08:43 | GunArevLight_AR_GS | 47 → 43 | GunArev_Upgrade_Attachment_SinMuz, GunArev_Upgrade_Attachment_Grip, GunArev_Upgrade_Attachment_Laser_HP, GunArev_Upgrade_Attachment_Offset_Stock |
| F29:98 / F08:91 | GunClapper_SG_GS | 26 → 25 | GunM860_Upgrade_Attachment_Laser_HP |
| F29:173 / F08:121 | GunDniproDuty_ST | 37 → 35 | GunDnipro_Upgrade_Attachment_SinMuz, GunDnipro_Upgrade_Attachment_Laser_HP |
| F29:216 / F08:161 | GunFallschirmjager_DMR_GS | 50 → 48 | GunGP3A_Upgrade_Attachment_Laser_HP, GunGP3A_Upgrade_Attachment_Offset_Stock |
| F29:271 / F08:214 | GunHSG72_DMR_GS | 47 → 45 | GunGP3A_Upgrade_Attachment_Laser_HP, GunGP3A_Upgrade_Attachment_Offset_Stock |
| F29:323 / F08:264 | GunKharodFreedom_ST | 38 → 36 | GunKharod_Upgrade_Attachment_Laser_HP, GunKharod_Upgrade_Attachment_Offset_Stock |
| F29:407 / F08:305 | GunSVU_CQB_SP | 47 → 46 | GunSVU_Upgrade_Attachment_Laser_HP |
| F29:459 / F08:356 | GunTundra_DMR_GS | 43 → 43 | gleich |
| F29:507 / F08:404 | GunWarszawa_AR_GS | 41 → 38 | GunArev_Upgrade_Attachment_Grip, GunArev_Upgrade_Attachment_Laser_HP, GunArev_Upgrade_Attachment_Offset_Stock |
| F18:7 / F07:9 | Gun_Gabion_AR_GS | 37 → 33 | GunLavina_Upgrade_Attachment_Laser, GunLavina_Upgrade_Attachment_Rail, GunLavina_Upgrade_Attachment_Laser_HP, GunLavina_Upgrade_Attachment_Offset_Stock |
| F18:50 / F07:48 | Gun_Logarithm_SMG_GS | 33 → 30 | GunIntegral_Upgrade_Attachment_Grip, GunIntegral_Upgrade_Attachment_Laser_HP, GunIntegral_Upgrade_Attachment_Offset_Stock |
| F18:88 / F07:84 | Gun_Monolit_AR_GS | 30 → 28 | GunM16_Upgrade_Attachment_Grip, GunM16_Upgrade_Attachment_Offset_Stock |
| F18:124 / F07:118 | Gun_Monolit_HG_GS | 15 → 15 | gleich |
| F18:144 / F07:139 | Gun_Monolit_SG_GS | 27 → 25 | GunM860_Upgrade_Attachment_Laser_HP, GunM860_Upgrade_Attachment_Offset_Stock |
| F18:176 / F07:170 | Gun_Zvirolov_SR_GS | 39 → 36 | GunM701_Upgrade_Attachment_SinMuz, GunM701_Upgrade_Barrel_3_2, GunM701_Upgrade_Attachment_Offset_Stock |
| F21:7 / F09:9 | Gun_Veteran_AR_GS | 36 → 35 | GunGvintar_Upgrade_Attachment_Offset_Stock |
| F24:7 / F10:9 | Gun_Margach_SG_GS | 39 → 37 | GunD12_Upgrade_Attachment_Laser_HP, GunD12_Upgrade_Attachment_Offset_Stock |
| F24:51 / F10:52 | Gun_ModelSpecial_HG_GS | 23 → 23 | gleich |
| F24:79 / F10:81 | Gun_Novator_AR_GS | 32 → 29 | GunFora_Upgrade_Attachment_Laser, GunFora_Upgrade_Attachment_Laser_HP, GunFora_Upgrade_Attachment_Offset_Stock |
| F24:117 / F10:116 | Gun_SMGMonolith_SMG_GS | 30 → 28 | GunViper_Upgrade_Attachment_Laser_HP, GunViper_Upgrade_Attachment_Offset_Stock |

## Anhang E · Weitere OXA-Überlagerungen

| F37 / F14 | CompatibleAttachments | Anzahl vorher → nachher |
|---|---|---|
| 517 / 43 | GunAKU_PP | 8 → 56 |
| 625 / 764 | GunBucket_PP | 9 → 42 |
| 1135 / 1322 | GunFora230_PP_GS | 12 → 55 |
| 765 / 2315 | GunIntegral_PP | 13 → 59 |
| 395 / 3810 | GunViper_PP | 8 → 54 |
| 958 / 4386 | GunZubr_PP | 12 → 57 |

F32 ergänzt eine vorhandene Liste, F11 liefert die OXA-Liste. Vergleich nur der expliziten BPRUE-Konversionsziele.

| F32 / F11 | Attachment | Basis-Ergänzung | Im OXA-Patch |
|---|---|---|
| 20 / 7 | EN_ColimScope_1 | BPRUE_GunBucket_Pistol_PP | BPRUE_GunBucket_Pistol_PP |
| 7 / 16 | EN_GoloScope_1 | BPRUE_GunIntegral_Pistol_PP, BPRUE_GunViper_Pistol_PP | BPRUE_GunIntegral_Pistol_PP |
| 39 / 25 | EN_Silen_2 | BPRUE_GunIntegral_Pistol_PP, BPRUE_GunViper_Pistol_PP | BPRUE_GunIntegral_Pistol_PP |
| 14 / 32 | EN_X2Scope_1 | BPRUE_GunIntegral_Pistol_PP | BPRUE_GunIntegral_Pistol_PP |
| 71 / 41 | GunAK_MagPaired | BPRUE_GunAKU_Pistol_PP | BPRUE_GunAKU_Pistol_PP |
| 77 / 49 | GunBucket_MagIncreased | BPRUE_GunBucket_Pistol_PP | BPRUE_GunBucket_Pistol_PP |
| 83 / 56 | GunIntegral_MagIncreased | BPRUE_GunIntegral_Pistol_PP | BPRUE_GunIntegral_Pistol_PP |
| 65 / 63 | GunViper_MagIncreased | BPRUE_GunViper_Pistol_PP | BPRUE_GunViper_Pistol_PP |
| 89 / 70 | GunZubr_MagIncreased | BPRUE_GunZubr_Pistol_PP | BPRUE_GunZubr_Pistol_PP |
| 26 / 77 | RU_ColimScope_1 | BPRUE_GunAKU_Pistol_PP, BPRUE_GunZubr_Pistol_PP | BPRUE_GunZubr_Pistol_PP |
| 46 / 86 | RU_Silen_1 | BPRUE_GunBucket_Pistol_PP, BPRUE_GunFora230_Pistol_PP, BPRUE_GunZubr_Pistol_PP | BPRUE_GunBucket_Pistol_PP, BPRUE_GunFora230_Pistol_PP, BPRUE_GunZubr_Pistol_PP |
| 59 / 95 | RU_Silen_2 | BPRUE_GunAKU_Pistol_PP | BPRUE_GunAKU_Pistol_PP |
| 33 / 102 | RU_X2Scope_1 | BPRUE_GunZubr_Pistol_PP | BPRUE_GunZubr_Pistol_PP |
