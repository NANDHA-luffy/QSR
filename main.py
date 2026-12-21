
from storage import initialize_data, load_data, save_data

from inventory import (
    select_product,
    add_incoming_stock,
    dispose_expired_stock,
    allocate_fefo,
    get_number,
    calculate_expected,
    check_mismatch,
    check_transactions,
    check_low_stock,
    record_stock_movement
)

from logger_setup import log_info, log_warning

import os


def generate_report(report_lines):

    os.makedirs("reports", exist_ok=True)

    with open("reports/mismatch_report.txt", "w", encoding="utf-8") as file:

        for line in report_lines:
            file.write(str(line) + "\n")


def main():

    initialize_data()
    data = load_data()

    data.setdefault("stock_movement_log", [])

    product = select_product(data)

    opening = sum(
        batch["quantity"] for batch in product.batches
    )

    before_incoming = {
        batch["id"]: batch["quantity"]
        for batch in product.batches
    }

    invoice_quantity, incoming = add_incoming_stock(product)

    for batch in product.batches:

        before = before_incoming.get(batch["id"], 0)
        after = batch["quantity"]

        if after > before:

            movement = record_stock_movement(
                product,
                batch["id"],
                "RECEIVED",
                after - before,
                before,
                after
            )

            data["stock_movement_log"].append(movement)

    before_disposal = {
        batch["id"]: batch["quantity"]
        for batch in product.batches
    }

    expired = dispose_expired_stock(
        product,
        data["disposal_log"]
    )

    for batch in product.batches:

        before = before_disposal[batch["id"]]
        after = batch["quantity"]

        if after < before:

            movement = record_stock_movement(
                product,
                batch["id"],
                "DISPOSED",
                before - after,
                before,
                after
            )

            data["stock_movement_log"].append(movement)

    pos_id = input("\nEnter POS Transaction ID: ").strip()

    existing_ids = [
        item["transaction_id"]
        for item in data["transactions"]
    ]

    if not pos_id or pos_id in existing_ids:

        log_warning("Invalid or duplicate transaction ID")
        save_data(data)
        return

    pos_outgoing = get_number("POS Outgoing Quantity: ")

    actual_requested = get_number(
        "Actual Batch Outgoing Quantity: "
    )

    before_allocation = {
        batch["id"]: batch["quantity"]
        for batch in product.batches
    }

    actual_outgoing = allocate_fefo(
        product,
        actual_requested
    )

    if actual_outgoing is None:
        actual_outgoing = 0

    else:

        data["transactions"].append({
            "transaction_id": pos_id,
            "product_id": product.product_id,
            "quantity": actual_outgoing
        })

        for batch in product.batches:

            before = before_allocation[batch["id"]]
            after = batch["quantity"]

            if after < before:

                movement = record_stock_movement(
                    product,
                    batch["id"],
                    "ALLOCATED",
                    before - after,
                    before,
                    after
                )

                data["stock_movement_log"].append(movement)

    physical = get_number("\nEnter Physical Usable Stock: ")

    expected = calculate_expected(
        opening,
        incoming,
        pos_outgoing,
        expired
    )

    difference = check_mismatch(expected, physical)

    pos_ids = [pos_id]

    inventory_ids = [
        item["transaction_id"]
        for item in data["transactions"]
        if item["transaction_id"] == pos_id
    ]

    duplicates, missing = check_transactions(
        pos_ids,
        inventory_ids
    )

    reasons = []

    if difference < 0:
        reasons.append("Stock shortage: " + str(abs(difference)))

    elif difference > 0:
        reasons.append("Extra stock: " + str(difference))

    if invoice_quantity != incoming:
        reasons.append("Invoice and received quantity mismatch")

    if pos_outgoing != actual_outgoing:
        reasons.append("POS and actual outgoing mismatch")

    if duplicates:
        reasons.append("Duplicate transaction detected")

    if missing:
        reasons.append("Missing inventory transaction")

    remaining_stock = product.available_stock()

    check_low_stock(product)

    report_lines = [
        "========================================",
        "       QSR INVENTORY REPORT",
        "========================================",
        "",
        "Product: " + product.name,
        "Opening Stock: " + str(opening),
        "Invoice Incoming: " + str(invoice_quantity),
        "Actually Received: " + str(incoming),
        "POS Outgoing: " + str(pos_outgoing),
        "Actual Outgoing: " + str(actual_outgoing),
        "Expired / Disposed: " + str(expired),
        "Expected Stock: " + str(expected),
        "Physical Stock: " + str(physical),
        "Difference: " + str(difference),
        "Remaining Usable Stock: " + str(remaining_stock),
        "",
        "POSSIBLE REASONS:"
    ]

    if reasons:
        report_lines.extend(
            "- " + reason for reason in reasons
        )
        report_lines.append("")
        report_lines.append("STATUS: MISMATCH DETECTED")

    else:
        report_lines.append("No mismatch detected")
        report_lines.append("")
        report_lines.append("STATUS: STOCK MATCHED")

    generate_report(report_lines)

    save_data(data)

    log_info("Inventory report generated")


if __name__ == "__main__":
    main()
