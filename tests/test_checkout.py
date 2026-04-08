from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_loader import load_test_data

data = load_test_data()

def test_complete_checkout(page,logger):
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # Login
    logger.info("Starting login test")
    login.load()
    login.login(data["username"], data["password"])
    assert "inventory" in page.url

    # Add item
    logger.info("Adding item to cart")
    inventory.add_item_to_cart()
    inventory.go_to_cart()

    # Checkout
    logger.info("Validating checkout")
    cart.click_checkout()
    checkout.enter_details(data["first_name"], data["last_name"], data["zip"])
    checkout.finish_checkout()

    # Validate success
    assert "Thank you" in checkout.get_success_message()