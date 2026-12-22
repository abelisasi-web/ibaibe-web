# Ibaibe Herri Ikastetxea · webgunea

Eskolaren webgune elebiduna (euskara lehenetsia, gaztelania `/es/` helbidean).
Web bilingüe de la escuela (euskera por defecto, castellano en `/es/`).

## Nola editatu / Cómo editar

Edukia **Pages CMS** panelean editatzen da: <https://app.pagescms.org>
El contenido se edita en el panel **Pages CMS**: <https://app.pagescms.org>

- **Berriak / Novedades** → `edukia/berriak/`
- **Orriak / Páginas** → `edukia/orriak/`
- **Mediateka** → `edukia/mediateka/`
- **Gunearen ezarpenak / Ajustes** (helbidea, telefonoa, azala, abisua…) → `edukia/gunea.yml`

Gorde ondoren, Cloudflare Pagesek webgunea berriro sortzen du minutu batean.
Al guardar, Cloudflare Pages vuelve a generar la web en un minuto.

## Teknikoa / Técnico

- [Eleventy](https://www.11ty.dev/) 3 · `npm run build` → `_site/`
- Cloudflare Pages: eraikitze-komandoa `npm run build`, irteera-karpeta `_site`
- `.pages.yml`: panelaren konfigurazioa (kopia ikusgai bat: `PAGES-CMS-konfigurazioa.yml`)
- Ez du cookierik ez jarraipenik erabiltzen. Letra-tipoak (Oswald, Nunito Sans — SIL OFL) eta ikonoak (Lucide — ISC) webgunearekin batera zerbitzatzen dira.
