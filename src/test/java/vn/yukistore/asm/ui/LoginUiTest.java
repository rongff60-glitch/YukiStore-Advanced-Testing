package vn.yukistore.asm.ui;

import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import vn.yukistore.asm.infra.BrowserTestBase;
import vn.yukistore.asm.pages.LoginPage;

import static org.junit.jupiter.api.Assertions.*;

/** Y4: Login flows with seeded isolated test user. */
public class LoginUiTest extends BrowserTestBase {
    @Test @Tag("smoke")
    void LOGIN_UI_01_validLoginUsingUsername() {
        seedUser();
        new LoginPage(driver).fill("testuser", "Secret123").submit();
        acceptAlert();
        assertAt("index.html");
        String current = (String) js("return localStorage.getItem('YukiCurrentUser')");
        assertTrue(current.contains("testuser"));
    }

    @Test
    void LOGIN_UI_02_wrongPasswordIsRejected() {
        seedUser();
        var page = new LoginPage(driver).fill("testuser", "bad-password");
        page.submit();
        assertTrue(page.error("general-login-error").contains("không chính xác"));
        assertAt("login.html");
    }

    @Test
    void LOGIN_UI_03_emailLoginCaseInsensitive() {
        seedUser();
        new LoginPage(driver).fill("TEST@EXAMPLE.COM", "Secret123").submit();
        acceptAlert();
        assertAt("index.html");
    }
}
