package vn.yukistore.asm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import java.time.Duration;

public class CartPage {
    private final WebDriver driver;
    private final WebDriverWait wait;
    public CartPage(WebDriver driver) {
        this.driver = driver; this.wait = new WebDriverWait(driver, Duration.ofSeconds(12));
    }
    public int productRowCount() {
        return Math.max(0, driver.findElements(By.cssSelector("#cart-items table tr")).size() - 1);
    }
    public String content() { return driver.findElement(By.id("cart-items")).getText(); }
    public void incrementQuantity(int productId) {
        driver.findElement(By.cssSelector("button[onclick='updateQuantity(" + productId + ", 1)']")).click();
    }
    public void decrementQuantity(int productId) {
        driver.findElement(By.cssSelector("button[onclick='updateQuantity(" + productId + ", -1)']")).click();
    }
    public void remove(int productId) {
        driver.findElement(By.cssSelector("button[onclick='removeFromCart(" + productId + ")']")).click();
    }
    public void confirmDelete() {
        wait.until(ExpectedConditions.alertIsPresent()).accept();
    }
    public void cancelDelete() {
        wait.until(ExpectedConditions.alertIsPresent()).dismiss();
    }
}
