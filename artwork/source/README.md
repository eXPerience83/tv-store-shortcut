# TV Store Shortcut — approved artwork B

Approved design: APPS / B (navy and turquoise), 2027-01-01.

## Source and color

- Navy: `#071C47` (opaque background).
- Turquoise: `#1BE6D3` (shortcut arrow).
- White: `#FFFFFF` (three app-grid tiles and banner lettering).
- Original three-square + up-right arrow concept selected by the owner from a ChatGPT-generated concept board; redrawn here as native SVG geometry. No raster images are embedded in SVGs. No Google or Android trademark is used.
- Lettering: Montserrat Bold 700, version 9.000 (Montserrat Project Authors), SIL Open Font License 1.1. Banner text is converted to vector outlines, not shipped as a font binary. See FONT-OFL.txt for the installed font's license notice. Original artwork is intended for distribution with the owner's MIT project, subject to applicable third-party rights; the font remains under OFL. No private prompts or personal metadata are included.
- SVG is the source of truth; PNGs are exported from it, in sRGB color values. All filenames use ASCII.

## Files and integration contract

| Resource | Dimensions / purpose |
| --- | --- |
| logo.svg / logo.png | Transparent, 1024 × 1024 |
| icon-legacy.svg / icon-legacy.png | Opaque square, 1024 × 1024 |
| icon-foreground.svg | Transparent layer, 108 × 108 design units |
| icon-background.svg | Opaque layer, 108 × 108 design units |
| icon-monochrome.svg | Transparent white mask; launcher supplies tint |
| icon-{foreground,background,monochrome}.png | 1080 × 1080 fallback masters |
| banner-en, banner-es, banner-ca-valencia (SVG/PNG) | Localized 16:9 banners; PNG 1920 × 1080 |
| play-icon.svg equivalent: icon-legacy.svg / play-icon.png | 512 × 512 RGBA, no baked corners |
| feature-graphic.svg / .png | 1024 × 500, optional Play feature graphic |
| github-social-preview.svg / .png | 1280 × 640 |
| tv-density/ | Ready-to-integrate TV-size PNGs for five densities |

Adaptive layers use a 108 × 108 canvas. The essential mark is a 46.5 × 46.5 square centered within the 66-unit safe zone (including its corners inside the corresponding circle). Preserve this positioning when converting to Android VectorDrawable. No rounded tile corners or exterior shadows are baked in.

TV-specific legacy icons and banners are already rendered at the dimensions in the project plan:
mdpi 80×80 / 160×90; hdpi 120×120 / 240×135; xhdpi 160×160 / 320×180; xxhdpi 240×240 / 480×270; xxxhdpi 320×320 / 640×360. Use resource qualifiers appropriate to the app (default English, Spanish and Valencian). These are TV sizes, not necessarily standard phone launcher mipmap sizes; use separate phone-sized exports if needed. The 320×180 banner is available under tv-density/xhdpi.

Banner strings:
- en: TV Store Shortcut
- es: Acceso a la tienda TV
- ca-valencia: Accés a la botiga TV

Do not deploy the full high-resolution source inventory inside the APK. Keep masters under artwork/source and integrate only the required Android resources. SOL should generate Android resource XML and independently verify the merged manifest, Android Lint and actual launcher behavior. Keep the final appearance recognizable, and ask the owner before changing the approved identity. The optional Play and social graphics are not application runtime resources.

## Validation

PNG dimensions, opacity or transparency, SVG syntax, prohibited active/external elements and package hashes were checked at export. Actual launcher mask, localization selection, TV appearance and Google Play acceptance remain integration/device checks. Promotional images are reserved for later use.
