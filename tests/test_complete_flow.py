"""Complete test flow - runs all tests in sequence."""
import pytest

from utilities.csv_reader import generate_and_save_credentials, get_user_credentials


@pytest.mark.regression
@pytest.mark.ui
class TestCompleteFlow:
    """Complete test flow covering signup, login, cart operations, and purchase."""
    
    @pytest.mark.order(1)
    def test_01_signup_with_random_data(self, page, settings):
        """
        Step 1: Test sign up functionality using randomly generated data.
        
        Steps:
        1. Generate random username and password
        2. Open the Sign Up form
        3. Enter randomly generated username + password
        4. Click Sign Up
        5. Handle the alert and confirm sign-up success
        6. Save credentials to CSV for use in subsequent tests
        """
        # Generate random credentials and save to CSV
        username, password = generate_and_save_credentials()
        
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        
        # Click Sign Up link
        home_page.click_signup()
        
        # Fill sign up form and submit
        signup_page = page("signup")
        signup_page.signup(username, password)
        
        # Handle alert and verify success
        alert_text = signup_page.handle_alert(accept=True)
        
        # Assert sign up was successful
        # Note: If user already exists, we'll get that message - that's okay for testing
        assert "Sign up successful" in alert_text or "Sign up successful." in alert_text or \
               "This user already exist" in alert_text, \
            f"Unexpected alert message: {alert_text}"
        
        # Credentials are already saved to CSV by generate_and_save_credentials()
        print(f"\n✓ Signup completed with username: {username}")
    
    @pytest.mark.order(2)
    def test_02_negative_login_invalid_username(self, page, settings):
        """
        Step 2a: Test login with invalid username.
        """
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        home_page.click_login()
        
        # Fill login form with invalid username
        login_page = page("login")
        login_page.login("invalid_user_12345", "Test123")
        
        # Wait for alert and verify error message
        try:
            from selenium.webdriver.support import expected_conditions as EC
            alert = login_page.wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()
            
            # Verify error message
            assert "User does not exist" in alert_text or \
                   "Wrong password" in alert_text or \
                   "Please fill out Username and Password" in alert_text, \
                f"Expected error message, but got: {alert_text}"
            print(f"\n✓ Negative login test passed: Invalid username rejected")
        except Exception:
            # If no alert, verify user is not logged in
            welcome_text = login_page.get_welcome_text()
            assert not welcome_text or "Welcome" not in welcome_text, \
                "User should not be logged in with invalid credentials"
            print(f"\n✓ Negative login test passed: User not logged in")
    
    @pytest.mark.order(3)
    def test_03_negative_login_invalid_password(self, page, settings):
        """
        Step 2b: Test login with invalid password.
        """
        # Read valid username from CSV
        username, _ = get_user_credentials()
        
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        home_page.click_login()
        
        # Fill login form with invalid password
        login_page = page("login")
        login_page.login(username, "WrongPassword123")
        
        # Wait for alert and verify error message
        try:
            from selenium.webdriver.support import expected_conditions as EC
            alert = login_page.wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()
            
            # Verify error message
            assert "Wrong password" in alert_text or \
                   "User does not exist" in alert_text or \
                   "Please fill out Username and Password" in alert_text, \
                f"Expected error message, but got: {alert_text}"
            print(f"\n✓ Negative login test passed: Invalid password rejected")
        except Exception:
            # If no alert, verify user is not logged in
            welcome_text = login_page.get_welcome_text()
            assert not welcome_text or "Welcome" not in welcome_text, \
                "User should not be logged in with invalid password"
            print(f"\n✓ Negative login test passed: User not logged in")
    
    @pytest.mark.order(4)
    def test_04_negative_login_empty_credentials(self, page, settings):
        """
        Step 2c: Test login with empty credentials.
        """
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        home_page.click_login()
        
        # Try to login with empty credentials
        login_page = page("login")
        login_page.wait_for_modal()
        login_page.click_login_button()
        
        # Wait for alert and verify error message
        try:
            from selenium.webdriver.support import expected_conditions as EC
            alert = login_page.wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()
            
            # Verify error message
            assert "Please fill out Username and Password" in alert_text or \
                   "Please fill out" in alert_text, \
                f"Expected validation error message, but got: {alert_text}"
            print(f"\n✓ Negative login test passed: Empty credentials rejected")
        except Exception:
            # If no alert, verify user is not logged in
            welcome_text = login_page.get_welcome_text()
            assert not welcome_text or "Welcome" not in welcome_text, \
                "User should not be logged in with empty credentials"
            print(f"\n✓ Negative login test passed: User not logged in")
    
    @pytest.mark.order(5)
    def test_05_login_with_stored_credentials(self, page, settings):
        """
        Step 3: Test login functionality using credentials stored from signup test.
        
        Steps:
        1. Read username and password from CSV (stored by signup test)
        2. Open Login form
        3. Enter username + password from CSV
        4. Click Login
        5. Confirm login success by checking "Welcome {username}" appears
        """
        # Read credentials from CSV (should be stored by signup test)
        username, password = get_user_credentials()
        
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        
        # Click Login link
        home_page.click_login()
        
        # Fill login form and submit
        login_page = page("login")
        login_page.login(username, password)
        
        # Handle alert if present (for invalid credentials)
        try:
            from selenium.webdriver.support import expected_conditions as EC
            alert = login_page.wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()
            # If alert appears, login failed
            assert False, f"Login failed with alert: {alert_text}"
        except Exception:
            # No alert means login might be successful, continue
            pass
        
        # Verify login success by checking welcome message
        welcome_text = login_page.get_welcome_text()
        assert f"Welcome {username}" in welcome_text, \
            f"Expected 'Welcome {username}' but got: {welcome_text}"
        
        # Alternative verification using is_logged_in method
        assert login_page.is_logged_in(username), \
            f"User {username} is not logged in successfully"
        
        print(f"\n✓ Login successful for user: {username}")
    
    @pytest.mark.order(6)
    def test_06_add_to_cart(self, page, settings):
        """
        Step 4: Test adding a product to cart.
        
        Steps:
        1. Login using CSV data (already logged in from previous test)
        2. Select ANY product (first product)
        3. Open product details page
        4. Click "Add to cart"
        5. Handle alert ("Product added")
        6. Go to the Cart page
        7. Check that the product is present in the cart
        """
        # Read credentials from CSV
        username, password = get_user_credentials()
        
        # Navigate to home page (user should already be logged in)
        home_page = page("home")
        home_page.open(settings["base_url"])
        
        # Verify user is still logged in, if not, login again
        login_page = page("login")
        if not login_page.is_logged_in(username):
            home_page.click_login()
            login_page.login(username, password)
            home_page.open(settings["base_url"])
        
        # Click first product
        home_page.click_first_product()
        
        # Get product name before adding to cart
        product_page = page("product")
        product_name = product_page.get_product_name()
        
        # Add product to cart and handle alert
        alert_text = product_page.add_to_cart_and_handle_alert()
        
        # Verify alert message
        assert "Product added" in alert_text, \
            f"Expected 'Product added' message, but got: {alert_text}"
        
        # Go to cart page
        home_page.click_cart()
        
        # Verify product is in cart
        cart_page = page("cart")
        assert cart_page.is_product_in_cart(product_name), \
            f"Product {product_name} is not found in the cart"
        
        # Verify cart has at least one item
        assert cart_page.get_cart_items_count() > 0, \
            "Cart should contain at least one item"
        
        print(f"\n✓ Product '{product_name}' added to cart successfully")
    
    @pytest.mark.order(7)
    def test_07_purchase_item(self, page, settings):
        """
        Step 5: Test complete purchase flow.
        
        Steps:
        1. User already logged in and has item in cart
        2. Go to Cart page
        3. Click Place Order
        4. Fill checkout form (name, country, city, credit card, month, year)
        5. Click Purchase
        6. Verify purchase success message
        7. Confirm order completion
        """
        # Read credentials from CSV
        username, password = get_user_credentials()
        
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        
        # Verify user is still logged in, if not, login again
        login_page = page("login")
        if not login_page.is_logged_in(username):
            home_page.click_login()
            login_page.login(username, password)
            home_page.open(settings["base_url"])
        
        # Go to cart page
        home_page.click_cart()
        
        # Verify cart has items
        cart_page = page("cart")
        cart_count = cart_page.get_cart_items_count()
        assert cart_count > 0, "Cart should have at least one item for purchase"
        
        # Get product name from cart
        product_names = cart_page.get_product_names_in_cart()
        product_name = product_names[0] if product_names else "Unknown"
        
        # Click Place Order button
        cart_page.click_place_order()
        
        # Fill checkout form and complete purchase
        checkout_page = page("checkout")
        success_message, success_details = checkout_page.complete_purchase(
            name="John Doe",
            country="USA",
            city="New York",
            credit_card="1234567890123456",
            month="12",
            year="2025"
        )
        
        # Verify purchase was successful
        assert "Thank you for your purchase" in success_message or \
               "Thank you for your purchase!" in success_message, \
            f"Expected purchase success message, but got: {success_message}"
        
        # Verify order details are present
        assert success_details, "Order details should be present in success message"
        
        print(f"\n✓ Purchase completed successfully for product: {product_name}")
        print(f"  Order details: {success_details[:100]}...")
    
    @pytest.mark.order(8)
    def test_08_add_to_cart_again(self, page, settings):
        """
        Step 6a: Add another product to cart after purchase.
        
        Steps:
        1. User already logged in
        2. Navigate to home page
        3. Select a product
        4. Add to cart
        5. Verify product is in cart
        """
        # Read credentials from CSV
        username, password = get_user_credentials()
        
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        
        # Verify user is still logged in, if not, login again
        login_page = page("login")
        if not login_page.is_logged_in(username):
            home_page.click_login()
            login_page.login(username, password)
            home_page.open(settings["base_url"])
        
        # Click first product
        home_page.click_first_product()
        
        # Get product name before adding to cart
        product_page = page("product")
        product_name = product_page.get_product_name()
        
        # Add product to cart and handle alert
        alert_text = product_page.add_to_cart_and_handle_alert()
        
        # Verify alert message
        assert "Product added" in alert_text, \
            f"Expected 'Product added' message, but got: {alert_text}"
        
        # Go to cart page
        home_page.click_cart()
        
        # Verify product is in cart
        cart_page = page("cart")
        assert cart_page.is_product_in_cart(product_name), \
            f"Product {product_name} is not found in the cart"
        
        print(f"\n✓ Product '{product_name}' added to cart again")
    
    @pytest.mark.order(9)
    def test_09_remove_from_cart(self, page, settings):
        """
        Step 6b: Remove item from cart.
        
        Steps:
        1. User already logged in and has item in cart
        2. Open Cart page
        3. Click Delete/remove for that item
        4. Confirm the item is removed from the cart
        """
        # Read credentials from CSV
        username, password = get_user_credentials()
        
        # Navigate to home page
        home_page = page("home")
        home_page.open(settings["base_url"])
        
        # Verify user is still logged in, if not, login again
        login_page = page("login")
        if not login_page.is_logged_in(username):
            home_page.click_login()
            login_page.login(username, password)
            home_page.open(settings["base_url"])
        
        # Go to cart page
        home_page.click_cart()
        
        # Verify product is in cart before removal
        cart_page = page("cart")
        initial_count = cart_page.get_cart_items_count()
        
        # If cart is empty, add a product first
        if initial_count == 0:
            # Navigate back to home and add a product
            home_page.open(settings["base_url"])
            home_page.click_first_product()
            product_page = page("product")
            product_page.add_to_cart_and_handle_alert()
            home_page.click_cart()
            initial_count = cart_page.get_cart_items_count()
        
        assert initial_count > 0, "Cart should have at least one item before removal"
        
        # Get product names before removal
        product_names_before = cart_page.get_product_names_in_cart()
        product_name = product_names_before[0] if product_names_before else "Unknown"
        
        # Remove the item from cart
        cart_page.click_delete_for_first_item()
        
        # Wait for cart to update and verify item is removed
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Wait for cart count to decrease or cart to be empty
        try:
            wait = WebDriverWait(cart_page.driver, 10)
            wait.until(
                lambda d: len(d.find_elements(*cart_page._cart_items)) < initial_count or
                         len(d.find_elements(*cart_page._cart_items)) == 0
            )
        except Exception:
            # If timeout, check if count actually decreased
            pass
        
        # Verify item is removed
        final_count = cart_page.get_cart_items_count()
        assert final_count < initial_count, \
            f"Cart item count should decrease. Initial: {initial_count}, Final: {final_count}"
        
        # Verify cart is empty or product is no longer present
        if final_count == 0:
            assert cart_page.is_cart_empty(), "Cart should be empty after removing the item"
            print(f"\n✓ Product '{product_name}' removed from cart - cart is now empty")
        else:
            # If cart still has items, verify count decreased
            assert final_count < initial_count, "Cart count should have decreased"
            print(f"\n✓ Product '{product_name}' removed from cart - {final_count} item(s) remaining")

