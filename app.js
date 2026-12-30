(() => {
  "use strict";

  const STORAGE_KEYS = {
    theme: "y1_cu_theme",
    customEndpoint: "y1_cu_apps_script_url",
    cache: "y1_cu_cached_tree",
  };

  const FOLDER_THEMES = [
    { accent: "#2563eb", dark: "#1d4ed8" }, // Cobalt
    { accent: "#0d9488", dark: "#0f766e" }, // Teal
    { accent: "#7c3aed", dark: "#6d28d9" }, // Violet
    { accent: "#d97706", dark: "#b45309" }, // Amber
    { accent: "#e11d48", dark: "#be123c" }, // Rose
    { accent: "#0284c7", dark: "#0369a1" }, // Sky
    { accent: "#059669", dark: "#047857" }, // Emerald
    { accent: "#4f46e5", dark: "#4338ca" }, // Indigo
  ];

  function getFolderGlyphSvg(name) {
    const n = String(name || "");
    if (/محاسب/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="11" x2="10" y2="11"/><line x1="14" y1="11" x2="16" y2="11"/><line x1="8" y1="15" x2="10" y2="15"/><line x1="14" y1="15" x2="16" y2="15"/></svg>`;
    if (/امتحان|ميد|فاينال|اسئل|أسئل/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>`;
    if (/محاضر|أسبوع|اسبوع/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>`;
    if (/إدار|ادار|سلوك/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/></svg>`;
    if (/اقتصاد/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>`;
    if (/سيكولوج|ابداع|إبداع/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a7 7 0 0 0-4 12.74V17a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1v-2.26A7 7 0 0 0 12 2z"/><line x1="9" y1="21" x2="15" y2="21"/></svg>`;
    if (/انجليز|إنجليز/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>`;
    if (/رياض/.test(n)) return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>`;
    return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>`;
  }

  function getFolderTheme(name, idx) {
    const n = String(name || "");
    if (/دفعة|الترم/.test(n)) return FOLDER_THEMES[0];
    if (/المواد الإضافية/.test(n)) return FOLDER_THEMES[1];
    if (/إدارة|ادارة/.test(n)) return FOLDER_THEMES[3];
    if (/اقتصاد/.test(n)) return FOLDER_THEMES[6];
    if (/سيكولوج/.test(n)) return FOLDER_THEMES[2];
    if (/سلوك/.test(n)) return FOLDER_THEMES[4];
    if (/محاسب/.test(n)) return FOLDER_THEMES[0];
    if (/امتحان/.test(n)) return FOLDER_THEMES[7];
    return FOLDER_THEMES[idx % FOLDER_THEMES.length];
  }

  const state = {
    tree: { site: {}, folders: [], files: [] },
    pathIndices: [], // array of child folder indices from root
    search: "",
    sort: "name",
    flatFiles: [],
    previewList: [],
    previewIndex: -1,
  };

  const el = {
    siteTitle: document.getElementById("siteTitle"),
    siteTerm: document.getElementById("siteTerm"),
    siteSubtitle: document.getElementById("siteSubtitle"),
    homeLogoBtn: document.getElementById("homeLogoBtn"),
    themeToggleBtn: document.getElementById("themeToggleBtn"),
    statFiles: document.getElementById("statFiles"),
    statFolders: document.getElementById("statFolders"),
    statSize: document.getElementById("statSize"),
    searchInput: document.getElementById("searchInput"),
    clearSearchBtn: document.getElementById("clearSearchBtn"),
    crumbBar: document.getElementById("crumbBar"),
    backBtn: document.getElementById("backBtn"),
    crumbTrail: document.getElementById("crumbTrail"),
    foldersSection: document.getElementById("foldersSection"),
    foldersHeading: document.getElementById("foldersHeading"),
    foldersMeta: document.getElementById("foldersMeta"),
    foldersGrid: document.getElementById("foldersGrid"),
    filesSection: document.getElementById("filesSection"),
    filesHeading: document.getElementById("filesHeading"),
    filesMeta: document.getElementById("filesMeta"),
    sortSelect: document.getElementById("sortSelect"),
    filesGrid: document.getElementById("filesGrid"),
    emptyState: document.getElementById("emptyState"),
    resetBtn: document.getElementById("resetBtn"),
    previewModal: document.getElementById("previewModal"),
    previewPath: document.getElementById("previewPath"),
    previewTitle: document.getElementById("previewTitle"),
    previewMeta: document.getElementById("previewMeta"),
    previewDownloadBtn: document.getElementById("previewDownloadBtn"),
    previewOpenBtn: document.getElementById("previewOpenBtn"),
    closePreviewBtn: document.getElementById("closePreviewBtn"),
    previewLoader: document.getElementById("previewLoader"),
    previewFrame: document.getElementById("previewFrame"),
    prevBtn: document.getElementById("prevBtn"),
    nextBtn: document.getElementById("nextBtn"),
    toast: document.getElementById("toast"),
  };

  function readStorage(k, fallback = "") {
    try { return localStorage.getItem(k) ?? fallback; } catch { return fallback; }
  }

  function writeStorage(k, v) {
    try { localStorage.setItem(k, v); } catch { /* ignore */ }
  }

  function escapeHtml(v) {
    return String(v ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function normalizeAr(text) {
    return String(text || "")
      .toLowerCase()
      .replace(/[إأآا]/g, "ا")
      .replace(/ة/g, "ه")
      .replace(/ى/g, "ي")
      .replace(/ـ/g, "")
      .replace(/\s+/g, " ")
      .trim();
  }

  function formatSizeKB(kb) {
    const n = Number(kb) || 0;
    if (n <= 0) return "—";
    if (n < 1024) return `${Math.round(n)} KB`;
    const mb = n / 1024;
    if (mb < 1024) return `${mb >= 100 ? Math.round(mb) : mb.toFixed(1).replace(/\.0$/, "")} MB`;
    return `${(mb / 1024).toFixed(2).replace(/\.?0+$/, "")} GB`;
  }

  function formatCountFiles(n) {
    if (n === 1) return "ملف واحد";
    if (n === 2) return "ملفان";
    if (n >= 3 && n <= 10) return `${n} ملفات`;
    return `${n} ملف`;
  }

  function formatCountFolders(n) {
    if (n === 1) return "مجلد واحد";
    if (n === 2) return "مجلدان";
    if (n >= 3 && n <= 10) return `${n} مجلدات`;
    return `${n} مجلد`;
  }

  function computeFolderStats(node) {
    let files = Array.isArray(node.files) ? node.files.length : 0;
    let folders = 0;
    let sizeKB = (node.files || []).reduce((s, f) => s + (Number(f.sizeKB) || 0), 0);

    for (const sub of node.folders || []) {
      folders += 1;
      const cs = computeFolderStats(sub);
      files += cs.files;
      folders += cs.folders;
      sizeKB += cs.sizeKB;
    }
    return { files, folders, sizeKB };
  }

  function buildFileUrls(file) {
    if (file.ext === "gdoc" || file.mime === "application/vnd.google-apps.document") {
      return {
        previewUrl: `https://docs.google.com/document/d/${file.id}/preview`,
        downloadUrl: `https://docs.google.com/document/d/${file.id}/export?format=pdf`,
        openUrl: `https://docs.google.com/document/d/${file.id}/view`,
      };
    }
    return {
      previewUrl: `https://drive.google.com/file/d/${file.id}/preview`,
      downloadUrl: `https://drive.google.com/uc?export=download&id=${file.id}`,
      openUrl: `https://drive.google.com/file/d/${file.id}/view`,
    };
  }

  function flattenFiles(node, pathNames = [], acc = []) {
    for (const f of node.files || []) {
      const urls = buildFileUrls(f);
      const cleanName = String(f.name || "").replace(/\.(pdf|png|jpg|jpeg)$/i, "").trim();
      acc.push({
        ...f,
        cleanName,
        pathLabel: pathNames.join(" / "),
        ...urls,
        searchBlob: normalizeAr(`${cleanName} ${f.name} ${pathNames.join(" ")}`),
      });
    }
    for (const sub of node.folders || []) {
      flattenFiles(sub, [...pathNames, sub.name], acc);
    }
    return acc;
  }

  function getCurrentNodeAndTrail() {
    let node = state.tree;
    const trail = [];
    for (const idx of state.pathIndices) {
      const next = (node.folders || [])[idx];
      if (!next) break;
      trail.push({ name: next.name, idx });
      node = next;
    }
    return { node, trail };
  }

  function formatDateAr(dateStr) {
    if (!dateStr) return "";
    const d = new Date(dateStr);
    if (Number.isNaN(d.getTime())) return dateStr;
    try {
      return new Intl.DateTimeFormat("ar-EG", { day: "numeric", month: "long", year: "numeric" }).format(d);
    } catch {
      return dateStr;
    }
  }

  function sortFiles(list) {
    const arr = [...list];
    arr.sort((a, b) => {
      if (state.sort === "size_desc") return (b.sizeKB || 0) - (a.sizeKB || 0);
      if (state.sort === "size_asc") return (a.sizeKB || 0) - (b.sizeKB || 0);
      if (state.sort === "newest") return String(b.modified || "").localeCompare(String(a.modified || ""));
      return a.cleanName.localeCompare(b.cleanName, "ar");
    });
    return arr;
  }

  function renderStats() {
    const st = computeFolderStats(state.tree);
    el.statFiles.textContent = String(st.files);
    el.statFolders.textContent = String(st.folders);
    el.statSize.textContent = formatSizeKB(st.sizeKB);
  }

  function renderFileCard(f, idx, showPath = false) {
    const isImg = f.ext === "png" || f.ext === "jpg" || f.ext === "jpeg";
    const isDoc = f.ext === "gdoc";
    const tileClass = isImg ? "file-tile is-img" : isDoc ? "file-tile is-doc" : "file-tile";
    const tileLabel = isDoc ? "DOC" : (f.ext || "PDF").toUpperCase();
    const delay = Math.min(idx * 22, 220);

    return `
      <article class="file-card" style="animation-delay:${delay}ms">
        <div class="file-card-top">
          <div class="${tileClass}" aria-hidden="true">${escapeHtml(tileLabel)}</div>
          <div class="file-info">
            ${showPath && f.pathLabel ? `<span class="file-path-tag">${escapeHtml(f.pathLabel)}</span>` : ""}
            <h3 class="file-title">${escapeHtml(f.cleanName)}</h3>
            <div class="file-meta">
              <span class="bidi-ltr" dir="ltr">${escapeHtml(formatSizeKB(f.sizeKB))}</span>
              ${f.modified ? `<span>•</span><span>${escapeHtml(formatDateAr(f.modified))}</span>` : ""}
            </div>
          </div>
        </div>
        <div class="file-actions">
          <button type="button" class="btn btn-primary" data-preview-id="${escapeHtml(f.id)}">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"></path><circle cx="12" cy="12" r="3"></circle></svg>
            <span>معاينة</span>
          </button>
          <a class="btn btn-secondary" href="${escapeHtml(f.downloadUrl)}" target="_blank" rel="noopener noreferrer" download>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
            <span>تحميل</span>
          </a>
        </div>
      </article>`;
  }

  function render() {
    renderStats();
    const q = normalizeAr(state.search);

    if (q) {
      el.crumbBar.hidden = false;
      el.crumbTrail.innerHTML = `
        <button type="button" class="crumb-btn" data-crumb-depth="0">الرئيسية</button>
        <span>/</span>
        <span class="crumb-current">نتائج البحث: "${escapeHtml(state.search.trim())}"</span>`;
      el.foldersSection.hidden = true;

      const matches = sortFiles(state.flatFiles.filter((f) => f.searchBlob.includes(q)));
      state.previewList = matches;

      if (!matches.length) {
        el.filesSection.hidden = true;
        el.emptyState.hidden = false;
        return;
      }

      el.emptyState.hidden = true;
      el.filesSection.hidden = false;
      el.filesHeading.textContent = "نتائج البحث";
      el.filesMeta.textContent = formatCountFiles(matches.length);
      el.filesGrid.innerHTML = matches.map((f, i) => renderFileCard(f, i, true)).join("");
      return;
    }

    const { node, trail } = getCurrentNodeAndTrail();
    const subFolders = node.folders || [];
    const directFiles = sortFiles(
      (node.files || []).map((f) => {
        const urls = buildFileUrls(f);
        return {
          ...f,
          cleanName: String(f.name || "").replace(/\.(pdf|png|jpg|jpeg)$/i, "").trim(),
          pathLabel: trail.map((t) => t.name).join(" / "),
          ...urls,
        };
      })
    );
    state.previewList = directFiles;

    // Breadcrumb
    if (trail.length === 0) {
      el.crumbBar.hidden = true;
    } else {
      el.crumbBar.hidden = false;
      const parts = [
        `<button type="button" class="crumb-btn" data-crumb-depth="0">الرئيسية</button>`,
      ];
      trail.forEach((t, i) => {
        parts.push(`<span>/</span>`);
        if (i === trail.length - 1) {
          parts.push(`<span class="crumb-current">${escapeHtml(t.name)}</span>`);
        } else {
          parts.push(`<button type="button" class="crumb-btn" data-crumb-depth="${i + 1}">${escapeHtml(t.name)}</button>`);
        }
      });
      el.crumbTrail.innerHTML = parts.join("");
    }

    // Subfolders
    if (subFolders.length) {
      el.foldersSection.hidden = false;
      el.foldersHeading.textContent = trail.length === 0 ? "المجلدات الرئيسية" : "مجلدات فرعية";
      el.foldersMeta.textContent = formatCountFolders(subFolders.length);

      el.foldersGrid.innerHTML = subFolders
        .map((sf, idx) => {
          const st = computeFolderStats(sf);
          const theme = getFolderTheme(sf.name, idx);
          const glyph = getFolderGlyphSvg(sf.name);
          const delay = Math.min(idx * 25, 180);
          return `
            <button type="button" class="win-folder-tile" data-open-idx="${idx}" style="--fc-accent:${theme.accent};--fc-dark:${theme.dark};animation-delay:${delay}ms">
              <div class="folder-stage-top">
                <div class="cfolder" aria-hidden="true">
                  <div class="cfolder-back"></div>
                  <div class="cfolder-sheet s1"></div>
                  <div class="cfolder-sheet s2"></div>
                  <div class="cfolder-front">${glyph}</div>
                </div>
                <span class="folder-count-pill" title="إجمالي الملفات">${formatCountFiles(st.files)}</span>
              </div>
              <div class="folder-card-content">
                <h3 class="win-folder-name">${escapeHtml(sf.name)}</h3>
                <div class="folder-meta-row">
                  <span>${st.folders > 0 ? formatCountFolders(st.folders) : "ملفات مباشرة"} • <span class="folder-size-chip bidi-ltr" dir="ltr">${escapeHtml(formatSizeKB(st.sizeKB))}</span></span>
                  <span class="folder-go-arrow" aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"></polyline></svg>
                  </span>
                </div>
              </div>
            </button>`;
        })
        .join("");
    } else {
      el.foldersSection.hidden = true;
    }

    // Direct files
    if (directFiles.length) {
      el.filesSection.hidden = false;
      el.filesHeading.textContent = trail.length === 0 ? "ملفات" : "الملفات جوا المجلد";
      el.filesMeta.textContent = formatCountFiles(directFiles.length);
      el.filesGrid.innerHTML = directFiles.map((f, i) => renderFileCard(f, i, false)).join("");
    } else {
      el.filesSection.hidden = true;
    }

    el.emptyState.hidden = subFolders.length > 0 || directFiles.length > 0;
  }

  function openPreview(fileId) {
    const idx = state.previewList.findIndex((f) => f.id === fileId);
    if (idx === -1) return;
    state.previewIndex = idx;
    const f = state.previewList[idx];

    el.previewPath.textContent = f.pathLabel || "";
    el.previewTitle.textContent = f.cleanName;
    el.previewMeta.innerHTML = `<span class="bidi-ltr" dir="ltr">${escapeHtml(formatSizeKB(f.sizeKB))}</span>${f.modified ? ` • ${escapeHtml(formatDateAr(f.modified))}` : ""}`;
    el.previewDownloadBtn.href = f.downloadUrl;
    el.previewOpenBtn.href = f.openUrl;
    el.previewLoader.hidden = false;
    el.previewFrame.src = f.previewUrl;
    el.prevBtn.disabled = idx <= 0;
    el.nextBtn.disabled = idx >= state.previewList.length - 1;

    el.previewModal.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closePreview() {
    el.previewModal.hidden = true;
    el.previewFrame.src = "about:blank";
    document.body.style.overflow = "";
  }

  function applyTree(tree) {
    state.tree = tree;
    state.flatFiles = flattenFiles(tree, []);
    if (tree.site?.title) {
      el.siteTitle.textContent = tree.site.title;
      document.title = tree.site.title;
    }
    if (tree.site?.term) el.siteTerm.textContent = tree.site.term;
    if (tree.site?.subtitle) el.siteSubtitle.textContent = tree.site.subtitle;
    render();
  }

  function bindEvents() {
    el.homeLogoBtn.addEventListener("click", (e) => {
      e.preventDefault();
      state.pathIndices = [];
      state.search = "";
      el.searchInput.value = "";
      el.clearSearchBtn.hidden = true;
      render();
    });

    el.themeToggleBtn.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      writeStorage(STORAGE_KEYS.theme, next);
    });

    el.searchInput.addEventListener("input", () => {
      state.search = el.searchInput.value;
      el.clearSearchBtn.hidden = !state.search;
      render();
    });

    el.clearSearchBtn.addEventListener("click", () => {
      state.search = "";
      el.searchInput.value = "";
      el.clearSearchBtn.hidden = true;
      el.searchInput.focus();
      render();
    });

    el.sortSelect.addEventListener("change", () => {
      state.sort = el.sortSelect.value;
      render();
    });

    el.backBtn.addEventListener("click", () => {
      if (state.search) {
        state.search = "";
        el.searchInput.value = "";
        el.clearSearchBtn.hidden = true;
      } else {
        state.pathIndices.pop();
      }
      render();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });

    el.crumbTrail.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-crumb-depth]");
      if (!btn) return;
      const depth = Number(btn.dataset.crumbDepth);
      state.search = "";
      el.searchInput.value = "";
      el.clearSearchBtn.hidden = true;
      state.pathIndices = state.pathIndices.slice(0, depth);
      render();
    });

    el.foldersGrid.addEventListener("click", (e) => {
      const tile = e.target.closest("[data-open-idx]");
      if (!tile) return;
      state.pathIndices.push(Number(tile.dataset.openIdx));
      render();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });

    el.filesGrid.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-preview-id]");
      if (!btn) return;
      openPreview(btn.dataset.previewId);
    });

    el.resetBtn.addEventListener("click", () => {
      state.pathIndices = [];
      state.search = "";
      el.searchInput.value = "";
      el.clearSearchBtn.hidden = true;
      render();
    });

    el.previewFrame.addEventListener("load", () => {
      el.previewLoader.hidden = true;
    });

    el.closePreviewBtn.addEventListener("click", closePreview);
    el.previewModal.addEventListener("click", (e) => {
      if (e.target === el.previewModal) closePreview();
    });
    el.prevBtn.addEventListener("click", () => {
      if (state.previewIndex > 0) openPreview(state.previewList[state.previewIndex - 1].id);
    });
    el.nextBtn.addEventListener("click", () => {
      if (state.previewIndex < state.previewList.length - 1) openPreview(state.previewList[state.previewIndex + 1].id);
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !el.previewModal.hidden) closePreview();
      else if (!el.previewModal.hidden && e.key === "ArrowLeft" && state.previewIndex < state.previewList.length - 1) {
        openPreview(state.previewList[state.previewIndex + 1].id);
      } else if (!el.previewModal.hidden && e.key === "ArrowRight" && state.previewIndex > 0) {
        openPreview(state.previewList[state.previewIndex - 1].id);
      }
    });
  }

  async function init() {
    document.documentElement.setAttribute("data-theme", readStorage(STORAGE_KEYS.theme, "light"));
    bindEvents();

    const cachedRaw = readStorage(STORAGE_KEYS.cache, "");
    if (cachedRaw) {
      try {
        const parsed = JSON.parse(cachedRaw);
        if (parsed && Array.isArray(parsed.folders)) applyTree(parsed);
      } catch { /* ignore */ }
    }

    try {
      const res = await fetch("./data/tree.json", { cache: "no-store" });
      if (res.ok) {
        const seed = await res.json();
        if (!state.tree.folders.length) applyTree(seed);
        const endpoint = readStorage(STORAGE_KEYS.customEndpoint, "").trim() || seed.site?.appsScriptUrl || "";
        if (endpoint) {
          fetch(`${endpoint}${endpoint.includes("?") ? "&" : "?"}t=${Date.now()}`, { cache: "no-store" })
            .then((r) => (r.ok ? r.json() : null))
            .then((live) => {
              if (live && Array.isArray(live.folders)) {
                writeStorage(STORAGE_KEYS.cache, JSON.stringify(live));
                applyTree(live);
              }
            })
            .catch(() => {});
        }
      }
    } catch { /* ignore */ }
  }

  init();
})();
