# UE-010 · Entwicklungsarchitektur von BPRUpgradesExpanded

**Stand 25.12.2026** · `feature/edition-consolidation` · [untersuchter Commit 0461ee59aa51ba5b982e70872af572fb6978552c](https://github.com/moritzstrobel/BPRUpgradesExpanded/tree/0461ee59aa51ba5b982e70872af572fb6978552c)

**Empfehlung für Moritz.** Das gemeinsame Modell, die vorhandenen Generatoren und Prüfungen weiterverwenden. Vor selbstständigen Produktionsläufen braucht Codex einen eindeutigen Einstieg, nachvollziehbare Schreibbereiche und aktuelle Nachweise. Für UE-011 genügt zunächst ein projektspezifischer Skill. UE-012 sollte mit einem reproduzierbaren Vergleich der vorhandenen Ausgaben beginnen. Ein Neubau der Generatoren ist unbegründet.

Die Abnahme von [UE-006](UE-006-Editionsanalyse.md) präzisiert die dort noch offenen Varianten. BPRUE Main enthält Core, DLC1, Deluxe, PreOrder und Ultimate. BPRUE Armor ist ein eigenständiges optionales Modul. BPRUE OXA Compatibility Patch bleibt separat und optional. Drei Downloads lassen die Anzahl interner PAKs offen. DLC-Ladebereiche, SIDs, Spieler-Items, angewendete Upgrades und bestehende Funktionen erhalten. Keine Funktionserweiterung.

## 1. Was heute verlässlich ableitbar ist

Im Checkout fehlen AGENTS.md, lokale Skills und ein eigener Agenteneinstieg. Die [README](README.md) beschreibt den Einsatz direkt im Content-Verzeichnis des ZoneKit-Plugins. Alle Pfade sind relativ dazu, ohne weiteres `Content/`. Ein normaler Git-Klon belegt keine installierte ZoneKit-Umgebung. Dokumentation außerhalb der Spieldaten halten. Die 76 versionierten UAssets verteilen sich auf GameLite (60), Quests und Shakes (je 7), Localization und das Plugin-Asset im Root (je 1). Eine Liste von CFGs allein beschreibt keinen vollständigen Cook.

| Bereich | Führende Eingaben und Transformation | Ausgabe und Grenze |
| --- | --- | --- |
| Waffen | [Klassenübersicht](Python/CFGGenerators/README.md), sechs Klassen-JSONs und Python-Regeln. In Common ergänzen `specialization_module_catalog.json`, `shared_upgrades.py`, `shared_effects.py` sowie Unique-Register und Signaturen das Modell. | [generate_all_cfg.py](Python/generate_all_cfg.py) baut das gemeinsame Modell. `GameLite/GameData` enthält Patches, `GameLite/ModGameData/BPRUpgradesExpanded` eigene Prototypen. Generierte CFGs über ihre Quellen ändern. |
| Layout und Registrierungen | [UpgradeBuildModel](Python/CFGGenerators/Common/upgrade_build_model.py), `vanilla_upgrade_layout.py`, `apply_module_layout.py`, [Renderer](Python/CFGGenerators/Common/upgrade_renderers.py) und `technician_support.py`. VanillaReference liefert geerbte Daten. | Upgrade, GeneralSetup, Effekte, Techniker und SectionSettings gemeinsam verfolgen. `build_model(apply_layout=False)` liefert das Ausgangsmodell für Packs vor dem finalen Basislayout. |
| DLC und Editionen | `dlc_weapons.json` und `dlc_signatures.json` über `dlc_weapon_modules.py`, `edition_weapons.json` über `edition_weapon_modules.py`. Layout je Pack. | `GameLite/DLCGameData/DLC1` und `Editions/GameLite/DLCGameData/{Deluxe,PreOrder,Ultimate}`. Basis-NPC-Patch berücksichtigt DLC, Editionen haben einen eigenen NPC-Patch in GameData. Diese Pfade beim Zusammenstellen von Main bewahren. |
| SMG-Konversion | [Vertrag](Python/CFGGenerators/SMGs/README.md), `pistol_conversion_variants.py`, `smg_conversion_attachments.py` und Klassenregeln. Für Händler existiert [ein separater Generator](Python/CFGGenerators/SMGs/trader_conversion_kits.py). | Eigene Waffen-SID mit geerbtem GeneralSetup und Pistol-Slot. Geklonte Setups verursachten Laufzeitprobleme. Whitelists, Aliase, Quest- und Attachment-CFGs separat prüfen. Der zentrale Lauf ruft den Händlergenerator für `DynamicItemGenerator_patch_BPRUE.cfg` nicht auf. |
| Armor | [Generator](Python/CFGGenerators/Armor/generate_armor_upgrades.py) liest `armor_signatures.json`, `armor_modules.json`, `armor_content_packs.json`, Referenzen und drei Analyseberichte. | `Armor/GameLite` mit vier Basis- und drei Editionspatches. `armor.main()` läuft auch im zentralen Durchgang. Die Wahlfreiheit beim Download bedeutet keine isolierte Generierung. |
| OXA | [Ablauf](Python/OXA/generate_all_oxa.py) startet standardmäßig die Basisgenerierung, dann Inventar und Bäume, Konfliktanalyse, Basiskompatibilität, OXA-Waffen, Editionsprojektionen und beide Validatoren. | `Python/VanillaReference/OxaData` ist ein Mod-Snapshot. [Konfliktanalyse](Python/Analysis/analyze_oxa_conflicts.py) trennt ihn von Vanilla. `oxa_conflicts.json` steuert den [Basisgenerator](Python/CFGGenerators/Common/generate_oxa_compat.py). Editionsarrays hängen von dessen Ausgabe in `Compat/OXA/GameLite` ab. |

**Wichtige Reihenfolge.** In [AnalysisArmor](Python/AnalysisArmor/) erzeugt `classify_armor.py` die Klassifikation. `analyze_armor_upgrades.py` benötigt sie und schreibt u. a. `armor_upgrade_mapping.json` und `armor_upgrade_details.json`. Alle drei Dateien sind Build-Eingaben. Nach Referenzwechsel deren Herkunft prüfen, bevor der zentrale Generator sie liest. `report_armor_module_balance.py` dient der Auswertung. Für OXA ist `--skip-base` nur mit nachweislich passenden CFGs sinnvoll. `--no-validate` überspringt Prüfungen und liefert keinen Freigabenachweis.

## 2. Notwendige Modernisierung

### N1 · Tatsächliche Schreibziele kenntlich machen

Der zentrale Lauf schreibt schrittweise und entfernt alte Dateien über `_remove_independent_dlc_output` und `_remove_obsolete_bprue_effect_ui_patch`. Ein späterer Fehler kann Teilergebnisse hinterlassen. Die Armor-Pfadprüfung folgt in `main()` erst **nach** den Schreibzugriffen. Vor dem ersten Schreiben sämtliche Ziele einschließlich Löschungen und modulübergreifender Folgen prüfen. Bei unklarer Herkunft, lokalen Änderungen im Ziel oder fehlenden Inputs anhalten. Nach Fehlern Diff sichern und auswerten, keine automatische Bereinigung.

- [SMG-Einzelstart](Python/CFGGenerators/SMGs/generate_smg_upgrades.py) würde zusätzlich `BPRUE_SMGUpgradePrototypes.cfg` und `WeaponGeneralSetupPrototypes_patch_BPRUE_SMGModules.cfg` erzeugen. Beide fehlen im untersuchten Baum. Klassenfunktionen weiter als Bibliothek verwenden. Einzelstarts zunächst als Sonderwege markieren.
- [generate_shared_specializations.py](Python/CFGGenerators/Common/generate_shared_specializations.py) hat vier eigene Ziele. Im [Effektverzeichnis](GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/) enthält `BPRUE_SharedSpecializationEffectPrototypes.cfg` 15 Definitionen, die zentrale `BPRUE_SharedEffectPrototypes.cfg` 20. 14 SIDs haben identische Blöcke. Nur die erste Datei enthält `BPRUE_Shared_ArmorPiercingPenalty20Effect`. Vor einer Bereinigung Referenzen, Paketinhalt und Altspielstände prüfen. Keine Datei pauschal entfernen.
- Der Kopf von [BPRUE_CameraShakePrototypes.cfg](GameLite/ModGameData/BPRUpgradesExpanded/CameraShakePrototypes/BPRUE_CameraShakePrototypes.cfg) nennt `Python/Config/weapon_progression.json` und `generate_camera_shakes.py`. Beide fehlen im Stand. Auch die Root- und Python-README nennen das fehlende Config-Verzeichnis. Ausgabe schützen, Ursprung bei Bedarf mit Moritz klären. Keine Rekonstruktion aus der CFG. Auch ein fehlender Generatorhinweis beweist keine manuelle Pflege, etwa beim Armor-Upgradefragment.
- Die [Armor-Anleitung](Python/CFGGenerators/Armor/README.md) beschreibt `armor_upgrades.json` als geplante Quelle. Der aktive Generator verwendet die oben genannten Dateien. Die [Packaging-Notiz](Packaging/Armor/README.md) kündigt das bereits vorhandene Skript an. Beide Texte am tatsächlichen Einstieg ausrichten.

### N2 · Prüfberichte an den untersuchten Stand binden

Die gespeicherten [DLC-](Python/Analysis/Reports/dlc_output_audit.json) und [Editionsaudits](Python/Analysis/Reports/edition_output_audit.json) melden jeweils null Fehler. Ihre Mengen passen nicht durchgehend zum Checkout.

| Pack | DLC-Audit | Editionsaudit | Aktuelle Upgrade-CFG |
| --- | ---: | ---: | ---: |
| DLC1 | 217 | – | 246 |
| Deluxe | 102 | 104 | 104 |
| PreOrder | 17 | 20 | 23 |
| Ultimate | 63 | 61 | 61 |

Nachzählung je `UpgradePrototypes_patch_BPRUE.cfg` im jeweiligen DLCGameData-Pack anhand der Zeilen mit drei Leerzeichen und `BaseCost = `. Der Renderer setzt das Feld pro Upgrade, Templates bleiben außen vor. Das heutige DLC-Register enthält nur zwölf DLC1-Waffen, das Editionsregister elf weitere. Die Berichte nicht addieren. Die Abweichung belegt veraltete Nachweise, die Ursache einer möglichen Produktabweichung bleibt offen.

[Audit DLC](Python/Analysis/audit_dlc_outputs.py) und [Audit Editions](Python/Analysis/audit_edition_outputs.py) rendern Sollwerte, vergleichen Ausgaben und schreiben Berichte, auch vor einem Fehlerabbruch. Bei UE-012 zuerst unveränderte Referenz sichern, dann in freigegebener Umgebung je Prüfziel Eingabestand, Referenzversion, Befehl, Exitcode und Diff erfassen. Erst danach kontrolliert regenerieren und den zweiten Lauf auf identischen Inhalt prüfen. Keine alten Berichte im Research überschreiben.

### N3 · Localization und Assetgrenze präzisieren

Die [Anleitung](Python/Localization/README.md) nennt EN/RU sowie manuelle Dateilisten und lässt Armor aus. [Upsert](Python/Localization/generate_localization_upsert.py) und [Validator](Python/Localization/validate_localization.py) erkennen `*_Localization.json` dynamisch und verlangen English, Russian und ChineseSimplified. Statisch gezählt wurden 13 Dateien mit 529 eindeutigen SIDs und je 529 belegten Sprachwerten. `import_contributed_language.py` verändert die JSON-Quellen.

Der Upsert benötigt Unreal, ein vorhandenes Strukturelement und speichert `/BPRUpgradesExpanded/Localization/L_BPRUpgradesExpanded`. Erst nach konkreter Freigabe am Hauptrechner aktualisieren, neu laden, [Snapshot exportieren](Python/Localization/export_localization_asset_snapshot.py) und Validator mit aktuellem Snapshot auswerten. Der gespeicherte [Audit](Python/Analysis/Reports/localization_audit.json) meldet null Fehler. Er beweist keinen aktuellen Assetstand. Der CFG-Scan umfasst GameLite, Armor und Editions. OXA fehlt in `cfg_roots`. OXA-Referenzen gesondert nachweisen oder fehlenden Bedarf belegen.

### N4 · Verpackung und Produktentscheidungen trennen

Die vier PowerShell-Skripte verwenden UnrealPak, Staging, Erzeugung und Listenprüfung. Vorhandenes Staging und Ziel-PAKs können entfernt werden. Vor Aufruf Werkzeugpfad, Quellumfang und Zielverzeichnis prüfen.

| Bestehender Einstieg | Besonderheit für UE-012 |
| --- | --- |
| [DLC1](Packaging/DLC1/build_dlc1_pak.ps1) | Nimmt auch ein vorhandenes lokales `Packaging/DLC1/generated` auf. Zusätzliche Einträge und Zielkollisionen vorab prüfen. |
| [Editions](Packaging/Editions/build_editions_pak.ps1) | Drei Pack-Verzeichnisse und gemeinsamer NPC-Patch. Mount relativ zu `../../../Stalker2/Content` erhalten. |
| [Armor](Packaging/Armor/build_armor_pak.ps1) | Sieben Pflichtdateien, rekursive Aufnahme und Ermittlung des tatsächlichen Mounts. Optionale Dateien aus Main heraushalten. |
| [OXA](Packaging/OXA/build_oxa_compat_pak.ps1) | Prüft erwartete Einträge unter angenommener GameLite-Mountbasis. Bei geänderten gemeinsamen Pfaden tatsächlichen Mount gegenprüfen. |

Im Repository fehlt ein durchgängiger Nachweis vom Core-Cook bis zu drei fertigen Downloads. UE-012 sollte je Download Sollpfade einschließlich Cook-Anteilen, tatsächliche Einträge, unerwartete Extras, doppelte Ziele und Ladebereiche vergleichen. Die vier vorhandenen Skripte sind keine Vorgabe für die Zahl der PAKs. Die technische Aufteilung anhand von Cook und Installation testen.

- **UE-007** entscheidet vor dem produktiven Zusammenführen über die Vererbung von `BPRUE_DurabilityPerShotNeg15Effect` mit Moritz. In `BPRUE_EffectPrototypes.cfg` Zeile 245 steht `DurabilityPerShotTemplate`, im Sniper-Pendant Zeile 327 `[0]`. Effektive Werte und Referenzen vergleichen, keine Auswahl nach Ladereihenfolge. Produktausgaben sind Main und Armor.
- **UE-008** klärt OXA-Zielversion und Projektionen für Defender, SPSA Sniper und Silence. Gemäß UE-006 deckte die damalige Prüfung 99 von 102 Gruppen und elf Editionsprojektionen ab. Ein erfolgreicher Validator schließt bewusst ausgelassene Gruppen nicht ein. Produkt ist der optionale Patch.
- **UE-005** prüft Main mit und ohne Armor jeweils ohne OXA sowie mit Zielversion und Patch. Altspielstände, Items, angewendete Upgrades und UI prüfen. UE-009 benötigt anschließend die ausdrückliche Releasefreigabe.

## 3. Bewährte Bestandteile und sinnvolle Ergänzungen

**Beibehalten.** Modellvalidierung erkennt doppelte Upgrade-SIDs, fehlende Setups, Effekte und Layoutprobleme. `validate_rendered_outputs` prüft Definitionen und Registrierungen auf Textebene. Die packbezogenen Audits ergänzen das durch gezieltere Prüfungen. Die beiden OXA-Validatoren [Basis](Python/Analysis/validate_oxa_compat.py) und [Editionen](Python/OXA/Analysis/validate_oxa_edition_compat.py) sowie der Abbruch der Pipeline bei Fehlern sind nützlich. Gemeinsame Renderer, deklarative Register, getrennte Modulwurzeln und UnrealPak-Listenprüfung erhalten.

**Sinnvoll bei konkretem Bedarf.** Kein eigenständiger Testbestand mit pytest/unittest oder versionierter CI-Workflow im Baum erkennbar. Kleine Regressionstests für doppelte Effekte über Dateigrenzen, fehlende Armor-Eingaben, unaufgelöste OXA-Gruppen und abweichende PAK-Mounts hätten hohen Nutzen. Als ersten Test einen vorhandenen Audit mit veralteter Kopie eines Outputs in isolierter Umgebung nachweislich fehlschlagen lassen. Gemeinsame UnrealPak-Suche und Mount-Prüfung nur dort zusammenziehen, wo identische Verträge belegt sind. Kein Frameworkwechsel erforderlich.

**Design und Produktionsvertrag trennen.** [BalancingReview](Python/Design/BalancingReview/README.md) basiert auf `develop` bei `e0f22937`. Vorschläge und durchgestrichene Testerhinweise sind keine Abnahmen. [Changelog](CHANGELOG.md) trennt implementierte Änderungen von Releases. Die [Release-Checkliste](Python/Design/BalancingReview/ReleaseValidationChecklist.md) enthält offene Spieltests, etwa Vintar-Altstände nach Klassenwechsel, Blocker in beiden Installationsreihenfolgen, Effektstapelung und Barrel-Hotspots. Diese Fälle als Prüfhistorie erhalten. Weder Layoutabstand im Code noch ein erfolgreicher Audit beweisen erreichbare UI-Elemente. Das Sollkonzept bleibt Gegenstand von UE-002 und UE-003.

## 4. Empfehlung für UE-011 und selbstständige Aufträge

| Ort | Inhalt |
| --- | --- |
| AGENTS.md im Produktionsroot | Kurzer Einstieg mit Content-Root, Auftrag und Git-Prüfung, führenden Quellen, geschützten Ausgaben und Referenzen, Modulgrenzen und Verweisen. Bei unbekannter Quelle, gefährdeten Änderungen oder ungeklärten Konflikten anhalten. ZoneKit-Importe, Asset-Erstellungen und Änderungen nur nach konkreter Freigabe. Release separat freigeben lassen. |
| Ein lokaler Skill `bprue-production` | Nach Auftrag den betroffenen Datenfluss auswählen, SID bis zur Quelle verfolgen, Schreibziele vorab nennen, zulässige Schritte auswählen, Diff und passende Prüfungen auswerten. Entscheidungszweige für Main, Armor, OXA, Localization und Paketierung. Bei rein lesender Arbeit keine schreibenden Audits oder Generatoren starten. Ergebnis mit Stand, Grenzen und offenen Tests übergeben. |
| Technische Dokumentation | Bestehende READMEs als Referenz für Datenmodell, Dateimatrix, Referenzversionen, Designbegründungen, Ausnahmen, Befehle, Nebenwirkungen, Prüfbeispiele und Mounts pflegen. Werte und lange Listen nur dort führen. Historische Berichte mit Stand belassen. |

Kein eigener Skill pro Verzeichnis. Keine Gun-Pack-Abläufe oder Kopie des Vault-Managements. Erst bei wiederkehrenden, klar unabhängigen Abläufen eine Trennung erwägen.

**Probe für die spätere Abnahme.** Ein Agent soll ausgehend von der PreOrder-CFG das Editionsregister, den Renderer und den veralteten Audit finden, die Abweichung 23 gegenüber 20 erklären und vor einer schreibenden Prüfung anhalten. Zweite Probe mit Armor, bei der die drei Report-Abhängigkeiten und alle betroffenen Ausgabeordner vor einem Lauf genannt werden. Damit lassen sich Anweisungen ohne Produktionsänderung prüfen.

**Einschätzung.** Lesende Recherche und Eingrenzung sind heute möglich. Unbeaufsichtigte Regeneration oder Paketierung ist wegen der genannten Seiteneffekte und uneindeutigen Nachweise noch nicht verlässlich. Empfohlene Reihenfolge nach Freigabe dieses Berichts ist zunächst die Orientierung aus UE-011, anschließend die Nachweise und Schutzprüfungen aus UE-012. Produktentscheidungen und neue Aufträge bleiben bei Moritz.

## 5. Prüfumfang und Grenzen

Statische Sichtung des Git-Baums, der Dokumente, Ein- und Ausgabepfade, Kontrollflüsse und gespeicherten Befunde. 60 Python-Dateien per AST und 64 JSON-Dateien syntaktisch gelesen, ausgewählte CFG-Blöcke und Sprachwerte nachgezählt. Kein Import der Projektmodule, keine Regeneration, keine schreibenden Audits, kein Build. Dieser Bericht ist die einzige Änderung im Produktionsrepository. ZoneKit, aktueller Localization-Assetabgleich, Cook, PAK-Mounts, Installation, Altspielstände und Laufzeitverhalten bleiben am Hauptrechner zu prüfen.
