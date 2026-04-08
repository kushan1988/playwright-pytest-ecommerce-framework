from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.data_loader import load_test_data

data = load_test_data()

def test_add_to_cart(page,logger):
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    # Step 1: Login
    logger.info("Starting login test")
    login.load()
    login.login(data["username"], data["password"])
    assert "inventory" in page.url

    # Step 2: Add item
    logger.info("Adding item to cart")
    inventory.add_item_to_cart()

    # Step 3: Validate cart badge
    logger.info("Validating cart page")
    assert inventory.get_cart_count() == "1"

    # Step 4: Go to cart
    logger.info("Validating Go to cart")
    inventory.go_to_cart()
    assert "cart" in page.url

    # Step 5: Validate item in cart
    assert cart.get_cart_items_count() == 1

def test_remove_from_cart(page,logger):
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    logger.info("Starting login test")
    login.load()
    login.login(data["username"], data["password"])
    
    logger.info("Adding item to cart")
    inventory.add_item_to_cart()
    inventory.go_to_cart()

    logger.info("Removing item from cart")
    cart.remove_item()

    assert cart.get_cart_items_count() == 0