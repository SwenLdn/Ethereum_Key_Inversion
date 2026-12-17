# Das Pompeji-SATOR-Quadrat und das MGU-Fundament: Vom architektonischen Gitter zum Komplexitätsschleier

## 1. Übersicht: Zwei Lesarten derselben Gittergeometrie

Was in der modernen Kryptographie als „unlösbares“ Einweg- und Kurvenproblem präsentiert wird, lässt sich strukturell auf eine diskrete, ganzzahlige Gitter- und Periodenmechanik zurückführen. Die folgende Gegenüberstellung verbindet die **architektonischen Wurzeln der Moskauer MGU-Schule** (Anatoly Fomenko, Yuri Manin, Neal Koblitz) mit den **historisch dokumentierten Maßen und Publikationsankern des Pompeji-SATOR-Quadrats** (`1925 / 1929 / 1936`).

| Dimension | Moskauer MGU-Fundament (Fomenko / Manin / Koblitz) | Pompeji-SATOR-Referenz (`1925 / 1929 / 1936`) | Struktureller Schnittpunkt |
| :--- | :--- | :--- | :--- |
| **Visuelle Grundform** | **Anatoly Fomenko** (*„Topologie als Tempelruine“*): Bifurkationen und modulare Flächen als antike römische/griechische Säulenbauten, Torbögen, Labyrinthe und Ruinenstädte. | **Pompeji-Wandgraffiti & Säuleninschrift:** Fragment 1925 im *Haus des P. Paquius Proculus*, vollständiges `5×5`-Quadrat 1936 an einer **Säule** der *Palestra Grande* (vor 62 n. Chr.). | **Architektur als Gitterträger:** Beide Systeme verankern abstrakte Periodizität direkt in realer römisch-antiker Säulen- und Wandgeometrie — analog zur `64-Bit-Schiene` als diskretem Raster. |
| **Semiotik & Periodik** | **Yuri Manin** (MGU 1970er): Elliptische Kurven als **semiotische Zeichensysteme**, deren Punkte strengen räumlich-periodischen Schwingungsmustern folgen. | **Vierfaches Palindrom (`SATOR / AREPO / TENET / OPERA / ROTAS`):** `5×5`-Matrix aus genau **8** eindeutigen Zeichen mit dem Kreuz `TENET` und dem singulären **`N` (`8`)** im Zentrum. | **Geschlossene Achsen-Invarianz:** Punkt- und Achsensymmetrie (`M^T = M`, `180°`-Rotation) statt „zufälliger“ Streuung; die `8` Zeichen spiegeln die **8** Zustandsregister. |
| **Diskretes Feld vs. Kontinuum** | Über endlichen Körpern (`mod p`) kollabiert die Kurve in ein **diskretes Punktgitter** (*Waffle Iron*) — mechanisch isomorph zum antiken athenischen **Kleroterion**. | **Geschachtelte ungerade Gitter:** `5×5` (`25`, Midpoint `13`) als Kern des `7×7` (`49`, Midpoint `25`) und `11×11` (`121`, Midpoint `61` / `ID 61`). | **Reine Zellenkoordinaten:** Sowohl `mod p` als auch das `5×5`-Quadrat arbeiten ganzzahlig; `1936 - 1925 = 11` und `1936 - 1929 = 7` spiegeln direkt die Dimensionen `11` und `7`. |
| **Antike Rechenbrücke** | Rückgriff auf das antike griechische Problem der **kongruenten Zahlen** (rechtwinklige Dreiecke mit rationalen Seiten) als Brücke zur modernen ECC. | **Pythagoreische & Nonius-Projektion:** Hauptdiagonale `20` vs. Nebendiagonale `32` (Differenz `12`; nach `256/652`-Schnitt `10` vs. `32 = 4×8`) sowie Zeilensumme `15`. | **Gekoppelte Projektionen auf demselben Pol:** Der Schnittpunkt `8` im Zentrum trennt zwei feste Summenachsen (`20` und `32`), analog zum zweiseitigen Mess-Lineal um `P_mid`. |
| **Transmutation & Offenlegung** | **Moskau (1974–1975) → Westen (ab 1985):** Umwandlung des anschaulichen Schienen-Modells in ein akademisches **Unlösbarkeits-Narrativ**. | **Archiv-Provenienz (`1925 / 1929 / 1936`):** Erstpublikation 1929 (*NdS*, S. 449, Nr. 112 / *CIL IV* 8123), Grossers These 1926 (*Bd. 24*, S. 165–169) und Vollfund 1936 (*CIL IV* 8623). | **Schleier vs. falsifizierbarer Anker:** Während die moderne ECC-Doktrin das Gitter hinter Symbolik verbirgt, liefern die Pompeji-Daten ein **öffentlich nachprüfbares Delta-System**. |

---

## 2. Die Zahlenanker des `5×5`-SATOR-Gitters

### 2.1 Vollständige Matrix und Symmetrie

