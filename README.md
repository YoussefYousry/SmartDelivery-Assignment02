# Smart Delivery Management System - Assignment 02

A Python console application that extends Assignment 01 to support **three shipment types** using inheritance: Standard, Express, and International.

**You enter one delivery center name and exactly 3 shipments** - one of each type, in this order: Standard -> Express -> International.

---

## 1. Requirements

- Python **3.8 or newer**. No extra packages.

Check that Python is installed:

```bash
python --version
```

If you see `Python 3.x.x` you're ready. If not:

1. Download Python from <https://www.python.org/downloads/>.
2. Run the installer and **tick "Add python.exe to PATH"** on the first screen.
3. Close and reopen the terminal, then run `python --version` again.

> On Windows, if `python` doesn't work, try `py` instead (e.g. `py Assignment02.py`).

---

## 2. Get the Code

**Option A - download one file:** open `Assignment02.py` on GitHub, then click the **Download raw file** button (down arrow, top-right of the code).

**Option B - clone with Git:**

```bash
git clone https://github.com/YoussefYousry/SmartDelivery-Assignment02.git
cd SmartDelivery-Assignment02
```

---

## 3. Run It

Open a terminal **in the folder that contains `Assignment02.py`**:

- **Windows:** open the folder in File Explorer, click the address bar, type `cmd`, press Enter.
- **VS Code:** File -> Open Folder, then Terminal -> New Terminal.

Then run:

```bash
python Assignment02.py
```

---

## 4. Step-by-Step: What to Type

The program asks for each value one by one. Type the value and press **Enter**.

### Sample data (copy this - it matches the assignment's expected output)

**Delivery Center Name:** `Cairo Center`

| Field | 1. Standard | 2. Express | 3. International |
|-------|-------------|-----------|------------------|
| Tracking Code | `SH001` | `SH002` | `SH003` |
| Description | `Laptop` | `Mobile Phone` | `Television` |
| Weight (KG) | `3` | `2` | `8` |
| Delivery Fee (EGP) | `80` | `60` | `120` |
| Destination City | `Cairo` | `Giza` | `Berlin` |
| Street | `Tahrir` | `Nile` | `Main Street` |
| Building Number | `10` | `20` | `5` |
| Extra Fee (EGP) | - | `30` | - |
| Destination Country | - | - | `Germany` |
| Customs Fee (EGP) | - | - | `100` |

Then use the **menu** (it keeps coming back until you choose `4`):

| Menu option | Type | Then type | Result |
|-------------|------|-----------|--------|
| 1. Search | `1` | `SH003` | Shows the International shipment |
| 1. Search | `1` | `XYZ999` | `Shipment not found.` |
| 2. Remove | `2` | `SH002` | `Shipment Removed Successfully.` + remaining shipments |
| 3. Show all | `3` | - | Prints every shipment still in the center |
| 4. Exit | `4` | - | `Goodbye.` |

### Full sample session

What you type is shown after each prompt.

