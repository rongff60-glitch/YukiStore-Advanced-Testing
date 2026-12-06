package vn.yukistore.asm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class LoginPage {
    private final WebDriver driver;
    public LoginPage(WebDriver driver) { this.driver = driver; }
    public LoginPage fill(String login, String password) {
        var u = driver.findElement(By.id("loginUser")); u.clear(); u.sendKeys(login);
        var p = driver.findElement(By.id("loginPass")); p.clear(); p.sendKeys(password);
        return this;
    }
    public void submit() { driver.findElement(By.cssSelector("#login-form-page button[type='submit']")).click(); }
    public String error(String id) { return driver.findElement(By.id(id)).getText(); }
}
