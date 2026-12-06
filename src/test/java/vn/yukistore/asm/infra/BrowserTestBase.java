package vn.yukistore.asm.infra;

import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.PageLoadStrategy;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.edge.EdgeDriver;
import org.openqa.selenium.edge.EdgeOptions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Y4 fixture: isolated localStorage and selectable browser.
 *
 * Browser selection (Windows / VS Code / PowerShell):
 *   mvn "-Dbrowser=brave" "-Dheadless=false" "-Dtest=CartCrudUiTest" test
 *   mvn "-Dbrowser=edge"  "-Dheadless=false" "-Dtest=CartCrudUiTest" test
 *   mvn "-Dbrowser=coccoc" "-Dheadless=false" "-Dtest=CartCrudUiTest" test
 *
 * Browser binaries for Brave and Coc Coc are autodetected from common Windows
 * installation folders. Override detection when needed:
 *   mvn "-Dbrowser=brave" "-DbrowserBinary=C:/Custom/Path/brave.exe" test
 */
public abstract class BrowserTestBase {
    protected WebDriver driver;
    protected WebDriverWait wait;
    protected static String baseUrl;

    @BeforeAll
    protected static void startWebSite() throws Exception { baseUrl = StaticWebServer.start(); }

    @AfterAll
    protected static void stopWebSite() { StaticWebServer.stop(); }