```text
Enter Delivery Center Name:
Cairo Center
You will enter 3 shipments: Standard, Express, and International.

--- 1 of 3: Standard Shipment ---
Tracking Code (e.g. SH001): SH001
Description (e.g. Laptop): Laptop
Weight in KG (more than 0, max 1000): 3
Delivery Fee in EGP (more than 0, max 10000): 80
Destination City (letters only, e.g. Cairo): Cairo
Street (e.g. Tahrir): Tahrir
Building Number (1 - 9999): 10

--- 2 of 3: Express Shipment ---
Tracking Code (e.g. SH001): SH002
Description (e.g. Laptop): Mobile Phone
Weight in KG (more than 0, max 1000): 2
Delivery Fee in EGP (more than 0, max 10000): 60
Destination City (letters only, e.g. Cairo): Giza
Street (e.g. Tahrir): Nile
Building Number (1 - 9999): 20
Extra Fee in EGP (0 - 5000): 30

--- 3 of 3: International Shipment ---
Tracking Code (e.g. SH001): SH003
Description (e.g. Laptop): Television
Weight in KG (more than 0, max 1000): 8
Delivery Fee in EGP (more than 0, max 10000): 120
Destination City (letters only, e.g. Cairo): Berlin
Street (e.g. Tahrir): Main Street
Building Number (1 - 9999): 5
Destination Country (letters only, e.g. Germany): Germany
Customs Fee in EGP (0 - 10000): 100

Shipment Added Successfully.
Shipment Added Successfully.
Shipment Added Successfully.

=============================================
Delivery Center : Cairo Center
=============================================
Standard Shipment

Tracking Code       : SH001
Description         : Laptop
Weight              : 3 KG
Delivery Fee        : 80 EGP
Destination         : Cairo
Delivery Address    : 10 Tahrir, Cairo
Estimated Cost      : 95 EGP

---------------------------------------------

Express Shipment

Tracking Code       : SH002
Description         : Mobile Phone
Weight              : 2 KG
Delivery Fee        : 60 EGP
Destination         : Giza
Delivery Address    : 20 Nile, Giza
Extra Fee           : 30 EGP
Estimated Cost      : 100 EGP

---------------------------------------------

International Shipment

Tracking Code       : SH003
Description         : Television
Weight              : 8 KG
Delivery Fee        : 120 EGP
Destination         : Berlin
Delivery Address    : 5 Main Street, Berlin
Destination Country : Germany
Customs Fee         : 100 EGP
Estimated Cost      : 260 EGP

========== Menu ==========
1. Search for a shipment
2. Remove a shipment
3. Show all shipments
4. Exit
Choose an option (1-4): 1

Enter a tracking code to search: SH003

Shipment found:
International Shipment

Tracking Code       : SH003
...
Estimated Cost      : 260 EGP

========== Menu ==========
...
Choose an option (1-4): 2

Enter a tracking code to remove: SH002
Shipment Removed Successfully.

Remaining Shipments:
=============================================
Delivery Center : Cairo Center
=============================================
Standard Shipment
...
Estimated Cost      : 95 EGP

---------------------------------------------

International Shipment
...
Estimated Cost      : 260 EGP

========== Menu ==========
...
Choose an option (1-4): 4
Goodbye.
```

**Check the costs:**

| Shipment | Formula | Calculation | Result |
|----------|---------|-------------|--------|
| SH001 Standard | Fee + Weight x 5 | 80 + 3 x 5 | **95 EGP** |
| SH002 Express | Fee + Weight x 5 + Extra Fee | 60 + 2 x 5 + 30 | **100 EGP** |
| SH003 International | Fee + Weight x 5 + Customs Fee | 120 + 8 x 5 + 100 | **260 EGP** |

These are the same numbers as the assignment's expected output.

### More things to try

| Test | Type | Expected |
|------|------|----------|
| Search a missing code | Menu `1`, then `XYZ999` | `Shipment not found.` |
| Invalid menu choice | `5` or `abc` | `Please choose 1, 2, 3, or 4.` and the menu asks again |
| Remove a missing code | Menu `2`, then `XYZ999` | `Shipment not found.` |
| Remove everything | Menu `2` three times | `No shipments.` |
| Search in lowercase | `sh003` | Finds SH003 (not case-sensitive) |
| Zero extra/customs fee | `0` | Accepted (fees can be 0) |
| Decimals | weight `2.5`, fee `99.99` | Cost printed exactly, e.g. `112.49 EGP` |
| Arabic city | `القاهرة` | Accepted (letters in any language) |

---

## 5. Validation Rules

Every value is checked. If it's invalid, the program prints why and **asks again** (it never crashes).

| Field | Rule | Valid examples |
|-------|------|----------------|
| Center Name | 2-50 characters; must contain letters | `Cairo Center` |
| Tracking Code | 2-4 letters then 1-6 digits; must be unique | `SH001`, `EXP42` |
| Description | 2-50 characters; must contain letters | `Laptop`, `iPhone 15` |
| Weight | Greater than 0, at most 1000 KG | `3`, `2.5`, `0.5` |
| Delivery Fee | Greater than 0, at most 10,000 EGP | `80`, `99.5` |
| Destination City | 2-30 characters; letters, spaces and `-` only (no numbers) | `Cairo`, `New Cairo` |
| Street | 2-50 characters; must contain letters | `Tahrir`, `26th of July` |
| Building Number | Whole number from 1 to 9999 | `10` |
| Extra Fee (Express) | Number from 0 to 5,000 EGP | `0`, `30` |
| Destination Country (International) | 2-56 characters; letters, spaces and `-` only | `Germany`, `United Kingdom` |
| Customs Fee (International) | Number from 0 to 10,000 EGP | `0`, `100` |

