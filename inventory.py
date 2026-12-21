
from datetime import datetime, date
import math

from logger_setup import log_info, log_warning, log_error


class Product:

    def __init__(self, product_id, name, batches, minimum_stock):

        self.product_id = product_id
        self.name = name
        self.batches = batches
        self.minimum_stock = minimum_stock

    def available_stock(self):

        today = date.today()
        total = 0

        for batch in self.batches:

            expiry = datetime.strptime(
                batch["expiry"], "%d-%m-%Y"
            ).date()

            if expiry >= today:
                total += batch["quantity"]

        return total


def check_low_stock(product):

    available = product.available_stock()

    if available <= product.minimum_stock:

        message = (
            "LOW STOCK ALERT: "
            + product.name
            + " | Available: "
            + str(available)
            + " | Minimum Required: "
            + str(product.minimum_stock)
        )

        print(message)
        log_warning(message)

        return True

    print("Stock level is sufficient for", product.name)

    return False


def get_number(message):

    while True:

        try:
            value = float(input(message))

            if not math.isfinite(value) or value < 0:
                print("Enter a valid non-negative number")
                continue

            return value

        except ValueError:
            print("Enter a valid number")


def get_date(message):

    while True:

        try:
            expiry = datetime.strptime(
                input(message).strip(),
                "%d-%m-%Y"
            ).date()

            if expiry < date.today():
                print("Cannot enter an expired batch")
                continue

            return expiry

        except ValueError:
            print("Enter date in DD-MM-YYYY format")


def select_product(data):

    print("\n===== PRODUCT MASTER =====")

    for product_id, details in data["products"].items():
        print(product_id, "-", details["name"])

    while True:

        product_id = input("\nEnter Product ID: ").strip().upper()

        if product_id not in data["products"]:
            print("Wrong Product ID. Try again.")
            log_warning("Invalid product ID: " + product_id)
            continue

        details = data["products"][product_id]

        print("Selected Product:", details["name"])

        confirm = input("Confirm? (yes/no): ").strip().lower()

        if confirm == "yes":

            return Product(
                product_id,
                details["name"],
                details["batches"],
                details["minimum_stock"]
            )

        print("Select the product again.")


def add_incoming_stock(product):

    invoice_quantity = get_number("Invoice Incoming Quantity: ")

    received_quantity = get_number("Actually Received Quantity: ")

    if received_quantity > 0:

        batch_id = input("New Batch ID: ").strip()

        while (
            not batch_id
            or any(batch["id"] == batch_id for batch in product.batches)
        ):

            print("Batch ID cannot be empty or duplicate")
            batch_id = input("Enter another Batch ID: ").strip()

        expiry = get_date("Batch Expiry Date (DD-MM-YYYY): ")

        product.batches.append({
            "id": batch_id,
            "quantity": received_quantity,
            "expiry": expiry.strftime("%d-%m-%Y")
        })

    if invoice_quantity != received_quantity:

        print("WARNING: Invoice and received quantity mismatch")

        log_warning(
            "Invoice and received quantity mismatch for "
            + product.product_id
        )

    return invoice_quantity, received_quantity


def dispose_expired_stock(product, disposal_log):

    today = date.today()
    disposed = 0

    for batch in product.batches:

        expiry = datetime.strptime(
            batch["expiry"], "%d-%m-%Y"
        ).date()

        if expiry < today and batch["quantity"] > 0:

            quantity = batch["quantity"]

            print(
                "Expired Batch:",
                batch["id"],
                "Quantity:",
                quantity
            )

            batch["quantity"] = 0
            disposed += quantity

            disposal_log.append({
                "product_id": product.product_id,
                "batch_id": batch["id"],
                "quantity": quantity,
                "reason": "Expired",
                "date": today.strftime("%d-%m-%Y")
            })

            log_warning("Expired stock disposed: " + batch["id"])

    return disposed


def allocate_fefo(product, outgoing):

    available = product.available_stock()

    if outgoing > available:

        print("INSUFFICIENT STOCK")
        print("Available Stock:", available)

        log_error("Insufficient stock for " + product.product_id)

        return None

    today = date.today()
    valid_batches = []

    for batch in product.batches:

        expiry = datetime.strptime(
            batch["expiry"], "%d-%m-%Y"
        ).date()

        if expiry >= today and batch["quantity"] > 0:
            valid_batches.append(batch)

    valid_batches.sort(
        key=lambda batch: datetime.strptime(
            batch["expiry"], "%d-%m-%Y"
        )
    )

    remaining = outgoing
    actual_outgoing = 0

    print("FEFO ALLOCATION ")

    for batch in valid_batches:

        if remaining <= 0:
            break

        used = min(batch["quantity"], remaining)

        batch["quantity"] -= used
        remaining -= used
        actual_outgoing += used

        print(batch["id"], "Used:", used)

    log_info("Stock outgoing completed for " + product.product_id)

    return actual_outgoing


def calculate_expected(opening, incoming, outgoing, expired):

    return opening + incoming - outgoing - expired


def check_mismatch(expected, physical):

    return round(physical - expected, 3)


def check_transactions(pos_ids, inventory_ids):

    duplicates = []
    missing = []

    seen = set()

    for transaction_id in inventory_ids:

        if transaction_id in seen:
            duplicates.append(transaction_id)

        seen.add(transaction_id)

    inventory_set = set(inventory_ids)

    for transaction_id in pos_ids:

        if transaction_id not in inventory_set:
            missing.append(transaction_id)

    return duplicates, missing


def record_stock_movement(product, batch_id, movement_type, quantity, before, after):

    movement = {
        "product_id": product.product_id,
        "batch_id": batch_id,
        "movement_type": movement_type,
        "quantity": quantity,
        "before_quantity": before,
        "after_quantity": after,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    return movement
