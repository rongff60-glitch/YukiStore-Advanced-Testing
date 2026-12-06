package vn.yukistore.asm.ui;

import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import vn.yukistore.asm.infra.BrowserTestBase;
import vn.yukistore.asm.pages.CartPage;
import vn.yukistore.asm.pages.ProductsPage;

import static org.junit.jupiter.api.Assertions.*;

/** Y4: CRUD of CART ITEMS, not CRUD of the static products catalog. */
public class CartCrudUiTest extends BrowserTestBase {
    private CartPage createAndOpenCart() {
        openClean("products.html");
        new ProductsPage(driver).addFirstProductToCart();   // CREATE (from product catalog)
        openPage("cart.html");
        return new CartPage(driver);
    }

    @Test @Tag("smoke")
    void CART_UI_01_createAndReadCartItem() {
        var cart = createAndOpenCart();
        assertEquals(1, cart.productRowCount());              // READ
        assertTrue(cart.content().contains("Áo thun nam"));
        assertTrue(cart.content().contains("150.000"));
    }

    @Test @Tag("smoke")
    void CART_UI_02_updateQuantity() {
        var cart = createAndOpenCart();
        cart.incrementQuantity(1);                           // UPDATE
        assertEquals(2L, ((Number)js("return JSON.parse(localStorage.getItem('YukiCart'))[0].quantity")).longValue());
        assertTrue(cart.content().contains("300.000"));
        cart.decrementQuantity(1);
        assertEquals(1L, ((Number)js("return JSON.parse(localStorage.getItem('YukiCart'))[0].quantity")).longValue());
    }

    @Test @Tag("smoke")
    void CART_UI_03_confirmDeletion() {
        var cart = createAndOpenCart();
        cart.remove(1);                                      // DELETE
        cart.confirmDelete();
        assertEquals(0, cart.productRowCount());
        assertTrue(cart.content().contains("Giỏ hàng của bạn đang trống"));
        assertEquals("[]", js("return localStorage.getItem('YukiCart')"));
    }

    @Test
    void CART_UI_04_cancelDeletionKeepsItem() {
        var cart = createAndOpenCart();
        cart.remove(1);
        cart.cancelDelete();
        assertEquals(1, cart.productRowCount());
    }

    @Test
    void CART_UI_05_minimumQuantityIsOne() {
        var cart = createAndOpenCart();
        cart.decrementQuantity(1);
        assertEquals(1L, ((Number)js("return JSON.parse(localStorage.getItem('YukiCart'))[0].quantity")).longValue());
    }
}
