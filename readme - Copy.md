# Vehicle Service Management System

A console-based Python 3 application for managing vehicle service records using object-oriented programming, an in-memory dictionary keyed by registration number, and text-file persistence (`services.txt`).

## Features

- **Object-Oriented Design (`ServiceRecord` class):**
  - Stores `reg_no`, `owner`, `vehicle`, `service`, and `status` (defaults to `"Pending"`).
  - `calculate_cost()`: Computes total service cost including **18% GST** (`base_price * 1.18`) from `SERVICE_PRICES`.
  - `display()`: Prints formatted record details including GST-inclusive cost and current status.
- **CRUD Operations:**
  - **Add Record (`1` / `add record`):** Validates non-empty fields, prevents duplicate registration numbers, matches service types case-insensitively, calculates 18% GST cost, and saves to disk.
  - **View Records (`2` / `view records`):** Displays all stored service records or notifies if none exist.
  - **Update Status (`3` / `update status`):** Updates a record's status to `Pending`, `In Progress`, or `Completed` (accepts option numbers `1`–`3` or case-insensitive status names).
  - **Delete Record (`4` / `delete record`):** Removes a record by registration number and updates the storage file.
  - **Exit (`5` / `exit`):** Saves current records to `services.txt` and exits cleanly.
- **Persistence:** Automatically loads existing records from `services.txt` on startup and writes updates to `services.txt` after changes.

## Supported Services & Base Pricing (Before 18% GST)

| Service Type | Base Price | Cost incl. 18% GST |
| :--- | :--- | :--- |
| `Oil Change` | Rs. 1500.00 | Rs. 1770.00 |
| `Wheel Alignment` | Rs. 800.00 | Rs. 944.00 |
| `Full Service` | Rs. 4500.00 | Rs. 5310.00 |
| `Brake Repair` | Rs. 2200.00 | Rs. 2596.00 |

## How to Run

1. Save the Python script as `service_manager.py` (or your preferred `.py` filename).
2. Open a terminal or command prompt in the same directory.
3. Run the program with Python 3:

```bash
python3 service_manager.py