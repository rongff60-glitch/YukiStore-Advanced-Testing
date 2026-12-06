package vn.yukistore.asm.infra;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

/** Local-only static web server. No backend or external hosting is required. */
public final class StaticWebServer {
    private static HttpServer server;
    private static final Path ROOT = Path.of("web").toAbsolutePath().normalize();

    private StaticWebServer() {}

    public static synchronized String start() throws IOException {
        if (server == null) {
            server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
            server.createContext("/", StaticWebServer::serve);
            server.start();
        }
        return "http://127.0.0.1:" + server.getAddress().getPort();
    }

    public static synchronized void stop() {
        if (server != null) {
            server.stop(0);
            server = null;
        }
    }

    private static void serve(HttpExchange exchange) throws IOException {
        String raw = exchange.getRequestURI().getPath();
        // Test infrastructure only: minimal, same-origin HTML for clearing storage.
        // It is served from memory and does not change the Yuki Store web files.
        if ("/__selenium_setup__.html".equals(raw)) {
            byte[] body = "<!doctype html><html><head><meta charset=\"utf-8\"></head><body>test setup</body></html>"
                .getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", "text/html; charset=utf-8");
            exchange.getResponseHeaders().set("Cache-Control", "no-store");
            exchange.sendResponseHeaders(200, body.length);
            try (var out = exchange.getResponseBody()) { out.write(body); }
            return;
        }
        String rel = raw.equals("/") ? "index.html" : raw.substring(1);
        Path file = ROOT.resolve(rel).normalize();
        if (!file.startsWith(ROOT) || !Files.isRegularFile(file)) {
            exchange.sendResponseHeaders(404, -1);
            exchange.close();
            return;
        }
        String type = "text/plain; charset=utf-8";
        if (rel.endsWith(".html")) type = "text/html; charset=utf-8";
        else if (rel.endsWith(".js")) type = "application/javascript; charset=utf-8";
        else if (rel.endsWith(".css")) type = "text/css; charset=utf-8";
        byte[] bytes = Files.readAllBytes(file);
        exchange.getResponseHeaders().set("Content-Type", type);
        exchange.getResponseHeaders().set("Cache-Control", "no-store");
        // This server is used only for Selenium tests. Keep the original
        // HTML/CSS/JS intact while avoiding flaky third-party CDN/image loads.
        // The normal Node.js server is unaffected. For a visual test with
        // remote assets, pass -Dtest.allowExternalAssets=true to Maven.
        if (rel.endsWith(".html") && !Boolean.getBoolean("test.allowExternalAssets")) {
            exchange.getResponseHeaders().set("Content-Security-Policy",
                "default-src 'self' data: blob:; "
                + "style-src 'self' 'unsafe-inline' data:; "
                + "script-src 'self' 'unsafe-inline'; "
                + "img-src 'self' data: blob:; "
                + "font-src 'self' data:; connect-src 'self'");
        }
        exchange.sendResponseHeaders(200, bytes.length);
        try (var out = exchange.getResponseBody()) { out.write(bytes); }
    }
}
