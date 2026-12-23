// Ibaibe Herri Ikastetxea — webgunearen konfigurazioa (Eleventy)
// Edukia "edukia/" karpetan dago (panelak hor idazten du).
// Kodea "src/" karpetan dago.

import path from "node:path";
import fs from "node:fs";
import markdownIt from "markdown-it";

const PREVIEW = process.env.PREVIEW === "1";
const md = markdownIt({ html: true, linkify: true, typographer: true });

const HILABETEAK = {
  eu: ["urtarrilaren", "otsailaren", "martxoaren", "apirilaren", "maiatzaren", "ekainaren",
       "uztailaren", "abuztuaren", "irailaren", "urriaren", "azaroaren", "abenduaren"],
  euIzena: ["urtarrila", "otsaila", "martxoa", "apirila", "maiatza", "ekaina",
            "uztaila", "abuztua", "iraila", "urria", "azaroa", "abendua"],
  es: ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
       "septiembre", "octubre", "noviembre", "diciembre"]
};

// Barneko esteka bat (/...) orri honetatik erlatibo bihurtzen du aurrebistan bakarrik.
function lotura(target, fromUrl) {
  if (!target) return "#";
  if (/^(https?:|mailto:|tel:|#|data:)/.test(target)) return target;
  if (!PREVIEW || !fromUrl) return target;
  const fromDir = fromUrl.endsWith("/") ? fromUrl : path.posix.dirname(fromUrl) + "/";
  const [clean, hash] = target.split("#");
  let rel = path.posix.relative(fromDir, clean);
  if (clean.endsWith("/")) rel = (rel ? rel + "/" : "") + "index.html";
  return (rel || "index.html") + (hash ? "#" + hash : "");
}

export default function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy({ "src/assets": "assets" });
  eleventyConfig.addWatchTarget("edukia/");

  // Argazki baten miniatura (/assets/txikiak/...) baldin badago / miniatura de una foto si existe
  eleventyConfig.addFilter("txiki", (src) => {
    const s = String(src || "");
    if (!s.startsWith("/assets/uploads/")) return s;
    const t = s.replace("/assets/uploads/", "/assets/txikiak/");
    return fs.existsSync(path.join("src", t)) ? t : s;
  });

  eleventyConfig.addFilter("u", function (target) {
    return lotura(target, this.page && this.page.url);
  });

  // Markdown testua HTML bihurtu; kanpoko estekak fitxa berrian, barnekoak zuzendu.
  eleventyConfig.addFilter("md", function (text) {
    if (!text) return "";
    const from = this.page && this.page.url;
    let html = md.render(String(text));
    html = html.replace(/(href|src)="(\/[^"]*)"/g, (m, attr, url) => `${attr}="${lotura(url, from)}"`);
    html = html.replace(/<a href="(https?:[^"]+)"/g, '<a href="$1" target="_blank" rel="noopener"');
    return html;
  });

  eleventyConfig.addFilter("data", function (value, lang, motza) {
    if (!value) return "";
    const d = value instanceof Date ? value : new Date(String(value) + "T12:00:00");
    if (isNaN(d)) return "";
    const y = d.getUTCFullYear(), m = d.getUTCMonth(), day = d.getUTCDate();
    if (lang === "es") return motza ? `${HILABETEAK.es[m]} de ${y}` : `${day} de ${HILABETEAK.es[m]} de ${y}`;
    return motza ? `${y}ko ${HILABETEAK.euIzena[m]}` : `${y}ko ${HILABETEAK.eu[m]} ${day}a`;
  });

  eleventyConfig.addFilter("isoData", (value) => {
    if (!value) return "";
    const d = value instanceof Date ? value : new Date(String(value) + "T12:00:00");
    return isNaN(d) ? "" : d.toISOString().slice(0, 10);
  });

  // Bi hizkuntzetako eremu bat hartu: t(obj, "izenburua", "es") → obj.izenburua_es (hutsik badago, euskarazkoa)
  eleventyConfig.addFilter("t", (obj, field, lang) => {
    if (!obj) return "";
    return obj[`${field}_${lang}`] || obj[`${field}_eu`] || "";
  });

  eleventyConfig.addFilter("limit", (arr, n) => (arr || []).slice(0, n));
  eleventyConfig.addFilter("youtubeId", (url) => {
    const m = String(url || "").match(/(?:youtu\.be\/|v=|embed\/)([\w-]{11})/);
    return m ? m[1] : "";
  });

  // Drive edo YouTube esteka bat txertatzeko URL bihurtu
  eleventyConfig.addFilter("bideoUrl", (url) => {
    const u = String(url || "");
    const yt = u.match(/(?:youtu\.be\/|v=|embed\/|shorts\/)([\w-]{11})/);
    if (yt) return `https://www.youtube-nocookie.com/embed/${yt[1]}?autoplay=1&rel=0`;
    const dr = u.match(/drive\.google\.com\/(?:file\/d\/|open\?id=)([\w-]+)/);
    if (dr) return `https://drive.google.com/file/d/${dr[1]}/preview`;
    return u;
  });

  return {
    dir: { input: "src", includes: "_includes", data: "_data", output: "_site" },
    templateFormats: ["njk"],
    htmlTemplateEngine: "njk"
  };
}
