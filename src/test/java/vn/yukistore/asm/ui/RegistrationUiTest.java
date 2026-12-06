package vn.yukistore.asm.ui;

import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import vn.yukistore.asm.infra.BrowserTestBase;
import vn.yukistore.asm.pages.RegisterPage;

import static org.junit.jupiter.api.Assertions.*;

/** Y4: Register user via actual browser form. */
public class RegistrationUiTest extends BrowserTestBase {
    @Test @Tag("smoke")
    void REG_UI_01_validRegistrationPersistsUser() {
        openClean("register.html");
        var page = new RegisterPage(driver).fill("Nguyen Test", "testuser", "test@example.com", "0912345678", "Secret123", "Secret123");
        page.submit();
        acceptAlert();
        assertAt("login.html");
        String stored = (String) js("return localStorage.getItem('YukiUsers')");
        assertTrue(stored.contains("testuser"), "Registered user should be stored in localStorage");
    }

    @Test
    void REG_UI_02_invalidEmailProducesInlineError() {
        openClean("register.html");
        var page = new RegisterPage(driver).fill("Nguyen Test", "testuser", "not-an-email", "0912345678", "Secret123", "Secret123");
        page.submit();
        assertEquals("Định dạng email không hợp lệ!", page.error("regEmail"));
        assertAt("register.html");
    }

    @Test
    void REG_UI_03_wrongPasswordConfirmationIsRejected() {
        openClean("register.html");
        var page = new RegisterPage(driver).fill("Nguyen Test", "testuser", "test@example.com", "0912345678", "Secret123", "Wrong999");
        page.submit();
        assertEquals("Mật khẩu xác nhận không trùng khớp!", page.error("regConfirmPass"));
        assertAt("register.html");
    }
}