### Try these invalid inputs (validation test)

Type each invalid value; you should see the message, then type the valid one.

| Field | Invalid input | Message shown |
|-------|---------------|---------------|
| Center Name | *(press Enter)* | `Center name cannot be empty.` |
| Center Name | `123` | `Center name must contain letters, not only numbers or symbols.` |
| Tracking Code | `123` | `Tracking code must be 2-4 letters followed by 1-6 digits, e.g. SH001.` |
| Tracking Code | `SH001` (for shipment 2) | `Tracking code SH001 already exists.` |
| Description | `12345` | `Description must contain letters, not only numbers or symbols.` |
| Weight | `abc` | `Please enter a number, e.g. 3 or 2.5.` |
| Weight | `0` | `Weight must be greater than 0 and at most 1000 KG.` |
| Delivery Fee | `0` | `Delivery fee must be greater than 0 and at most 10000 EGP.` |
| Destination City | `Berlin2` | `Destination can contain letters, spaces and '-' only (no numbers or symbols).` |
| Building Number | `10.5` | `Please enter a whole number, e.g. 10.` |
| Extra Fee | `-1` | `Extra fee must be between 0 and 5000 EGP.` |
| Destination Country | `Germany1` | `Destination country can contain letters, spaces and '-' only (no numbers or symbols).` |
| Customs Fee | `20000` | `Customs fee must be between 0 and 10000 EGP.` |

---

## 6. Code Design

```text
              DeliveryAddress
                    ^  (has-a)
                    |
               Shipment  (parent)
     estimated_cost = fee + weight*5
        /             |              \
StandardShipment  ExpressShipment  InternationalShipment
 (nothing new)     + extra_fee       + destination_country
                   cost + extra_fee  + customs_fee
                                     cost + customs_fee

DeliveryCenter  --holds up to 20-->  Shipment
```

| Class | Responsibility |
|-------|----------------|
| `DeliveryAddress` | City, street, building number (all validated). |
| `Shipment` | Common data, validation, cost formula, printing. |
| `StandardShipment` | Inherits everything; no extra fields. |
| `ExpressShipment` | Adds `extra_fee`; overrides `estimated_cost`. |
| `InternationalShipment` | Adds `destination_country` and `customs_fee`; overrides `estimated_cost`. |
| `DeliveryCenter` | `center_name`, private list of 20, indexer, `add_shipment()`, `find_shipment()`, `remove_shipment()`, `print_all_shipments()`. |

**Validation design:** each rule is written once as a `validate_...()` method on its class (e.g. `ExpressShipment.validate_extra_fee`). The property setters use it, and the console input uses the same method, so the rules can never disagree.

### OOP concepts used

- **Inheritance** (`class ExpressShipment(Shipment)`) and `super()`
- **Overriding** `estimated_cost` and `print_details()`
- **Polymorphism**: `print_all_shipments()` calls the same method on every shipment; each type prints and calculates its own way
- **Encapsulation**: private fields (`__shipments`, `__weight`) with validated properties
- **Class relationships**: composition (Shipment *has a* DeliveryAddress) and aggregation (DeliveryCenter *holds* shipments)

---

## 7. Troubleshooting

| Problem | Fix |
|---------|-----|
| `'python' is not recognized` | Use `py Assignment02.py`, or reinstall Python with "Add to PATH" ticked. |
| `can't open file 'Assignment02.py'` | The terminal is in the wrong folder. `cd` into the folder with the file. |
| The program seems stuck | It's waiting for your input. Type a value and press Enter. |
| You want to quit early | Press **Ctrl+C**. The program prints `Input cancelled. Goodbye.` and exits cleanly. |
