# CPUF ggplot2 theme and scales.
#   source("charts/ggplot/theme_cpuf.R"); cpuf_fonts()
#   ggplot(d, aes(year, n, fill = outcome)) + geom_col() + theme_cpuf("mulberry-sage-yellow") + scale_fill_cpuf("mulberry-sage-yellow")
#   ggplot(d, aes(year, member, fill = nays)) + geom_tile() + theme_cpuf("white") + scale_fill_cpuf_ramp("brand")
# Text is black or white only. Headings: Bricolage Grotesque Bold. Body: Inter.
# Fonts: call cpuf_fonts() once per session to load both from Google Fonts (needs the showtext, sysfonts and curl packages and
# an internet connection). Until then the theme uses the device's default font, because naming a font that is not
# installed makes some R graphics devices draw no text at all.
# Saving: use cpuf_ggsave() for PNGs. On macOS, R's default PNG device embeds a color profile that shifts the brand colors
# (mulberry comes out as 86,14,57 instead of 106,26,73); the Cairo device writes them exactly.
# Put the factor levels in the order you want the series colored, e.g. factor(outcome, levels = c("Passed", "Died")).
# House rule for logos: full-color on white only; white one-color on mulberry or black; black one-color on light colors.

cpuf_styles <- list(
  "mulberry-sage-yellow" = list(bg = "#6A1A49", fg = "#FFFFFF", series = c("#91CFA7", "#FFE587", "#DCE9A4", "#D77A32", "#FBB571", "#FFFFFF")),
  "mulberry-lime-orange" = list(bg = "#6A1A49", fg = "#FFFFFF", series = c("#DCE9A4", "#D77A32", "#91CFA7", "#FFE587", "#FBB571", "#FFFFFF")),
  "black-sage-yellow"    = list(bg = "#000000", fg = "#FFFFFF", series = c("#91CFA7", "#FFE587", "#DCE9A4", "#D77A32", "#FBB571", "#FFFFFF")),
  "terracotta-white-salmon" = list(bg = "#A74F39", fg = "#FFFFFF", series = c("#FFFFFF", "#FBB571")),
  "green-black-yellow" = list(bg = "#528F6C", fg = "#000000", series = c("#FFE587", "#000000")),
  "yellow-mulberry-green" = list(bg = "#FFE587", fg = "#000000", series = c("#6A1A49", "#528F6C")),
  "salmon-mulberry-terracotta" = list(bg = "#FBB571", fg = "#000000", series = c("#6A1A49", "#A74F39")),
  "white"                = list(bg = "#FFFFFF", fg = "#000000", series = c("#6A1A49", "#528F6C", "#D77A32", "#A74F39"))
)
cpuf_ramps <- list(
  "brand"         = list(stops = c("#91CFA7", "#DCE9A4", "#FFE587", "#FBB571", "#D77A32"), zero = "#F1F5E1"),
  "mulberry-tint" = list(stops = c("#F6EAF1", "#C98BB0", "#6A1A49"), zero = "#FAF4F8")
)

cpuf_fonts <- function() {
  need <- c("showtext", "sysfonts", "curl")
  missing <- need[!vapply(need, requireNamespace, logical(1), quietly = TRUE)]
  if (length(missing)) {
    message("Install the ", paste(missing, collapse = ", "), " package(s) to use the CPUF fonts; using the default font.")
    return(invisible(FALSE))
  }
  ok <- tryCatch({
    sysfonts::font_add_google("Inter", "Inter")
    sysfonts::font_add_google("Bricolage Grotesque", "Bricolage Grotesque")
    showtext::showtext_auto()
    options(cpuf.fonts = TRUE)
    TRUE
  }, error = function(e) {
    message("Could not load the CPUF fonts from Google Fonts (", conditionMessage(e), "); using the default font.")
    FALSE
  })
  invisible(ok)
}

theme_cpuf <- function(style = "white",
                       base_family = if (isTRUE(getOption("cpuf.fonts"))) "Inter" else "",
                       heading_family = if (isTRUE(getOption("cpuf.fonts"))) "Bricolage Grotesque" else "",
                       base_size = 12) {
  s <- cpuf_styles[[style]]
  ggplot2::theme_minimal(base_size = base_size, base_family = base_family) +
    ggplot2::theme(
      plot.background  = ggplot2::element_rect(fill = s$bg, colour = NA),
      panel.background = ggplot2::element_rect(fill = s$bg, colour = NA),
      text             = ggplot2::element_text(colour = s$fg),
      axis.text        = ggplot2::element_text(colour = s$fg),
      axis.title       = ggplot2::element_text(colour = s$fg, face = "bold"),
      panel.grid.major.y = ggplot2::element_line(colour = s$fg, linewidth = 0.3),
      panel.grid.major.x = ggplot2::element_blank(),
      panel.grid.minor = ggplot2::element_blank(),
      axis.line.x      = ggplot2::element_line(colour = s$fg, linewidth = 0.6),
      legend.position  = "top",
      legend.title     = ggplot2::element_blank(),
      plot.title       = ggplot2::element_text(family = heading_family, face = "bold", size = base_size * 1.6, colour = s$fg, hjust = 0),
      plot.subtitle    = ggplot2::element_text(colour = s$fg, hjust = 0),
      plot.caption     = ggplot2::element_text(colour = s$fg, hjust = 0, size = base_size * 0.7),
      plot.title.position = "plot", plot.caption.position = "plot",
      plot.margin      = ggplot2::margin(16, 16, 12, 16)
    )
}

scale_fill_cpuf <- function(style = "white", ...) ggplot2::scale_fill_manual(values = cpuf_styles[[style]]$series, ...)
scale_colour_cpuf <- function(style = "white", ...) ggplot2::scale_colour_manual(values = cpuf_styles[[style]]$series, ...)

scale_fill_cpuf_ramp <- function(name = "brand", include_zero = TRUE, ...) {
  r <- cpuf_ramps[[name]]
  ggplot2::scale_fill_gradientn(colours = c(if (include_zero) r$zero, r$stops), ...)
}

# ggsave() with the Cairo PNG device so brand colors are written exactly. The background follows the style.
cpuf_ggsave <- function(filename, plot = ggplot2::last_plot(), style = "white", width = 7, height = 4.5, dpi = 200, ...) {
  ggplot2::ggsave(filename, plot, width = width, height = height, dpi = dpi, bg = cpuf_styles[[style]]$bg,
                  device = "png", type = "cairo", ...)
}
