import re
import sys
import unicodedata


# ---------------------------------------------------------------------------
# General validation helpers (used by every class below)
# ---------------------------------------------------------------------------

def to_number(text):
    try:
        return float(text)
    except ValueError:
        raise ValueError("Please enter a number, e.g. 3 or 2.5.") from None


def to_whole_number(text):
    try:
        return int(text)
    except ValueError:
        raise ValueError("Please enter a whole number, e.g. 10.") from None


def check_text(value, field, min_length, max_length):
    if not isinstance(value, str):
        raise ValueError(f"{field} must be text.")
    # Trim and collapse repeated spaces: "  New   Cairo " -> "New Cairo"
    value = " ".join(value.split())
    if value == "":
        raise ValueError(f"{field} cannot be empty.")
    if not min_length <= len(value) <= max_length:
        raise ValueError(f"{field} must be between {min_length} and {max_length} characters.")
    return value


def check_contains_letter(value, field):
    if not any(ch.isalpha() for ch in value):
        raise ValueError(f"{field} must contain letters, not only numbers or symbols.")
    return value


def is_letter_or_mark(ch):
    # Marks cover accents and Arabic tashkeel, e.g. the vowel signs in "القَاهِرَة"
    return ch.isalpha() or unicodedata.category(ch).startswith("M")


def check_name(value, field, min_length=2, max_length=30):
    # Names (city, country): words of letters in any language, joined by one space or '-'
    value = check_text(value, field, min_length, max_length)
    words = value.replace("-", " - ").split(" ")
    words = [w for w in words if w != "-"]
    if ("--" in value or value.startswith("-") or value.endswith("-")
            or any(w == "" or not w[0].isalpha() or not all(is_letter_or_mark(c) for c in w) for w in words)):
        raise ValueError(f"{field} can contain letters, spaces and '-' only (no numbers or symbols).")
    return value


def check_range(value, field, minimum, maximum, unit=""):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} must be a number.")
    # 'not (a <= x <= b)' also rejects NaN
    if not minimum <= value <= maximum:
        raise ValueError(f"{field} must be between {minimum:g} and {maximum:g}{unit}.")
    return value


def check_positive(value, field, maximum, unit=""):
    # Must be greater than 0 (as the assignment requires) and at most 'maximum'
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} must be a number.")
    if not 0 < value <= maximum:
        raise ValueError(f"{field} must be greater than 0 and at most {maximum:g}{unit}.")
    return value


def check_not_empty(value, field):
    value = " ".join(str(value).split())
    if value == "":
        raise ValueError(f"{field} cannot be empty.")
    return value


def format_amount(value):
    # Up to 2 decimals, no trailing zeros: 95 -> "95", 2.5 -> "2.5", 14999.94 -> "14999.94"
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def check_whole_range(value, field, minimum, maximum):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be a whole number.")
    return check_range(value, field, minimum, maximum)


# ---------------------------------------------------------------------------
# Classes
# ---------------------------------------------------------------------------

class DeliveryAddress:
    BUILDING_MIN = 1
    BUILDING_MAX = 9999

    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    @staticmethod
    def validate_city(value):
        return check_name(value, "City")

    @staticmethod
    def validate_street(value):
        value = check_text(value, "Street", 2, 50)
        return check_contains_letter(value, "Street")

    @staticmethod
    def validate_building_number(value):
        return check_whole_range(value, "Building number",
                                 DeliveryAddress.BUILDING_MIN, DeliveryAddress.BUILDING_MAX)

    @property
    def city(self):
        return self.__city

    @city.setter
    def city(self, value):
        self.__city = DeliveryAddress.validate_city(value)

    @property
    def street(self):
        return self.__street

    @street.setter
    def street(self, value):
        self.__street = DeliveryAddress.validate_street(value)

    @property
    def building_number(self):
        return self.__building_number

    @building_number.setter
    def building_number(self, value):
        self.__building_number = DeliveryAddress.validate_building_number(value)

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    WEIGHT_MAX = 1000
    FEE_MAX = 10000

    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.__tracking_code = Shipment.validate_tracking_code(tracking_code)
        self.description = description
        self.weight = weight
        self.__set_delivery_fee(delivery_fee)
        self.destination = destination
        # Class relationship (composition): a Shipment HAS a DeliveryAddress
        self.delivery_address = delivery_address

    # Each rule lives in ONE place; setters and the console input both use it
    @staticmethod
    def validate_tracking_code(value):
        value = check_text(value, "Tracking code", 3, 10).upper()
        if not re.fullmatch(r"[A-Z]{2,4}[0-9]{1,6}", value):
            raise ValueError("Tracking code must be 2-4 letters followed by 1-6 digits, e.g. SH001.")
        return value

    @staticmethod
    def validate_description(value):
        value = check_text(value, "Description", 2, 50)
        return check_contains_letter(value, "Description")

    @staticmethod
    def validate_weight(value):
        return check_positive(value, "Weight", Shipment.WEIGHT_MAX, " KG")

    @staticmethod
    def validate_delivery_fee(value):
        return check_positive(value, "Delivery fee", Shipment.FEE_MAX, " EGP")

    @staticmethod
    def validate_destination(value):
        return check_name(value, "Destination")

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = Shipment.validate_description(value)

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        self.__weight = Shipment.validate_weight(value)

    @property
    def delivery_fee(self):
        return self.__delivery_fee

    # Private setter: only code inside Shipment can change the fee
    def __set_delivery_fee(self, value):
        self.__delivery_fee = Shipment.validate_delivery_fee(value)

    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        self.__destination = Shipment.validate_destination(value)

    @property
    def delivery_address(self):
        return self.__delivery_address

    @delivery_address.setter
    def delivery_address(self, value):
        if not isinstance(value, DeliveryAddress):
            raise ValueError("Delivery address must be a DeliveryAddress.")
        self.__delivery_address = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        # Updates only when the new fee is valid; returns whether it changed
        try:
            self.__set_delivery_fee(new_fee)
            return True
        except ValueError:
            return False

    def get_type_name(self):
        return "Shipment"

    def print_details(self):
        print(f"Tracking Code       : {self.tracking_code}")
        print(f"Description         : {self.description}")
        print(f"Weight              : {format_amount(self.weight)} KG")
        print(f"Delivery Fee        : {format_amount(self.delivery_fee)} EGP")
        print(f"Destination         : {self.destination}")
        print(f"Delivery Address    : {self.delivery_address.get_full_address()}")

    def print_shipment(self):
        print(self.get_type_name())
        print()
        self.print_details()
        print(f"Estimated Cost      : {format_amount(self.estimated_cost)} EGP")


