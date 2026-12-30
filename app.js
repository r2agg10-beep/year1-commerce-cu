(() => {
  "use strict";

  const STORAGE_KEYS = {
    theme: "y1_cu_theme",
    customEndpoint: "y1_cu_apps_script_url",
    cache: "y1_cu_cached_tree",
  };

  const YELLOW_FOLDER_SVG = `
    <svg viewBox="0 0 120 96" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <defs>
        <linearGradient id="wfBackY1" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#F7C948"/>
          <stop offset="100%" stop-color="#E6A100"/>
        </linearGradient>
        <linearGradient id="wfFrontY1" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#FFE484"/>
          <stop offset="55%" stop-color="#FFD052"/>
          <stop offset="100%" stop-color="#F5B71A"/>
        </linearGradient>
      </defs>
      <path d="M8 14C8 9.58 11.58 6 16 6H42.5C45.3 6 47.9 7.4 49.4 9.7L53.2 15.5C54.1 16.9 55.6 17.7 57.3 17.7H104C108.42 17.7 112 21.28 112 25.7V34H8V14Z" fill="url(#wfBackY1)"/>
      <rect x="15" y="21" width="90" height="16" rx="4" fill="#FFFDF5" opacity="0.9"/>
      <path d="M6 34C6 29.58 9.58 26 14 26H106C110.42 26 114 29.58 114 34V78C114 84.63 108.63 90 102 90H18C11.37 90 6 84.63 6 78V34Z" fill="url(#wfFrontY1)"/>
      <path d="M14 27H106C110.1 27 113.4 30.1 113.9 34.1C113.5 30.8 110.7 28.4 107.2 28.4H12.8C9.3 28.4 6.5 30.8 6.1 34.1C6.6 30.1 9.9 27 14 27Z" fill="#FFF6C9" opacity="0.92"/>
    </svg>`;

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
          const delay = Math.min(idx * 30, 220);
          return `
            <button type="button" class="win-folder-tile" data-open-idx="${idx}" style="animation-delay:${delay}ms">
              <div class="win-folder-visual">
                ${YELLOW_FOLDER_SVG}
                <span class="folder-count-pill" title="إجمالي الملفات">${st.files}</span>
              </div>
              <h3 class="win-folder-name">${escapeHtml(sf.name)}</h3>
              <div class="win-folder-sub">${st.folders > 0 ? `${formatCountFolders(st.folders)} • ` : ""}${formatCountFiles(st.files)}</div>
              <div class="win-folder-sub bidi-ltr" dir="ltr">${escapeHtml(formatSizeKB(st.sizeKB))}</div>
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
