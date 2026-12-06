"use strict";
// Web server tĩnh dùng Node.js, không cần Python hay npm install.
// Chạy từ thư mục dự án: node scripts/start-site.cjs
const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");

const ROOT = path.resolve(__dirname, "..", "web");
const HOST = "127.0.0.1";
const PORT = Number(process.env.PORT || 8000);
const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".ico": "image/x-icon"
};

const server = http.createServer((req, res) => {
  if (req.method !== "GET" && req.method !== "HEAD") {
    res.writeHead(405, { "Content-Type": "text/plain; charset=utf-8", Allow: "GET, HEAD" });
    res.end("Method not allowed");
    return;
  }
  let relativePath;
  try {
    relativePath = decodeURIComponent(new URL(req.url, `http://${HOST}:${PORT}`).pathname)
      .replace(/^[/\\]+/, "") || "index.html";
  } catch {
    res.writeHead(400); res.end("Bad request"); return;
  }
  const absolutePath = path.resolve(ROOT, relativePath);
  const relativeToRoot = path.relative(ROOT, absolutePath);
  if (relativeToRoot.startsWith("..") || path.isAbsolute(relativeToRoot)) {
    res.writeHead(403); res.end("Forbidden"); return;
  }
  fs.readFile(absolutePath, (error, data) => {
    if (error) {
      res.writeHead(error.code === "ENOENT" || error.code === "EISDIR" ? 404 : 500,
        { "Content-Type": "text/plain; charset=utf-8" });
      res.end("File unavailable");
      return;
    }
    res.writeHead(200, {"Content-Type": MIME[path.extname(absolutePath).toLowerCase()] || "application/octet-stream", "Cache-Control": "no-store"});
    res.end(req.method === "HEAD" ? undefined : data);
  });
});
server.on("error", error => {
  console.error(`Khong mo duoc web server: ${error.message}`);
  if (error.code === "EADDRINUSE") console.error(`Cong ${PORT} dang duoc su dung.`);
  process.exitCode = 1;
});
server.listen(PORT, HOST, () => {
  console.log(`Yuki Store dang chay tai http://${HOST}:${PORT}/index.html`);
  console.log("Nhan Ctrl+C de dung web server.");
});
