class ServiceRecord:

    # Price before GST
    SERVICE_PRICES = {
        "Oil Change": 1500,
        "Wheel Alignment": 800,
        "Full Service": 4500,
        "Brake Repair": 2200
    }

    VALID_STATUSES = ["Pending", "In Progress", "Completed"]

    def __init__(self, reg_no, owner, vehicle, service, status="Pending"):
        self.reg_no = reg_no
        self.owner = owner
        self.vehicle = vehicle
        self.service = service
        self.status = status

    # Calculate cost including 18% GST
    def calculate_cost(self):
        price = self.SERVICE_PRICES[self.service]
        return price * 1.18

    # Display record
    def display(self):
        print(f"Registration No : {self.reg_no}")
        print(f"Owner           : {self.owner}")
        print(f"Vehicle         : {self.vehicle}")
        print(f"Service         : {self.service}")
        print(f"Cost incl. 18% GST: Rs. {self.calculate_cost():.2f}")
        print(f"Status          : {self.status}")


# Dictionary to store records
services = {}

FILE_NAME = "services.txt"


# ---------------- INPUT FUNCTION ----------------

def get_input(message):
    return input(message).strip()


# ---------------- FILE HANDLING ----------------

def save_to_file():

    with open(FILE_NAME, "w") as file:

        for record in services.values():

            file.write(
                f"{record.reg_no}|"
                f"{record.owner}|"
                f"{record.vehicle}|"
                f"{record.service}|"
                f"{record.status}\n"
            )


def load_from_file():

    try:
        with open(FILE_NAME, "r") as file:

            for line in file:

                data = line.strip().split("|")

                if len(data) == 5:

                    reg_no, owner, vehicle, service, status = data

                    reg_no = reg_no.strip().upper()

                    # Case-insensitive service matching
                    service_map = {
                        s.casefold(): s
                        for s in ServiceRecord.SERVICE_PRICES
                    }

                    # Case-insensitive status matching
                    status_map = {
                        s.casefold(): s
                        for s in ServiceRecord.VALID_STATUSES
                    }

                    service = service_map.get(service.strip().casefold())
                    status = status_map.get(status.strip().casefold())

                    if service and status:

                        record = ServiceRecord(
                            reg_no,
                            owner,
                            vehicle,
                            service,
                            status
                        )

                        services[reg_no] = record

    except FileNotFoundError:
        pass


# ---------------- CRUD OPERATIONS ----------------

# ADD RECORD
def add_record():

    print("\n--- Add Record ---")

    reg_no = get_input("Reg no: ").upper()

    if not reg_no:
        print("Registration number cannot be empty.")
        return

    if reg_no in services:
        print("Record already exists.")
        return

    owner = get_input("Owner: ")
    vehicle = get_input("Vehicle: ")

    if not owner or not vehicle:
        print("Owner and Vehicle cannot be empty.")
        return

    print("\nAvailable Services:")

    for service in ServiceRecord.SERVICE_PRICES:
        print("-", service)

    service_input = get_input("Service: ")

    # Case-insensitive service matching
    service_map = {
        s.casefold(): s
        for s in ServiceRecord.SERVICE_PRICES
    }

    service = service_map.get(service_input.casefold())

    if service is None:

        print(
            "Invalid service type. Choose from: "
            "Oil Change, Wheel Alignment, Full Service, Brake Repair."
        )
        return

    record = ServiceRecord(
        reg_no,
        owner,
        vehicle,
        service
    )

    services[reg_no] = record

    save_to_file()

    # Expected output format
    print(
        f"Record added. {reg_no} | {service} | "
        f"Cost incl. 18% GST: Rs. {record.calculate_cost():.2f} "
        f"| Status: {record.status}"
    )


# VIEW RECORDS
def view_records():

    print("\n--- View Records ---")

    if not services:
        print("No service records found.")
        return

    for record in services.values():

        record.display()
        print("-" * 40)


# UPDATE STATUS
def update_status():

    print("\n--- Update Status ---")

    reg_no = get_input("Reg no: ").upper()

    if reg_no not in services:

        print(f"No record found for {reg_no}.")
        return

    print("\nAvailable Status:")
    print("1. Pending")
    print("2. In Progress")
    print("3. Completed")

    status_input = get_input("New status: ")

    # Case-insensitive status matching
    status_map = {
        "1": "Pending",
        "2": "In Progress",
        "3": "Completed"
    }

    for status in ServiceRecord.VALID_STATUSES:
        status_map[status.casefold()] = status

    new_status = status_map.get(status_input.casefold())

    if new_status is None:
        print("Invalid status.")
        return

    old_status = services[reg_no].status

    services[reg_no].status = new_status

    save_to_file()

    print(f"Status updated: {old_status} -> {new_status}")


# DELETE RECORD
def delete_record():

    print("\n--- Delete Record ---")

    reg_no = get_input("Reg no: ").upper()

    if reg_no not in services:

        print(f"No record found for {reg_no}.")
        return

    del services[reg_no]

    save_to_file()

    print(f"Record for {reg_no} deleted.")


# ---------------- MAIN MENU ----------------

def main():

    load_from_file()

    while True:

        print("\n======================================")
        print("   VEHICLE SERVICE MANAGEMENT SYSTEM")
        print("======================================")

        print("1. Add Record")
        print("2. View Records")
        print("3. Update Status")
        print("4. Delete Record")
        print("5. Exit")

        choice = get_input("Enter your choice: ").casefold()

        if choice in ("1", "add record"):

            add_record()

        elif choice in ("2", "view records"):

            view_records()

        elif choice in ("3", "update status"):

            update_status()

        elif choice in ("4", "delete record"):

            delete_record()

        elif choice in ("5", "exit"):

            save_to_file()

            print("\nThank you for using Vehicle Service Management System.")
            break

        else:

            print("Invalid choice. Please try again.")


# RUN PROGRAM
if __name__ == "__main__":
    main()
