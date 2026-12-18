# Check Printer

A small, **single-file check printer that runs in your web browser**. Open `check-printer.html`, fill in the fields, and print onto **blank check stock**. It prints your name and address, bank name, date, payee, amount (numbers and words), memo, check number, and the **MICR line** at the bottom of the check, using the embedded **GnuMICR** font. The signature line is left blank so you can sign by hand.

It works **completely offline**. There is no install, no account, and no server. Nothing you type is uploaded anywhere.

![Sample printed check with placeholder data](sample-check-preview.png)

*Sample output using placeholder data (Sample Business LLC / Sample Bank).*

## Quick start

1. **Download just [`check-printer.html`](https://github.com/wrayclark91/check-printer/blob/main/check-printer.html).** Open that page and click the **Download raw file** button (top-right icon), or right-click → **Save Link As…** on the [raw `check-printer.html` file](https://raw.githubusercontent.com/wrayclark91/check-printer/main/check-printer.html). It is a single self-contained HTML file: the font is embedded, there is nothing to install, and it works offline. Downloading the full ZIP is only needed if you want the source and build script, or if you plan to redistribute the app together with `font-license/`.
2. **Open** `check-printer.html` by double-clicking it. Chrome or Edge is recommended. Firefox and Safari also work.
3. **Fill in** the left panel:
   - **Your account:** name or business, address, bank name, routing number, and account number.
   - **This check:** check number, date, payee, amount, and memo. The amount in words is filled in automatically.
   - **Printer & stock:** choose where the check sits on the sheet. The default is **Top (check-on-top / voucher)**.
4. Click **Print alignment test (plain paper)** first (see below).
5. Load **one sheet** of check stock and click **Print check**. In the print dialog, use:
   - Paper: **Letter**
   - Scale: **100% / Actual size** (not "Fit to page")
   - Margins: **None**
   - Headers and footers: **off**

Useful buttons: **Fill sample data** shows placeholder values so you can see the layout, and **Clear check fields** clears the payee, amount, and memo for the next check. If **Add 1 to the check # after printing** is checked, the check number goes up automatically.

The app can optionally remember your account details, bank info, check number, and alignment nudges on this computer. Check the **Remember on this computer** boxes to store them in your browser's `localStorage`. Nothing is saved unless you opt in.

## Recommended check stock

This tool was built and calibrated for:

> **Check O Matic: "Business Checks on Top, Blank Check Paper for Printer 100/pack Check Stock"**
> 100 blank sheets, Letter 8.5 × 11 in, 24 lb security paper, one 8.5 × 3.5 in check at the **top** of each sheet with voucher stubs below.

- Amazon: <https://www.amazon.com/Check-Matic-Computer-Paper-Compatible/dp/B00L3NC89O> (Green Marble) or <https://www.amazon.com/Business-Check-Compatible-QuickBooks-Printers/dp/B0GZ5C4D86> (Gold Marble). These are color variants of the same stock.
- Checkomatic: <https://www.checkomatic.com/business-checks-on-top>

Other blank **check-on-top / voucher** stock should work too. For 3-per-page stock, set **Check position on sheet** to Middle or Bottom. Always run the alignment test on any new stock.

## Printing and alignment tips

1. Open `alignment-test.pdf`, or click **Print alignment test (plain paper)** in the app. Print it on **plain paper** at 100% scale.
2. Check the 6-inch ruler bar on the test page. If it doesn't measure exactly 6.00 in, your print scale isn't 100%.
3. Lay the test page on top of a blank check sheet and hold both up to a light. The outline box should match the check edges, and the MICR line should sit inside the clear band in the bottom 5/8 in of the check.
4. If something is off, adjust **Nudge X / Nudge Y** (millimeters). You can nudge single fields under **Per-field nudges**. The defaults for **Horizontal width %** (96) and **Left inset** (0.12 in) keep text on the left from being clipped by the printer's unprintable margin.
5. Print one real check on check stock and look it over before printing more.

![Alignment test page with placeholder data](sample-alignment-preview-1.png)

**MICR and your bank:** Banks read the MICR line magnetically, which is most reliable with **MICR toner** in a laser printer. Many banks also accept checks printed with regular toner or inkjet ink because they scan checks as images, but policies vary. Before you rely on printed checks, ask your bank whether it accepts them, or deposit one and see if it clears. GnuMICR's author notes that the font was designed for 600 dpi PostScript printing and hasn't been certified by a bank.

**Blank stock:** If your stock is completely blank, with no printed lines or labels, check **Also print the form lines & labels**.

## Privacy and security

- Everything runs **locally in your browser**. The page makes no network requests, and the MICR font is embedded in the file.
- Nothing is saved unless you check one of the **Remember on this computer** boxes. Those save to your browser's `localStorage` for this file only.
- **Also remember routing & account numbers** stores those numbers **unencrypted** on that computer. Don't use it on a shared or public computer.
- To remove saved data, uncheck the Remember boxes, or clear site data for the file in your browser.
- Treat blank check stock and printed checks like cash. Keep them somewhere secure.

## Files

| Path | What it is |
| --- | --- |
| `check-printer.html` | The app. This is the only file you need to print checks. |
| `alignment-test.pdf` | Alignment test page with placeholder data, for printing on plain paper. |
| `sample-check-preview.png`, `sample-alignment-preview-1.png` | Preview images (placeholder data). |
| `src/template.html`, `src/build.py` | Source template and build script. The script embeds the font to produce `check-printer.html`. |
| `font-license/` | GnuMICR font (TTF), its source (`GnuMICR.raw`), and its license (`COPYING`, `README`). |
| `LICENSE` | GNU General Public License v2. |

### Rebuilding

```bash
python3 src/build.py 3.1805   # writes check-printer.html; the argument is the MICR line's vertical position in inches
```

## License

This project is licensed under the **GNU General Public License, version 2 or (at your option) any later version** (GPL-2.0-or-later). See [`LICENSE`](LICENSE).

### GnuMICR font attribution

The MICR (E-13B) characters are printed with **GnuMICR**, Copyright © 2000–2003 Eric Sandeen, released under the GNU GPL, version 2 or later. `check-printer.html` embeds the GnuMICR TrueType font directly. To meet the GPL and the font author's request, this repository includes:

- the font license: [`font-license/COPYING`](font-license/COPYING)
- the font author's notes: [`font-license/README`](font-license/README)
- the font "source": [`font-license/GnuMICR.raw`](font-license/GnuMICR.raw)
- the embedded TrueType font: [`font-license/GnuMICR.ttf`](font-license/GnuMICR.ttf)

Upstream mirror: <https://github.com/alerque/gnumicr>

Because the font is embedded, the whole project is distributed under the GPL rather than a permissive license like MIT.

## Disclaimer

This software is provided without warranty. You are responsible for checking that printed checks are correct and accepted by your bank.
