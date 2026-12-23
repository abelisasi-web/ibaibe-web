// Edukia irakurri ("edukia/" karpeta) eta orrien zerrendak prestatu.
// Fitxategi hau ez da panel bidez editatzen.

import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";

const ROOT = path.resolve("edukia");

const ATALAK = [
  { id: "gure-eskola", slug_eu: "gure-eskola", slug_es: "nuestra-escuela", izenburua_eu: "Gure eskola", izenburua_es: "Nuestra escuela",
    laburpena_eu: "Nor garen, nondik gatozen eta nola lan egiten dugun.", laburpena_es: "Quiénes somos, de dónde venimos y cómo trabajamos.", ikonoa: "eskola" },
  { id: "familiak", slug_eu: "familiak", slug_es: "familias", izenburua_eu: "Familiak", izenburua_es: "Familias",
    laburpena_eu: "Ordutegiak, egutegia, matrikula eta eskolako zerbitzuak.", laburpena_es: "Horarios, calendario, matrícula y servicios escolares.", ikonoa: "familia" },
  { id: "proiektuak", slug_eu: "proiektuak", slug_es: "proyectos", izenburua_eu: "Proiektuak", izenburua_es: "Proyectos",
    laburpena_eu: "Ikasteko eta elkarrekin bizitzeko gure proiektuak.", laburpena_es: "Nuestros proyectos para aprender y convivir.", ikonoa: "ikaskomunitatea" }
];

function irakurri(dir) {
  const full = path.join(ROOT, dir);
  if (!fs.existsSync(full)) return [];
  return fs.readdirSync(full)
    .filter((f) => /\.ya?ml$/.test(f))
    .map((f) => {
      const data = yaml.load(fs.readFileSync(path.join(full, f), "utf8")) || {};
      data.id = f.replace(/\.ya?ml$/, "");
      return data;
    });
}

function dataBalioa(d) {
  if (!d) return 0;
  const x = d instanceof Date ? d : new Date(String(d) + "T12:00:00");
  return isNaN(x) ? 0 : x.getTime();
}

export default function () {
  const gunea = yaml.load(fs.readFileSync(path.join(ROOT, "gunea.yml"), "utf8")) || {};

  const atalak = ATALAK.map((a) => ({
    ...a,
    url: { eu: `/${a.slug_eu}/`, es: `/es/${a.slug_es}/` }
  }));
  const atalaById = Object.fromEntries(atalak.map((a) => [a.id, a]));

  // ORRIAK
  const orriak = irakurri("orriak")
    .filter((o) => !o.ezkutuan && atalaById[o.atala])
    .map((o) => {
      const a = atalaById[o.atala];
      const slug_eu = o.slug_eu || o.id;
      const slug_es = o.slug_es || slug_eu;
      return { ...o, url: { eu: `/${a.slug_eu}/${slug_eu}/`, es: `/es/${a.slug_es}/${slug_es}/` } };
    })
    .sort((x, y) => (x.ordena ?? 99) - (y.ordena ?? 99) || String(x.izenburua_eu).localeCompare(String(y.izenburua_eu)));

  const orriById = Object.fromEntries(orriak.map((o) => [o.id, o]));
  for (const o of orriak) {
    o.semeak = orriak.filter((s) => s.gurasoa === o.id);
    o.guraso = o.gurasoa ? orriById[o.gurasoa] || null : null;
  }
  for (const a of atalak) {
    a.orriak = orriak.filter((o) => o.atala === a.id && !o.guraso);
  }

  // BERRIAK
  const berriak = irakurri("berriak")
    .filter((b) => !b.ezkutuan)
    .map((b) => ({ ...b, url: { eu: `/berriak/${b.id}/`, es: `/es/novedades/${b.id}/` } }))
    .sort((x, y) => (y.finkatua ? 1 : 0) - (x.finkatua ? 1 : 0) || dataBalioa(y.data) - dataBalioa(x.data));
  const berriakDataz = [...berriak].sort((x, y) => dataBalioa(y.data) - dataBalioa(x.data));

  // MEDIATEKA
  const albumak = irakurri("mediateka")
    .filter((m) => !m.ezkutuan)
    .sort((x, y) => String(y.ikasturtea).localeCompare(String(x.ikasturtea)) || (x.ordena ?? 99) - (y.ordena ?? 99))
    .map((m) => {
      const barnekoa = (m.argazkiak && m.argazkiak.length) || (m.bideoak && m.bideoak.length);
      return { ...m, barnekoa: !!barnekoa, url: { eu: `/mediateka/${m.id}/`, es: `/es/mediateka/${m.id}/` } };
    });
  const ikasturteak = [...new Set(albumak.map((m) => m.ikasturtea))].map((k) => ({
    ikasturtea: k,
    albumak: albumak.filter((m) => m.ikasturtea === k)
  }));

  const langs = ["eu", "es"];
  const besteHizk = { eu: "es", es: "eu" };

  return {
    gunea,
    atalak,
    atalaById,
    orriak,
    berriak,
    berriakDataz,
    albumak,
    ikasturteak,
    langs,
    besteHizk,
    orriEdizioak: orriak.flatMap((o) => langs.map((lang) => ({ lang, o }))),
    berriEdizioak: berriak.flatMap((b) => langs.map((lang) => ({ lang, b }))),
    albumEdizioak: albumak.filter((m) => m.barnekoa).flatMap((m) => langs.map((lang) => ({ lang, m }))),
    atalaEdizioak: atalak.flatMap((a) => langs.map((lang) => ({ lang, a })))
  };
}
