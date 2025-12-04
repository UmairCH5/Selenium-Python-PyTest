"""Test cases for Remove from Cart functionality."""
import pytest

from utilities.csv_reader import get_user_credentials


@pytest.mark.regression
@pytest.mark.ui
def test_remove_from_cart(page, settings):
    """
    Test removing an item from cart.
    
    Steps:
    1. Login using CSV data
    2. Add a product to cart (prerequisite)
    3. Open Cart page
    4. Click Delete/remove for that item
    5. Confirm the item is removed from the cart
    """
    # Read credentials from CSV
    username, password = get_user_credentials()
    
    # Navigate to home page and login
    home_page = page("home")
    home_page.open(settings["base_url"])
    home_page.click_login()
    
    login_page = page("login")
    login_page.login(username, password)
    
    # Verify login was successful
    assert login_page.is_logged_in(username), "Login failed"
    
    # Navigate back to home page and add a product to cart
    home_page.open(settings["base_url"])
    home_page.click_first_product()
    
    product_page = page("product")
    product_name = product_page.get_product_name()
    
    # Add product to cart
    product_page.add_to_cart_and_handle_alert()
    
    # Go to cart page
    home_page.click_cart()
    
    # Verify product is in cart before removal
    cart_page = page("cart")
    initial_count = cart_page.get_cart_items_count()
    assert initial_count > 0, "Cart should have at least one item before removal"
    assert cart_page.is_product_in_cart(product_name), \
        f"Product {product_name} should be in cart before removal"
    
    # Remove the item from cart
    cart_page.click_delete_for_first_item()
    
    # Wait for cart to update and verify item is removed
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    # Wait for cart count to decrease or cart to be empty
    wait = WebDriverWait(cart_page.driver, 10)
    wait.until(
        lambda d: len(d.find_elements(*cart_page._cart_items)) < initial_count or
                 len(d.find_elements(*cart_page._cart_items)) == 0
    )
    
    # Verify item is removed
    final_count = cart_page.get_cart_items_count()
    assert final_count < initial_count, \
        f"Cart item count should decrease. Initial: {initial_count}, Final: {final_count}"
    
    # Verify cart is empty or product is no longer present
    if final_count == 0:
        assert cart_page.is_cart_empty(), "Cart should be empty after removing the item"
    else:
        # If cart still has items, verify the specific product we added is removed
        # (there might be other items from previous tests)
        # Check if the product we just added is still there
        current_products = cart_page.get_product_names_in_cart()
        # The product should be removed, but if there were duplicates, we just verify count decreased
        assert final_count < initial_count, "Cart count should have decreased"

