"""Test cases for Add to Cart functionality."""
import pytest

from utilities.csv_reader import get_user_credentials


@pytest.mark.regression
@pytest.mark.ui
def test_add_to_cart(page, settings):
    """
    Test adding a product to cart.
    
    Steps:
    1. Login using CSV data
    2. Select ANY product (first product)
    3. Open product details page
    4. Click "Add to cart"
    5. Handle alert ("Product added")
    6. Go to the Cart page
    7. Check that the product is present in the cart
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
    
    # Navigate back to home page and click first product
    home_page.open(settings["base_url"])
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

