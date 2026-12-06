package vn.yukistore.asm.unit;

import org.junit.jupiter.api.Tag;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.Arguments;
import org.junit.jupiter.params.provider.MethodSource;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.concurrent.TimeUnit;
import java.util.stream.Stream;

import static org.junit.jupiter.api.Assertions.*;

/** Y3: JUnit assertions over observable results of the actual main.js via Node vm. */
public class BusinessRuleUnitTest {
    static Stream<Arguments> businessCases() {
        return Stream.of(
            Arguments.of("REG_REQUIRED_NAME", "Họ và tên không được để trống!"),
            Arguments.of("REG_REQUIRED_USERNAME", "Tên đăng nhập không được để trống!"),
            Arguments.of("REG_REQUIRED_EMAIL", "Địa chỉ email không được để trống!"),
            Arguments.of("REG_BAD_EMAIL", "Định dạng email không hợp lệ!"),
            Arguments.of("REG_BAD_PHONE_9", "Số điện thoại phải gồm đúng 10 chữ số và bắt đầu bằng số 0 (Ví dụ: 0912345678)!"),
            Arguments.of("REG_BAD_PHONE_NO_ZERO", "Số điện thoại phải gồm đúng 10 chữ số và bắt đầu bằng số 0 (Ví dụ: 0912345678)!"),
            Arguments.of("REG_SHORT_PASSWORD", "Mật khẩu phải có tối thiểu 6 ký tự!"),
            Arguments.of("REG_PASSWORD_MISMATCH", "Mật khẩu xác nhận không trùng khớp!"),
            Arguments.of("REG_DUP_USERNAME", "Tên đăng nhập này đã được sử dụng!"),
            Arguments.of("REG_DUP_EMAIL", "Email này đã được đăng ký trước đó!"),
            Arguments.of("REG_OK", "testuser|login.html"),
            Arguments.of("LOGIN_REQUIRED_ID", "Vui lòng nhập tên đăng nhập hoặc email!"),
            Arguments.of("LOGIN_REQUIRED_PASSWORD", "Vui lòng nhập mật khẩu!"),
            Arguments.of("LOGIN_WRONG_PASSWORD", "❌ Tên đăng nhập hoặc mật khẩu không chính xác!"),
            Arguments.of("LOGIN_BY_USERNAME", "testuser|index.html"),
            Arguments.of("LOGIN_BY_EMAIL_CASE_INSENSITIVE", "testuser|index.html"),
            Arguments.of("CART_CREATE", "1:1"),
            Arguments.of("CART_CREATE_EXISTING", "1:2"),
            Arguments.of("CART_READ_TOTAL", "550000"),
            Arguments.of("CART_UPDATE_PLUS", "2"),
            Arguments.of("CART_UPDATE_MIN_ONE", "1"),
            Arguments.of("CART_DELETE_CANCEL", "1"),
            Arguments.of("CART_DELETE_CONFIRM", "0"),
            Arguments.of("CART_CHECKOUT_GUEST_BLOCK", "login.html"),
            Arguments.of("CART_CHECKOUT_EMPTY_BLOCK", "BLOCKED"),
            Arguments.of("VOUCHER_YUKI20", "50000"),
            Arguments.of("VOUCHER_FREESHIP", "30000"),
            Arguments.of("VOUCHER_INVALID", "0"),
            Arguments.of("SHIPPING_BELOW_THRESHOLD", "30000"),
            Arguments.of("SHIPPING_AT_THRESHOLD", "0")
        );
    }

    @ParameterizedTest(name = "Y3 {0}")
    @MethodSource("businessCases")
    @Tag("unit")
    void testRealJavaScriptBusinessLogic(String caseId, String expected) throws Exception {
        String output = invokeNode(caseId);
        assertEquals(expected, output, "Business rule mismatch: " + caseId);
    }

    private static String invokeNode(String caseId) throws IOException, InterruptedException {
        Path runner = Path.of("tests", "js", "business-case-runner.cjs").toAbsolutePath();
        Process process = new ProcessBuilder("node", runner.toString(), caseId)
            .directory(Path.of("").toAbsolutePath().toFile())
            .redirectErrorStream(true)
            .start();
        boolean finished = process.waitFor(15, TimeUnit.SECONDS);
        if (!finished) {
            process.destroyForcibly();
            fail("Node.js test fixture timeout for " + caseId);
        }
        String output = new String(process.getInputStream().readAllBytes(), StandardCharsets.UTF_8);
        assertEquals(0, process.exitValue(), "Node.js fixture failed: " + caseId + "\n" + output);
        return output;
    }
}
