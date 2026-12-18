<div align="center">
  <img src="https://raw.githubusercontent.com/mukeshraj19/vespera-black/main/images/icon.png" alt="Vespera Icon" width="108" height="108" />
  <h1>Vespera for RStudio</h1>
  <p><em>Minimal <code>#000000</code> Pitch-Black OLED Theme for RStudio (Windows, macOS &amp; Linux)</em></p>
</div>

---

**Vespera** brings a true **`#000000` all-black** OLED workspace to **RStudio**—blacking out not just the Source Editor and R Console, but the **entire RStudio workbench** (toolbars, pane tabs, splitters, Environment, History, Files, Data Viewer headers, autocomplete menus, R Markdown / Quarto chunks, and the integrated Terminal) with hairline charcoal borders (`#171512`) and warm amber-gold accents (`#D49B38` / `#E6AE49`).

---

## 1-Line Install for Everyone (Zero Packages Needed!)

Open **RStudio**, paste this **single line** into the **Console**, and press **Enter**:

```r
source("https://raw.githubusercontent.com/mukeshraj19/vespera-rstudio/main/install.R")
```

That's it—it downloads and activates **Vespera** (and also installs **Vespera Stealth**) immediately with zero CRAN dependencies!

> **macOS Troubleshooting (`cannot create dir '~/.config/rstudio', reason 'Permission denied'`)**:
> On some Macs, a past `sudo` command leaves `~/.config` owned by `root`. Click RStudio's **Terminal** tab (next to Console), run `sudo chown -R "$USER" ~/.config`, then re-run the `source(...)` line in **Console**.

---

## Included Variants

Switch anytime in RStudio via **Tools -> Global Options -> Appearance -> Editor theme**:

1. **Vespera** *(Applied automatically)* — Pure `#000000` matte-black canvas with warm amber-gold UI accents (`#D49B38`), hearth-ember strings (`#C9865D`), pale gold functions (`#EDC374`), brushed titanium variables (`#DEDAD2`), and glacier-slate libraries/types (`#7DA1B8`).
2. **Vespera Stealth** — Ultra-low-glare `#000000` tactical mode pairing cool gunmetal titanium chrome with muted bronze (`#B8893A`).

---

## Manual Install (Alternative)

1. Download [**`Vespera.rstheme`**](https://raw.githubusercontent.com/mukeshraj19/vespera-rstudio/main/Vespera.rstheme) (Right-click -> *Save Link As...*).
2. In RStudio, open **Tools -> Global Options -> Appearance**.
3. Click **Add...**, select `Vespera.rstheme`, and click **Apply**.

---

## Also Available for VS Code

Using VS Code too? Install **Vespera** from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=MukeshRaj.vespera-black) (`MukeshRaj.vespera-black`).

## License

[MIT](LICENSE)
