package vn.yukistore.asm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

/** Page Object for register.html. Locators follow the existing source IDs. */
public class RegisterPage {
    private final WebDriver driver;
    public RegisterPage(WebDriver driver) { this.driver = driver; }
    private RegisterPage set(String id, String value) {
        var input = driver.findElement(By.id(id));
        input.clear(); input.sendKeys(value);
        return this;
    }
    public RegisterPage fill(String name, String username, String email, String phone,
                             String password, String confirm) {
        return set("regName", name).set("regUsername", username).set("regEmail", email)
            .set("regPhone", phone).set("regPass", password).set("regConfirmPass", confirm);
    }
    public void submit() { driver.findElement(By.cssSelector("#register-form-page button[type='submit']")).click(); }
    public String error(String field) { return driver.findElement(By.id("err-" + field)).getText(); }
}