class StandardShipment(Shipment):
    # No extra properties: everything is inherited from Shipment
    def get_type_name(self):
        return "Standard Shipment"


class ExpressShipment(Shipment):
    EXTRA_FEE_MIN = 0
    EXTRA_FEE_MAX = 5000

    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.extra_fee = extra_fee

    @staticmethod
    def validate_extra_fee(value):
        return check_range(value, "Extra fee",
                           ExpressShipment.EXTRA_FEE_MIN, ExpressShipment.EXTRA_FEE_MAX, " EGP")

    @property
    def extra_fee(self):
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        self.__extra_fee = ExpressShipment.validate_extra_fee(value)

    # Override: DeliveryFee + (Weight x 5) + ExtraFee
    @property
    def estimated_cost(self):
        return super().estimated_cost + self.extra_fee

    def get_type_name(self):
        return "Express Shipment"

    def print_details(self):
        super().print_details()
        print(f"Extra Fee           : {format_amount(self.extra_fee)} EGP")


class InternationalShipment(Shipment):
    CUSTOMS_FEE_MIN = 0
    CUSTOMS_FEE_MAX = 10000

    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address,
                 destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @staticmethod
    def validate_destination_country(value):
        return check_name(value, "Destination country", 2, 56)

    @staticmethod
    def validate_customs_fee(value):
        return check_range(value, "Customs fee",
                           InternationalShipment.CUSTOMS_FEE_MIN, InternationalShipment.CUSTOMS_FEE_MAX, " EGP")

    @property
    def destination_country(self):
        return self.__destination_country

    @destination_country.setter
    def destination_country(self, value):
        self.__destination_country = InternationalShipment.validate_destination_country(value)

    @property
    def customs_fee(self):
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        self.__customs_fee = InternationalShipment.validate_customs_fee(value)

    # Override: DeliveryFee + (Weight x 5) + CustomsFee
    @property
    def estimated_cost(self):
        return super().estimated_cost + self.customs_fee

    def get_type_name(self):
        return "International Shipment"

    def print_details(self):
        super().print_details()
        print(f"Destination Country : {self.destination_country}")
        print(f"Customs Fee         : {format_amount(self.customs_fee)} EGP")


class DeliveryCenter:
    MAX_SHIPMENTS = 20

    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * DeliveryCenter.MAX_SHIPMENTS

    @staticmethod
    def validate_center_name(value):
        value = check_text(value, "Center name", 2, 50)
        return check_contains_letter(value, "Center name")

    @property
    def center_name(self):
        return self.__center_name

    @center_name.setter
    def center_name(self, value):
        self.__center_name = DeliveryCenter.validate_center_name(value)

    def __is_valid_index(self, index):
        return isinstance(index, int) and 0 <= index < len(self.__shipments)

    # Indexer: center[index]
    def __getitem__(self, index):
        if self.__is_valid_index(index):
            return self.__shipments[index]
        return None

    # Indexer: center[index] = shipment
    def __setitem__(self, index, shipment):
        if self.__is_valid_index(index) and (shipment is None or isinstance(shipment, Shipment)):
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        if not isinstance(shipment, Shipment):
            return False
        if self.find_shipment(shipment.tracking_code) is not None:
            return False
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_shipment(self, tracking_code):
        code = str(tracking_code).strip().upper()
        for shipment in self.__shipments:
            if shipment is not None and shipment.tracking_code == code:
                return shipment
        return None

    def remove_shipment(self, tracking_code):
        code = str(tracking_code).strip().upper()
        for i in range(len(self.__shipments)):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.tracking_code == code:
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


