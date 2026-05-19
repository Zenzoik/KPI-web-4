fuel_types = [
    {
        "id": 1,
        "name": "Diesel",
        "description": "Дизельне пальне для вантажівок, тракторів та генераторів.",
    },
    {
        "id": 2,
        "name": "Gasoline A-95",
        "description": "Бензин для службових автомобілів.",
    },
    {
        "id": 3,
        "name": "Engine Oil",
        "description": "Моторна олива для планового обслуговування техніки.",
    },
]

fuel_items = [
    {
        "id": 1,
        "name": "Diesel Euro 5",
        "supplier": "OKKO Supply",
        "quantity_liters": 5200,
        "unit_price": 56,
        "description": "Основний резерв дизельного пального для техніки.",
        "fuel_type_id": 1,
    },
    {
        "id": 2,
        "name": "Gasoline A-95 Reserve",
        "supplier": "WOG Partner",
        "quantity_liters": 2800,
        "unit_price": 59,
        "description": "Резерв бензину для службових автомобілів.",
        "fuel_type_id": 2,
    },
    {
        "id": 3,
        "name": "Oil 10W-40 Fleet",
        "supplier": "Shell Distributor",
        "quantity_liters": 650,
        "unit_price": 185,
        "description": "Олива для технічного обслуговування двигунів.",
        "fuel_type_id": 3,
    },
]

issue_records = [
    {
        "id": 1,
        "fuel_item_id": 1,
        "amount_liters": 120,
        "destination": "Трактор МТЗ-82",
        "issued_at": "2026-05-10 09:30",
    },
    {
        "id": 2,
        "fuel_item_id": 2,
        "amount_liters": 40,
        "destination": "Службовий автомобіль",
        "issued_at": "2026-05-12 14:15",
    },
    {
        "id": 3,
        "fuel_item_id": 3,
        "amount_liters": 25,
        "destination": "Планове ТО генератора",
        "issued_at": "2026-05-15 11:00",
    },
]


def get_type_by_id(type_id):
    for fuel_type in fuel_types:
        if fuel_type["id"] == type_id:
            return fuel_type
    return None


def get_fuel_by_id(fuel_id):
    for fuel in fuel_items:
        if fuel["id"] == fuel_id:
            return fuel
    return None


def add_type_to_fuel(fuel):
    fuel_copy = fuel.copy()
    fuel_copy["fuel_type"] = get_type_by_id(fuel["fuel_type_id"])
    return fuel_copy


def get_all_fuels():
    result = []
    for fuel in fuel_items:
        result.append(add_type_to_fuel(fuel))
    return result


def get_all_types():
    result = []
    for fuel_type in fuel_types:
        fuel_type_copy = fuel_type.copy()
        count = 0
        for fuel in fuel_items:
            if fuel["fuel_type_id"] == fuel_type["id"]:
                count += 1
        fuel_type_copy["fuel_count"] = count
        result.append(fuel_type_copy)
    return result


def get_all_issues():
    result = []
    for issue in issue_records:
        issue_copy = issue.copy()
        issue_copy["fuel_item"] = get_fuel_by_id(issue["fuel_item_id"])
        result.append(issue_copy)
    return result
