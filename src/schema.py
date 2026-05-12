# src/schema.py

FEATURES = ["pH", "temperature", "turbidity", "conductivity"]

CLASSIFICATION_TARGET = "quality"
REGRESSION_TARGET = "shelf_life_hours"

VALID_CLASSES = ["Fresh", "Spoiled", "Adulterated"]


# Domain constraints (from your project)
DOMAIN_RULES = {
    "turbidity_milk_range": (90, 120),
    "turbidity_water_range": (0, 5),

    "tds_milk_range": (600, 650),
    "tds_water_range": (250, 300)
}