# ---------------------------------------------------------------------------
# Console input: keep asking until the value passes the class validation
# ---------------------------------------------------------------------------

def ask(prompt, validate, convert=str):
    while True:
        try:
            return validate(convert(input(prompt)))
        except ValueError as error:
            print(f"  -> Invalid: {error} Try again.")


MENU = """
========== Menu ==========
1. Search for a shipment
2. Remove a shipment
3. Show all shipments
4. Exit
Choose an option (1-4): """


def validate_menu_choice(value):
    value = value.strip()
    if value not in ("1", "2", "3", "4"):
        raise ValueError("Please choose 1, 2, 3, or 4.")
    return value


def read_common_data(title, center, used_codes):
    print(f"\n--- {title} ---")

    def unique_tracking_code(value):
        code = Shipment.validate_tracking_code(value)
        if code in used_codes or center.find_shipment(code) is not None:
            raise ValueError(f"Tracking code {code} already exists.")
        return code

    tracking_code = ask("Tracking Code (e.g. SH001): ", unique_tracking_code)
    used_codes.append(tracking_code)
    description = ask("Description (e.g. Laptop): ", Shipment.validate_description)
    weight = ask(f"Weight in KG (more than 0, max {Shipment.WEIGHT_MAX:g}): ",
                 Shipment.validate_weight, to_number)
    delivery_fee = ask(f"Delivery Fee in EGP (more than 0, max {Shipment.FEE_MAX:g}): ",
                       Shipment.validate_delivery_fee, to_number)
    destination = ask("Destination City (letters only, e.g. Cairo): ", Shipment.validate_destination)
    street = ask("Street (e.g. Tahrir): ", DeliveryAddress.validate_street)
    building_number = ask(f"Building Number ({DeliveryAddress.BUILDING_MIN} - {DeliveryAddress.BUILDING_MAX}): ",
                          DeliveryAddress.validate_building_number, to_whole_number)
    address = DeliveryAddress(destination, street, building_number)
    return tracking_code, description, weight, delivery_fee, destination, address


def main():
    # 1 + 2. Create the delivery center with a name read from the user
    print("Enter Delivery Center Name:")
    center = DeliveryCenter(ask("", DeliveryCenter.validate_center_name))
    print("You will enter 3 shipments: Standard, Express, and International.")

    # Codes typed so far, so the 3 new shipments can't share a tracking code
    used_codes = []

    # 3 -> 6. Create the three shipment types from user input
    standard = StandardShipment(*read_common_data("1 of 3: Standard Shipment", center, used_codes))

    express_data = read_common_data("2 of 3: Express Shipment", center, used_codes)
    extra_fee = ask(f"Extra Fee in EGP ({ExpressShipment.EXTRA_FEE_MIN} - {ExpressShipment.EXTRA_FEE_MAX}): ",
                    ExpressShipment.validate_extra_fee, to_number)
    express = ExpressShipment(*express_data, extra_fee)

    international_data = read_common_data("3 of 3: International Shipment", center, used_codes)
    country = ask("Destination Country (letters only, e.g. Germany): ",
                  InternationalShipment.validate_destination_country)
    customs_fee = ask(f"Customs Fee in EGP ({InternationalShipment.CUSTOMS_FEE_MIN} - "
                      f"{InternationalShipment.CUSTOMS_FEE_MAX}): ",
                      InternationalShipment.validate_customs_fee, to_number)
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

    # 9 -> 11. Menu: search, remove (then print remaining), show all, until the user exits
    while True:
        choice = ask(MENU, validate_menu_choice)

        if choice == "1":
            # 9. Search for a shipment by tracking code
            code = ask("\nEnter a tracking code to search: ", lambda v: check_not_empty(v, "Tracking code"))
            found = center.find_shipment(code)
            if found is not None:
                print("\nShipment found:")
                found.print_shipment()
            else:
                print("Shipment not found.")

        elif choice == "2":
            # 10. Remove one shipment by tracking code
            code = ask("\nEnter a tracking code to remove: ", lambda v: check_not_empty(v, "Tracking code"))
            if center.remove_shipment(code):
                print("Shipment Removed Successfully.")
                # 11. Print the remaining shipments
                print("\nRemaining Shipments:")
                center.print_all_shipments()
            else:
                print("Shipment not found.")

        elif choice == "3":
            print()
            center.print_all_shipments()

        else:
            print("Goodbye.")
            break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        # Ctrl+C, Ctrl+Z/Ctrl+D, or input ran out: exit without a traceback
        print("\nInput cancelled. Goodbye.")
        sys.exit(1)