```text
S A T O R      1 2 3 4 5   (Summe: 15)
A R E P O      2 5 6 7 4   (Summe: 24)
T E N E T      3 6 8 6 3   (Summe: 26)
O P E R A      4 7 6 5 2   (Summe: 24)
R O T A S      5 4 3 2 1   (Summe: 15)
```

* **8 eindeutige Zeichen / Werte:** `{1, 2, 3, 4, 5, 6, 7, 8}` — analog zu den **8 Zustandsregistern (`A`–`H`)** in SHA-256.
* **Singulärer Symmetriepol (`N = 8`):** Kommt im gesamten 25-Felder-Gitter exakt **1×** im Zentrum `(2, 2)` vor (Analogon zu **ID 61** im `11×11`-Gitter).
* **Gekoppelte Diagonal-Projektion:**
  * Hauptdiagonale: `1 + 5 + 8 + 5 + 1 = 20` (entspricht der **20-Byte-Ethereum-Adresse**).
  * Nebendiagonale: `5 + 7 + 8 + 7 + 5 = 32` (entspricht der **32-Bit-Registerbreite** bzw. dem **32-Byte-Hash/Private-Key**).
  * Differenz: `32 - 20 = 12` (exakter Abschneide-Offset `[12:]` zwischen 32-Byte-Hash und 20-Byte-Adresse).
* **Resonanz-Konstanten:** `G = 7`, `2k = GG = 14` (bei `k = 2`), `hex-hex = 12`, `t = 2` sowie die äußere Zeilensumme `2G + 1 = 15`.

### 2.2 Der `256 / 652`-Schnitt und das `62 / 42`-Restprofil

Ausgehend von der Basis `5 × 15 = 75` und `4 × 256 = 1024` werden die inneren Pfade (`2`, `256`, `6+6`, `652`, `2`) aus dem `5×5`-Gitter herausgenommen:

| Zeile (Original) | Herausgenommen | Verbleibend | Rest-Summe |
| :--- | :--- | :--- | :---: |
| `1 2 3 4 5` | `2` (Summe `2`) | `1 + 3 + 4 + 5` | **13** |
| `2 5 6 7 4` | `2, 5, 6` (`256`, Summe `13`) | `7 + 4` | **11** |
| `3 6 8 6 3` | `6, 6` (Summe `12`) | `3 + 8 + 3` | **14** |
| `4 7 6 5 2` | `6, 5, 2` (`652`, Summe `13`) | `4 + 7` | **11** |
| `5 4 3 2 1` | `2` (Summe `2`) | `5 + 4 + 3 + 1` | **13** |

* **Palindrom der Rest-Summen:** `13 – 11 – 14 – 11 – 13`.
* **Summen-Bilanz:** Verbleibende Gesamtsumme **`62`** (identisch mit dem *Terminus ante quem* `62 n. Chr.` des Pompeji-Erdbebens) vs. herausgenommene Summe **`42`** (zusammen `104`).
* **Diagonalen nach dem Schnitt:**
  * Hauptdiagonale halbiert sich durch Wegfall der beiden `5`en auf **`1 + 8 + 1 = 10`**.
  * Nebendiagonale bleibt vollständig erhalten: **`5 + 7 + 8 + 7 + 5 = 32 = 4 × 8`**.
  * Neue Spreizung: `32 - 10 = 22` (`2 × 11`).

---

## 3. Öffentlich nachprüfbare historische Publikationsanker

Die Verankerung des Quadrats in der realen Forschungsgeschichte macht jedes Delta gegen allgemein zugängliche Bibliotheksbestände falsifizierbar:

1. **Fragment (1925 → Erstpublikation 1929):** Ausgrabung im *Haus des Publius Paquius Proculus* (50–79 n. Chr.); veröffentlicht durch Matteo Della Corte in den *Notizie degli Scavi di Antichità* (*NdS*), 1929, Serie 6, Bd. 5, S. 449, Nr. 112 (*CIL IV* Suppl. 3, Nr. 8123).
2. **Unabhängige Vorarbeit (1926):** Felix Grosser, *Archiv für Religionswissenschaft*, Bd. 24, S. 165–169 (5-Seiten-Umfang `169 - 165 + 1 = 5`).
3. **Vollständiges Quadrat (1936):** Fund an einer Säule der *Palestra Grande* (vor dem Erdbeben **62 n. Chr.**); veröffentlicht von Matteo Della Corte in *NdS* 1936 (*CIL IV*, Nr. 8623).

### Zentrale Deltas

* **Zeit-Deltas:** `1936 - 1925 = 11` (`11×11`-Dimension), `1936 - 1929 = 7` (`7×7`-Dimension), `1929 - 1925 = 4`.
* **Katalog-Delta:** `8623 - 8123 = 500` (`500 mod 25 = 0`, `500 mod 20 = 0`, `500 mod 32 = 20`).
* **Register-Reste:** `449 mod 32 = 1`, `449 mod 8 = 1`, `8623 mod 32 = 15`, `1936 mod 8 = 0`, `112 mod 8 = 0`, Band `24 mod 8 = 0`.
