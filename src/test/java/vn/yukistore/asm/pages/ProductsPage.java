package vn.yukistore.asm.pages;

import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.TimeoutException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/**
 * Y4 - Page Object for selecting a product from the real Yuki Store UI.
 * The source application has onclick="addToCart(1)" on the first product.
 */
public class ProductsPage {
    private static final By PRODUCT_CARD = By.cssSelector("#all-products .product-card");
    private static final By FIRST_ADD_BUTTON =
        By.cssSelector("#all-products .product-card button[onclick='addToCart(1)']");

    private final WebDriver driver;
    private final WebDriverWait wait;

    public ProductsPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(30));
    }

    public void addFirstProductToCart() {
        try {
            // Wait for the page to render the dynamic cards instead of guessing a delay.
            WebElement button = wait.until(ExpectedConditions.elementToBeClickable(FIRST_ADD_BUTTON));
            button.click();
            // Verify the user's click has really changed the cart state.
            wait.until(d -> Boolean.TRUE.equals(((JavascriptExecutor) d).executeScript(
                "const cart = JSON.parse(localStorage.getItem('YukiCart') || '[]');" +
                "return cart.some(item => item.id === 1 && item.quantity >= 1);"
            )));
        } catch (TimeoutException e) {
            Object state = ((JavascriptExecutor) driver).executeScript("return document.readyState");
            int cards = driver.findElements(PRODUCT_CARD).size();
            throw new AssertionError(
                "Khong tim thay / chua them duoc san pham 1. url=" + driver.getCurrentUrl()
                + ", document.readyState=" + state + ", so the san pham=" + cards
                + ". Kiem tra viec render trang products.html va tai nguyen ngoai.", e);
        }
    }
}
