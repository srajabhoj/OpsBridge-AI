import os

from dotenv import load_dotenv

load_dotenv()

DELAY_RATE_PER_DAY = float(os.getenv("DELAY_COMPENSATION_RATE_PER_DAY", "0.05"))
DELAY_MAX_RATE = float(os.getenv("DELAY_COMPENSATION_MAX_RATE", "0.50"))


def calculate_delay_compensation(shipment_value, days_late):
    """Compensation for a delayed shipment.

    Pays DELAY_RATE_PER_DAY of shipment_value per day late, capped at
    DELAY_MAX_RATE of shipment_value.
    """
    rate = min(days_late * DELAY_RATE_PER_DAY, DELAY_MAX_RATE)
    amount = round(shipment_value * rate, 2)
    return {
        "category": "delayed",
        "amount": amount,
        "reason": f"{days_late} day(s) late at {rate:.0%} of shipment value (${shipment_value:.2f})",
    }


def calculate_damage_compensation(shipment_value, damage_percent):
    """Compensation for a damaged shipment.

    Pays damage_percent of shipment_value directly (0.0 = untouched,
    1.0 = total loss).
    """
    amount = round(shipment_value * damage_percent, 2)
    return {
        "category": "damaged",
        "amount": amount,
        "reason": f"{damage_percent:.0%} damaged on shipment value (${shipment_value:.2f})",
    }


def calculate_lost_compensation(shipment_value):
    """Compensation for a lost shipment: full reimbursement of shipment value."""
    amount = round(shipment_value, 2)
    return {
        "category": "lost",
        "amount": amount,
        "reason": f"full reimbursement for lost shipment (${shipment_value:.2f})",
    }
