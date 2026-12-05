# Smart Delivery Management System - Assignment 02

A Python console application that extends Assignment 01 to support multiple shipment types using inheritance.

## Requirements

- Python 3.8 or newer (no external packages)

## How to Run

```bash
python Assignment02.py
```

## Class Design

```text
Shipment  (has a DeliveryAddress)
|-- StandardShipment        cost = delivery_fee + weight * 5
|-- ExpressShipment         cost = delivery_fee + weight * 5 + extra_fee
|-- InternationalShipment   cost = delivery_fee + weight * 5 + customs_fee

DeliveryCenter  (has up to 20 Shipments)
```

## OOP Concepts Used

- Inheritance (`class ExpressShipment(Shipment)`) and `super()`
- Method and property overriding (`estimated_cost`, `print_details`)
- Polymorphism: `print_all_shipments()` treats every shipment the same way, and each type prints and calculates its own cost
- Encapsulation and access modifiers (private `__shipments` list, validated properties)
- Class relationships: composition (`Shipment` has a `DeliveryAddress`) and aggregation (`DeliveryCenter` holds shipments)