    @BeforeEach
    protected void initDriver() {
        String browser = System.getProperty("browser", "brave").trim().toLowerCase(Locale.ROOT);
        boolean headless = Boolean.parseBoolean(System.getProperty("headless", "true"));
        String specifiedBinary = System.getProperty("browserBinary", "").trim();

        if (browser.equals("edge")) {
            EdgeOptions options = new EdgeOptions();
            options.setPageLoadStrategy(PageLoadStrategy.NONE);
            configureEdge(options, headless);
            if (!specifiedBinary.isEmpty()) options.setBinary(checkedBinary(specifiedBinary));
            driver = new EdgeDriver(options);
        } else if (browser.equals("brave") || browser.equals("coccoc") || browser.equals("chrome")) {
            ChromeOptions options = new ChromeOptions();
            options.setPageLoadStrategy(PageLoadStrategy.NONE);
            configureChrome(options, headless);
            if (!specifiedBinary.isEmpty()) {
                options.setBinary(checkedBinary(specifiedBinary));
            } else if (!browser.equals("chrome")) {
                options.setBinary(findWindowsBinary(browser));
            }
            driver = new ChromeDriver(options);
        } else {
            throw new IllegalArgumentException(
                "Trinh duyet khong ho tro: " + browser + ". Dung brave, edge, coccoc hoac chrome.");
        }

        driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(15));
        wait = new WebDriverWait(driver, Duration.ofSeconds(20));
        // Initialize the origin without opening the image-heavy storefront.
        // Each test starts with a clean, isolated localStorage state.
        resetStorage();
    }

    private static void configureChrome(ChromeOptions options, boolean headless) {
        if (headless) options.addArguments("--headless=new");
        options.addArguments("--window-size=1440,900", "--disable-dev-shm-usage", "--no-sandbox");
    }

    private static void configureEdge(EdgeOptions options, boolean headless) {
        if (headless) options.addArguments("--headless=new");
        options.addArguments("--window-size=1440,900", "--disable-dev-shm-usage", "--no-sandbox");
    }

    private static String checkedBinary(String path) {
        Path binary = Path.of(path);
        if (!Files.isRegularFile(binary)) {
            throw new IllegalArgumentException("Khong tim thay browserBinary: " + binary
                + ". Kiem tra lai duong dan file .exe.");
        }
        return binary.toAbsolutePath().toString();
    }

    private static String findWindowsBinary(String browser) {
        String relative = browser.equals("brave")
            ? "BraveSoftware/Brave-Browser/Application/brave.exe"
            : "CocCoc/Browser/Application/browser.exe";

        List<Path> candidates = new ArrayList<>();
        for (String env : List.of("PROGRAMFILES", "ProgramW6432", "PROGRAMFILES(X86)", "LOCALAPPDATA")) {
            String root = System.getenv(env);
            if (root != null && !root.isBlank()) candidates.add(Path.of(root, relative));
        }
        candidates.add(Path.of("C:/Program Files", relative));
        candidates.add(Path.of("C:/Program Files (x86)", relative));

        for (Path candidate : candidates) {
            if (Files.isRegularFile(candidate)) return candidate.toAbsolutePath().toString();
        }
        throw new IllegalStateException("Khong tim thay file .exe cua " + browser
            + " tai vi tri mac dinh. Hay chay voi -DbrowserBinary=C:/duong/dan/den/browser.exe");
    }

    @AfterEach
    protected void teardown() { if (driver != null) driver.quit(); }

    /**
     * PageLoadStrategy.NONE prevents Brave from waiting for external images/CDN
     * on every navigation. The test instead waits for an observable page state.
     * The Java-only test server also blocks remote visual resources by default.
     */
    protected void openPage(String page) {
        driver.get(baseUrl + "/" + page);
        waitForPage(page);
    }

    private void waitForPage(String page) {
        WebDriverWait pageWait = new WebDriverWait(driver, Duration.ofSeconds(25));
        pageWait.until(d -> {
            try {
                if (!d.getCurrentUrl().endsWith("/" + page)) return false;
                JavascriptExecutor js = (JavascriptExecutor) d;
                boolean parsed = Boolean.TRUE.equals(js.executeScript(
                    "return document.readyState !== 'loading'"));
                if (!parsed) return false;

                // Verify the expected page, not a previous document still
                // visible while asynchronous navigation is starting.
                switch (page) {
                    case "__selenium_setup__.html":
                        return !d.findElements(By.tagName("body")).isEmpty();
                    case "products.html":
                        return !d.findElements(By.cssSelector(
                            "#all-products .product-card")).isEmpty();
                    case "cart.html":
                        if (d.findElements(By.id("cart-items")).isEmpty()) return false;
                        return !d.findElements(By.cssSelector("#cart-items table")).isEmpty()
                            || d.findElement(By.id("cart-items")).getText()
                                .contains("Giỏ hàng của bạn đang trống");
                    case "register.html":
                        return !d.findElements(By.id("regName")).isEmpty()
                            && Boolean.TRUE.equals(js.executeScript(
                                "return typeof handleRegisterPage === 'function'"));
                    case "login.html":
                        return !d.findElements(By.id("loginUser")).isEmpty()
                            && Boolean.TRUE.equals(js.executeScript(
                                "return typeof handleLoginPage === 'function'"));
                    default:
                        return !d.findElements(By.tagName("body")).isEmpty();
                }
            } catch (WebDriverException e) {
                // A short-lived execution-context/DOM error can occur during
                // async navigation; retry until the explicit wait expires.
                return false;
            }
        });
    }

    /** Each test starts with isolated storage on the same local origin. */
    private void resetStorage() {
        openPage("__selenium_setup__.html");
        js("localStorage.clear();sessionStorage.clear();"
            + "localStorage.setItem('YukiCart','[]');"
            + "localStorage.setItem('YukiUsers','[]')");
    }

    protected void openClean(String page) {
        resetStorage();
        openPage(page);
    }

    protected Object js(String script) { return ((JavascriptExecutor)driver).executeScript(script); }

    protected void seedUser() {
        openPage("login.html");
        js("localStorage.setItem('YukiUsers', JSON.stringify([{fullname:'Nguyen Test', username:'testuser', email:'test@example.com',phone:'0912345678', password:'Secret123'}]))");
        driver.navigate().refresh();
        waitForPage("login.html");
    }

    protected void acceptAlert() {
        wait.until(d -> {
            try { return d.switchTo().alert(); }
            catch (NoAlertPresentException e) { return null; }
        }).accept();
    }

    protected void assertAt(String pageName) {
        wait.until(d -> d.getCurrentUrl().endsWith("/" + pageName));
        assertTrue(driver.getCurrentUrl().endsWith("/" + pageName));
    }
}
