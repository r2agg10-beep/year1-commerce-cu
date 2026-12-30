/**
 * تجارة القاهرة — سنة أولى (Master Mind Team)
 * Smart Recursive Google Drive Sync -> data/tree.json
 */

const CONFIG = {
  rootFolderId: "1fE6S_-LC5RnOyoBGisBywSHKNCxA3Y0_",
  site: {
    title: "تجارة القاهرة — سنة أولى",
    subtitle: "كل المحاضرات والكتب والامتحانات السابقة في مجلدات منظمة وسهلة",
    term: "دفعة 2027 • Master Mind Team",
  },
  cacheSeconds: 180,
};

function doGet(e) {
  const refresh = e && e.parameter && e.parameter.refresh === "1";
  const payload = buildTreePayload_(refresh);
  return ContentService
    .createTextOutput(JSON.stringify(payload))
    .setMimeType(ContentService.MimeType.JSON);
}

function buildTreePayload_(forceRefresh) {
  const cache = CacheService.getScriptCache();
  const key = "y1_cu_tree_v1";
  if (!forceRefresh) {
    const cached = cache.get(key);
    if (cached) {
      try { return JSON.parse(cached); } catch (e) {}
    }
  }

  const root = DriveApp.getFolderById(CONFIG.rootFolderId);
  const rootNode = scanFolder_(root);

  const payload = {
    site: CONFIG.site,
    rootFolderId: CONFIG.rootFolderId,
    lastSynced: new Date().toISOString(),
    folders: rootNode.folders,
    files: rootNode.files,
  };

  try {
    const str = JSON.stringify(payload);
    if (str.length < 95000) cache.put(key, str, CONFIG.cacheSeconds);
  } catch (e) {}

  return payload;
}

function scanFolder_(folder) {
  const outFolders = [];
  const outFiles = [];

  const files = folder.getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (f.isTrashed()) continue;
    const mime = f.getMimeType();
    if (mime === "application/vnd.google-apps.folder") continue;
    const name = f.getName();
    outFiles.push({
      id: f.getId(),
      name: name,
      ext: detectExt_(name, mime),
      mime: mime,
      sizeKB: Math.max(1, Math.round(f.getSize() / 1024)),
      modified: Utilities.formatDate(f.getLastUpdated(), "UTC", "yyyy-MM-dd"),
    });
  }

  const subs = folder.getFolders();
  while (subs.hasNext()) {
    const s = subs.next();
    if (s.isTrashed()) continue;
    const child = scanFolder_(s);
    // Skip completely empty folders so students don't click empty weeks
    if (child.files.length === 0 && child.folders.length === 0) continue;
    outFolders.push({
      id: s.getId(),
      name: s.getName(),
      folders: child.folders,
      files: child.files,
    });
  }

  return { folders: outFolders, files: outFiles };
}

function detectExt_(name, mime) {
  if (mime === "application/vnd.google-apps.document") return "gdoc";
  const m = String(name || "").match(/\.([a-zA-Z0-9]{2,5})$/);
  if (m) return m[1].toLowerCase();
  if (mime === "application/pdf") return "pdf";
  if (mime.indexOf("image/") === 0) return mime.split("/")[1] === "jpeg" ? "jpg" : mime.split("/")[1];
  return "pdf";
}

function syncToGitHub() {
  const props = PropertiesService.getScriptProperties();
  const token = props.getProperty("GITHUB_TOKEN");
  const repo = props.getProperty("GITHUB_REPO") || "r2agg10-beep/year1-commerce-cu";
  const branch = props.getProperty("GITHUB_BRANCH") || "main";
  const path = "data/tree.json";
  if (!token) throw new Error("Add GITHUB_TOKEN in Script Properties");

  const payload = buildTreePayload_(true);
  const content = JSON.stringify(payload, null, 2);
  const headers = { Authorization: "Bearer " + token, Accept: "application/vnd.github+json" };

  let sha = "";
  const getRes = UrlFetchApp.fetch(`https://api.github.com/repos/${repo}/contents/${path}?ref=${branch}`, { headers, muteHttpExceptions: true });
  if (getRes.getResponseCode() === 200) sha = JSON.parse(getRes.getContentText()).sha || "";

  const body = { message: "chore: auto-sync Year 1 tree from Drive", content: Utilities.base64Encode(content, Utilities.Charset.UTF_8), branch };
  if (sha) body.sha = sha;

  UrlFetchApp.fetch(`https://api.github.com/repos/${repo}/contents/${path}`, {
    method: "put",
    contentType: "application/json",
    headers,
    payload: JSON.stringify(body),
    muteHttpExceptions: true,
  });
}
