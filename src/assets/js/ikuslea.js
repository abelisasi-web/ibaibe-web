// Ikuslea: argazkiak, bideoak eta dokumentuak orriaren barruan ikusteko leihoa
// Visor propio: fotos, vídeos y documentos dentro de la página (galería con miniaturas, flechas y teclado)
(() => {
  const d = document.getElementById("ikuslea");
  if (!d) return;
  const eu = document.documentElement.lang === "eu";
  const pant = d.querySelector(".ik-pantaila"), tit = d.querySelector(".ik-izena"), kont = d.querySelector(".ik-kontagailua");
  const tira = d.querySelector(".ik-tira"), aurre = d.querySelector(".ik-aurrekoa"), hurr = d.querySelector(".ik-hurrengoa");
  const deskarga = d.querySelector(".ik-deskarga");
  let zerr = [], i = 0, azkena = null;

  // Esteka bat ikuslean ireki daitekeen ala ez / si un enlace se puede abrir en el visor
  const mota = (url) => {
    let u;
    try { u = new URL(url, location.href); } catch { return null; }
    const h = u.hostname, p = u.pathname;
    let m;
    if ((m = p.match(/\/file\/d\/([\w-]+)/)) && /drive\.google\.com$/.test(h)) return { m: "iframe", src: `https://drive.google.com/file/d/${m[1]}/preview`, kanpo: `https://drive.google.com/file/d/${m[1]}/view` };
    if (/drive\.google\.com$/.test(h) && (m = (u.searchParams.get("id") || "").match(/^[\w-]+$/)) && /open|uc/.test(p)) return { m: "iframe", src: `https://drive.google.com/file/d/${m[0]}/preview`, kanpo: url };
    if (/drive\.google\.com$/.test(h) && (m = p.match(/\/folders\/([\w-]+)/))) return { m: "iframe", src: `https://drive.google.com/embeddedfolderview?id=${m[1]}#grid`, kanpo: url };
    if (/docs\.google\.com$/.test(h) && (m = p.match(/^\/(document|spreadsheets|presentation|forms)\/d\/(e\/)?([\w-]+)/))) {
      if (m[1] === "forms") return null; // inprimakiak beren orrian / los formularios en su página
      return { m: "iframe", src: `https://docs.google.com/${m[1]}/d/${m[2] || ""}${m[3]}/${m[2] ? "pub?embedded=true" : "preview"}`, kanpo: url };
    }
    if ((m = (h + p + u.search).match(/(?:youtu\.be\/|youtube(?:-nocookie)?\.com\/(?:embed\/|shorts\/|watch\?v=))([\w-]{11})/))) return { m: "iframe", src: `https://www.youtube-nocookie.com/embed/${m[1]}?autoplay=1&rel=0`, kanpo: `https://youtu.be/${m[1]}` };
    if (u.origin === location.origin && /\.(jpe?g|png|webp|gif|avif)$/i.test(p)) return { m: "irudia", src: u.href, kanpo: u.href };
    if (u.origin === location.origin && /\.pdf$/i.test(p)) return { m: "iframe", src: u.href, kanpo: u.href };
    return null;
  };

  const marraztu = () => {
    const x = zerr[i];
    tit.textContent = x.izena || "";
    kont.textContent = zerr.length > 1 ? `${i + 1} / ${zerr.length}` : "";
    let el;
    if (x.m === "irudia") {
      el = document.createElement("img");
      el.src = x.src; el.alt = x.izena || ""; el.decoding = "async";
    } else {
      el = document.createElement("iframe");
      el.src = x.src; el.title = x.izena || (eu ? "Edukia" : "Contenido");
      el.allow = "autoplay; fullscreen; picture-in-picture"; el.allowFullscreen = true;
    }
    pant.dataset.mota = x.m;
    pant.replaceChildren(el);
    deskarga.hidden = !x.kanpo;
    if (x.kanpo) deskarga.href = x.kanpo;
    aurre.hidden = hurr.hidden = zerr.length < 2;
    tira.hidden = zerr.length < 2;
    [...tira.children].forEach((b, n) => { b.setAttribute("aria-current", n === i); if (n === i) b.scrollIntoView({ block: "nearest", inline: "center", behavior: "smooth" }); });
    // hurrengo argazkia aurrez kargatu / precargar la siguiente foto
    const h = zerr[(i + 1) % zerr.length];
    if (h && h.m === "irudia") { const p = new Image(); p.src = h.src; }
  };
  const joan = (n) => { if (zerr.length) { i = (n + zerr.length) % zerr.length; marraztu(); } };

  const ireki = (lista, n, nork) => {
    zerr = lista; i = n; azkena = nork;
    tira.replaceChildren(...lista.map((x, k) => {
      const b = document.createElement("button");
      b.type = "button"; b.className = "ik-txiki";
      b.setAttribute("aria-label", (x.izena || (eu ? "Elementua" : "Elemento")) + ` (${k + 1})`);
      if (x.txiki) { const im = document.createElement("img"); im.src = x.txiki; im.alt = ""; im.loading = "lazy"; b.append(im); }
      else b.innerHTML = `<span>${x.m === "iframe" ? "▶" : ""}<small>${k + 1}</small></span>`;
      b.addEventListener("click", () => joan(k));
      return b;
    }));
    document.documentElement.classList.add("ik-irekita");
    d.showModal();
    marraztu();
  };
  const itxi = () => { if (d.open) d.close(); };
  d.addEventListener("close", () => { pant.replaceChildren(); document.documentElement.classList.remove("ik-irekita"); if (document.fullscreenElement) document.exitFullscreen(); if (azkena) azkena.focus(); });
  d.querySelector('[data-ekintza="itxi"]').addEventListener("click", itxi);
  aurre.addEventListener("click", () => joan(i - 1));
  hurr.addEventListener("click", () => joan(i + 1));
  d.querySelector('[data-ekintza="pantaila"]').addEventListener("click", () => {
    if (document.fullscreenElement) return document.exitFullscreen();
    const el = d.querySelector(".ik-kutxa");
    (el.requestFullscreen || el.webkitRequestFullscreen || (() => {})).call(el);
  });
  d.addEventListener("click", (e) => { if (e.target === d) itxi(); });
  d.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); joan(i - 1); }
    else if (e.key === "ArrowRight") { e.preventDefault(); joan(i + 1); }
  });
  // hatzarekin irristatu / deslizar con el dedo
  let x0 = null;
  pant.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse") x0 = e.clientX; });
  pant.addEventListener("pointerup", (e) => { if (x0 !== null) { const dx = e.clientX - x0; if (Math.abs(dx) > 50) joan(i + (dx < 0 ? 1 : -1)); x0 = null; } });

  // 1) Galeriak / galerías: [data-galeria] a[href]
  document.querySelectorAll("[data-galeria]").forEach((g) => {
    const as = [...g.querySelectorAll("a[href]")];
    const lista = as.map((a) => ({ m: "irudia", src: a.href, kanpo: a.href, txiki: a.querySelector("img")?.currentSrc || a.querySelector("img")?.src, izena: a.dataset.izena || g.dataset.galeria || "" }));
    as.forEach((a, n) => a.addEventListener("click", (e) => { e.preventDefault(); ireki(lista, n, a); }));
  });
  // 2) Bideo-zerrendak / listas de vídeos: .bideoak .bideoa[data-src]
  document.querySelectorAll(".bideoak").forEach((ul) => {
    const bs = [...ul.querySelectorAll(".bideoa[data-src]")];
    const lista = bs.map((b) => ({ m: "iframe", src: b.dataset.src, kanpo: b.dataset.kanpo || "", izena: b.querySelector(".izena")?.textContent.trim() || "" }));
    bs.forEach((b, n) => b.addEventListener("click", () => ireki(lista, n, b)));
  });
  // 3) Testuko estekak / enlaces del texto (Drive, Docs, YouTube, PDF, irudiak)
  document.querySelectorAll("main a[href]").forEach((a) => {
    if (a.closest("[data-galeria], nav, .ogia")) return;
    const x = mota(a.getAttribute("href"));
    if (!x) return;
    x.izena = a.textContent.trim();
    a.addEventListener("click", (e) => {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
      e.preventDefault(); ireki([x], 0, a);
    });
  });
})();
