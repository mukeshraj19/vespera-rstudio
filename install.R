# ============================================================================
# Vespera — Minimal #000000 Pitch-Black OLED Theme Installer for RStudio
# Works in ANY RStudio on Windows, macOS, or Linux with ZERO package installs!
#
# One-line install in RStudio Console:
#   source("https://raw.githubusercontent.com/mukeshraj19/vespera-rstudio/main/install.R")
# ============================================================================

local({
  base_url <- "https://raw.githubusercontent.com/mukeshraj19/vespera-rstudio/main"
  themes <- list(
    list(file = "Vespera.rstheme", name = "Vespera", apply = TRUE),
    list(file = "Vespera-Stealth.rstheme", name = "Vespera Stealth", apply = FALSE)
  )

  add_fn <- NULL
  if (exists(".rs.api.addTheme", mode = "function")) {
    add_fn <- get(".rs.api.addTheme", mode = "function")
  } else if (requireNamespace("rstudioapi", quietly = TRUE) && rstudioapi::isAvailable()) {
    add_fn <- rstudioapi::addTheme
  }

  for (t in themes) {
    tmp <- file.path(tempdir(), t$file)
    utils::download.file(
      url = paste0(base_url, "/", t$file),
      destfile = tmp,
      mode = "wb",
      quiet = TRUE
    )

    if (!is.null(add_fn)) {
      tryCatch(
        add_fn(tmp, apply = t$apply, force = TRUE),
        error = function(e) {
          if (grepl("Permission|check file system permissions", conditionMessage(e), ignore.case = TRUE) &&
              Sys.info()[["sysname"]] != "Windows") {
            stop(
              "\nYour macOS/Linux '~/.config' folder is owned by root (a common Homebrew/sudo quirk).\n",
              "Quick fix:\n",
              "  1. Click the 'Terminal' tab right next to 'Console' in RStudio and run:\n",
              "       sudo chown -R \"$USER\" ~/.config\n",
              "  2. Switch back to 'Console' and re-run:\n",
              "       source(\"https://raw.githubusercontent.com/mukeshraj19/vespera-rstudio/main/install.R\")",
              call. = FALSE
            )
          }
          stop(e)
        }
      )
    } else {
      # Fallback if run from plain R terminal outside RStudio
      appdata <- Sys.getenv("APPDATA", unset = "")
      theme_dir <- if (nzchar(appdata)) {
        file.path(appdata, "RStudio", "themes")
      } else {
        path.expand("~/.config/rstudio/themes")
      }
      dir.create(theme_dir, recursive = TRUE, showWarnings = FALSE)
      file.copy(tmp, file.path(theme_dir, t$file), overwrite = TRUE)
    }
  }

  message("\n[Vespera] Installed 'Vespera' and 'Vespera Stealth'!")
  message("[Vespera] Switch anytime via: Tools -> Global Options -> Appearance\n")
})
