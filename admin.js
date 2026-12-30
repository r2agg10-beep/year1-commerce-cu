(() => {
  "use strict";

  const KEYS = {
    theme: "y1_cu_theme",
    endpoint: "y1_cu_apps_script_url",
    cache: "y1_cu_cached_tree",
  };

  let tree = { site: {}, folders: [], files: [], lastSynced: "" };

  const el = {
    themeToggleBtn: document.getElementById("themeToggleBtn"),
    admFiles: document.getElementById("admFiles"),
    admFolders: document.getElementById("admFolders"),
    admSize: document.getElementById("admSize"),
    admMeta: document.getElementById("admMeta"),
    syncBtn: document.getElementById("syncBtn"),
    exportBtn: document.getElementById("exportBtn"),
    endpointInput: document.getElementById("endpointInput"),
    saveBtn: document.getElementById("saveBtn"),
    copyCodeBtn: document.getElementById("copyCodeBtn"),
    toast: document.getElementById("toast"),
  };

  function get(k, f = "") { try { return localStorage.getItem(k) ?? f; } catch { return f; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch { /* ignore */ } }

  function toast(msg) {
    el.toast.textContent = msg;
    el.toast.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => { el.toast.hidden = true; }, 2500);
  }

  function stats(node) {
    let files = (node.files || []).length;
    let folders = 0;
    let sizeKB = (node.files || []).reduce((s, f) => s + (Number(f.sizeKB) || 0), 0);
    for (const sub of node.folders || []) {
      folders += 1;
      const c = stats(sub);
      files += c.files; folders += c.folders; sizeKB += c.sizeKB;
    }
    return { files, folders, sizeKB };
  }

  function fmtKB(kb) {
    if (kb < 1024) return `${Math.round(kb)} KB`;
    const mb = kb / 1024;
    if (mb < 1024) return `${mb >= 100 ? Math.round(mb) : mb.toFixed(1)} MB`;
    return `${(mb / 1024).toFixed(2)} GB`;
  }

  function render() {
    const s = stats(tree);
    el.admFiles.textContent = String(s.files);
    el.admFolders.textContent = String(s.folders);
    el.admSize.textContent = fmtKB(s.sizeKB);
    el.endpointInput.value = get(KEYS.endpoint, tree.site?.appsScriptUrl || "");
    if (tree.lastSynced) {
      try {
        el.admMeta.textContent = `آخر تحديث: ${new Intl.DateTimeFormat("ar-EG", { dateStyle: "medium", timeStyle: "short" }).format(new Date(tree.lastSynced))}`;
      } catch {
        el.admMeta.textContent = `آخر تحديث: ${tree.lastSynced}`;
      }
    }
  }

  async function syncNow() {
    const url = (el.endpointInput.value.trim() || get(KEYS.endpoint, tree.site?.appsScriptUrl || "")).trim();
    if (!url) { toast("اكتب رابط Apps Script الأول"); return; }
    el.syncBtn.disabled = true;
    el.syncBtn.textContent = "جاري المزامنة...";
    try {
      const res = await fetch(`${url}${url.includes("?") ? "&" : "?"}refresh=1&t=${Date.now()}`, { cache: "no-store" });
      if (!res.ok) throw new Error();
      const data = await res.json();
      if (!Array.isArray(data.folders)) throw new Error();
      tree = data;
      set(KEYS.endpoint, url);
      set(KEYS.cache, JSON.stringify(data));
      render();
      toast("تمت المزامنة بنجاح");
    } catch {
      toast("تعذر الوصول للرابط — اتأكد إنه منشور للجميع (Anyone)");
    } finally {
      el.syncBtn.disabled = false;
      el.syncBtn.textContent = "مزامنة الآن من الدرايف";
    }
  }

  function exportTree() {
    const blob = new Blob([JSON.stringify(tree, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = "tree.json";
    document.body.appendChild(a); a.click(); a.remove();
    URL.revokeObjectURL(url);
    toast("اتحمّل ملف tree.json");
  }

  async function copyCode() {
    try {
      const res = await fetch("./automation/Code.gs", { cache: "no-store" });
      const text = await res.text();
      await navigator.clipboard.writeText(text);
      toast("اتنسخ كود Code.gs");
    } catch {
      toast("افتح automation/Code.gs من الريبو وانسخه");
    }
  }

  async function init() {
    document.documentElement.setAttribute("data-theme", get(KEYS.theme, "light"));
    el.themeToggleBtn.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      set(KEYS.theme, next);
    });
    el.syncBtn.addEventListener("click", syncNow);
    el.saveBtn.addEventListener("click", syncNow);
    el.exportBtn.addEventListener("click", exportTree);
    el.copyCodeBtn.addEventListener("click", copyCode);

    const cached = get(KEYS.cache, "");
    if (cached) { try { tree = JSON.parse(cached); render(); } catch { /* ignore */ } }

    try {
      const res = await fetch("./data/tree.json", { cache: "no-store" });
      if (res.ok && !(tree.folders || []).length) { tree = await res.json(); render(); }
    } catch { /* ignore */ }
  }

  init();
})();
