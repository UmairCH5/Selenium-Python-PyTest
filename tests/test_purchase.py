"""Test cases for Item Purchase functionality."""
import pytest

from utilities.csv_reader import get_user_credentials


@pytest.mark.regression
@pytest.mark.ui
def test_item_purchase(page, settings):
    """
    Test complete purchase flow.
    
    Steps:
    1. Login using CSV data
    2. Add a product to cart
    3. Go to Cart page
    4. Click Place Order
    5. Fill checkout form (name, country, city, credit card, month, year)
    6. Click Purchase
    7. Verify purchase success message
    8. Confirm order completion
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
    alert_text = product_page.add_to_cart_and_handle_alert()
    assert "Product added" in alert_text, "Product was not added to cart"
    
    # Go to cart page
    home_page.click_cart()
    
    # Verify product is in cart
    cart_page = page("cart")
    assert cart_page.is_product_in_cart(product_name), \
        f"Product {product_name} is not found in the cart"
    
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

