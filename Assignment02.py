class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.__tracking_code = tracking_code
        self.description = description
        self.weight = weight
        if delivery_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = delivery_fee
        self.destination = destination
        # Class relationship (composition): a Shipment HAS a DeliveryAddress
        self.delivery_address = delivery_address

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = value

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    @property
    def delivery_fee(self):
        return self.__delivery_fee

    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination cannot be empty.")
        self.__destination = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def get_type_name(self):
        return "Shipment"

    def print_details(self):
        print(f"Tracking Code       : {self.tracking_code}")
        print(f"Description         : {self.description}")
        print(f"Weight              : {self.weight:g} KG")
        print(f"Delivery Fee        : {self.delivery_fee:g} EGP")
        print(f"Destination         : {self.destination}")
        print(f"Delivery Address    : {self.delivery_address.get_full_address()}")

    def print_shipment(self):
        print(self.get_type_name())
        print()
        self.print_details()
        print(f"Estimated Cost      : {self.estimated_cost:g} EGP")


class StandardShipment(Shipment):
    # No extra properties: everything is inherited from Shipment
    def get_type_name(self):
        return "Standard Shipment"


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self.__extra_fee = value

    # Override: DeliveryFee + (Weight x 5) + ExtraFee
    @property
    def estimated_cost(self):
        return super().estimated_cost + self.extra_fee

    def get_type_name(self):
        return "Express Shipment"

    def print_details(self):
        super().print_details()
        print(f"Extra Fee           : {self.extra_fee:g} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address,
                 destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self.__destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = value

    @property
    def customs_fee(self):
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self.__customs_fee = value

    # Override: DeliveryFee + (Weight x 5) + CustomsFee
    @property
    def estimated_cost(self):
        return super().estimated_cost + self.customs_fee

    def get_type_name(self):
        return "International Shipment"

    def print_details(self):
        super().print_details()
        print(f"Destination Country : {self.destination_country}")
        print(f"Customs Fee         : {self.customs_fee:g} EGP")


class DeliveryCenter:
    MAX_SHIPMENTS = 20

    def __init__(self, center_name):
        if center_name is None or center_name.strip() == "":
            raise ValueError("Center name cannot be empty.")
        self.center_name = center_name
        self.__shipments = [None] * DeliveryCenter.MAX_SHIPMENTS

    def __getitem__(self, index):
        if 0 <= index < len(self.__shipments):
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < len(self.__shipments):
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_shipment(self, tracking_code):
        for shipment in self.__shipments:
            if shipment is not None and shipment.tracking_code.lower() == tracking_code.lower():
                return shipment
        return None

    def remove_shipment(self, tracking_code):
        for i in range(len(self.__shipments)):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.tracking_code.lower() == tracking_code.lower():
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("=" * 45)
        print(f"Delivery Center : {self.center_name}")
        print("=" * 45)
        first = True
        for shipment in self.__shipments:
            if shipment is not None:
                if not first:
                    print()
                    print("-" * 45)
                    print()
                shipment.print_shipment()
                first = False
        if first:
            print("No shipments.")


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("This value cannot be empty.")


def read_number(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))
            if value > 0 or (allow_zero and value == 0):
                return value
        except ValueError:
            pass
        if allow_zero:
            print("Please enter a number greater than or equal to 0.")
        else:
            print("Please enter a number greater than 0.")


def read_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Please enter a whole number greater than 0.")


def read_common_data(title):
    print(f"\n--- {title} ---")
    tracking_code = read_text("Tracking Code: ")
    description = read_text("Description: ")
    weight = read_number("Weight (KG): ")
    delivery_fee = read_number("Delivery Fee: ")
    destination = read_text("Destination (City): ")
    street = read_text("Street: ")
    building_number = read_positive_int("Building Number: ")
    address = DeliveryAddress(destination, street, building_number)
    return tracking_code, description, weight, delivery_fee, destination, address


def main():
    # 1 + 2. Create the delivery center with a name read from the user
    print("Enter Delivery Center Name:")
    center = DeliveryCenter(read_text(""))

    # 3 -> 6. Create the three shipment types from user input
    standard = StandardShipment(*read_common_data("Standard Shipment"))

    express_data = read_common_data("Express Shipment")
    extra_fee = read_number("Extra Fee: ", allow_zero=True)
    express = ExpressShipment(*express_data, extra_fee)

    international_data = read_common_data("International Shipment")
    country = read_text("Destination Country: ")
    customs_fee = read_number("Customs Fee: ", allow_zero=True)
    international = InternationalShipment(*international_data, country, customs_fee)

    # 7. Add the shipments to the delivery center
    print()
    for shipment in (standard, express, international):
        if center.add_shipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")

    # 8. Print all shipments
    print()
    center.print_all_shipments()

    # 9. Search for a shipment by tracking code
    code = read_text("\nEnter a tracking code to search: ")
    found = center.find_shipment(code)
    if found is not None:
        print("\nShipment found:")
        found.print_shipment()
    else:
        print("Shipment not found.")

    # 10. Remove one shipment by tracking code
    code = read_text("\nEnter a tracking code to remove: ")
    if center.remove_shipment(code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    # 11. Print the remaining shipments
    print("\nRemaining Shipments:")
    center.print_all_shipments()


if __name__ == "__main__":
    main()
