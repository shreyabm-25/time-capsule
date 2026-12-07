import json
from datetime import datetime, date


DATE_FORMAT = "%d-%m-%Y"


class Capsule:
    """Represents a digital time capsule with a title, message, and unlock date."""

    def __init__(self, title: str, message: str, unlock_date: date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def is_ready(self) -> bool:
        """Return True if today is on or after the unlock date."""
        return date.today() >= self.unlock_date

    def status(self) -> str:
        """Return 'Ready' or 'Locked'."""
        return "Ready" if self.is_ready() else "Locked"

    def days_remaining(self) -> int:
        """Return number of days left until unlock (0 if ready)."""
        delta = (self.unlock_date - date.today()).days
        return max(0, delta)

    def to_dict(self) -> dict:
        """Convert capsule to a dictionary for JSON storage."""
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT),
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Recreate a Capsule object from a dictionary."""
        unlock_dt = datetime.strptime(data["unlock_date"], DATE_FORMAT).date()
        return cls(data["title"], data["message"], unlock_dt)


def load_capsules(filepath: str) -> list:
    """Load capsules from a JSON file; return an empty list if file is missing."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            raw_list = json.load(f)
            return [Capsule.from_dict(item) for item in raw_list]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_capsules(filepath: str, capsules: list):
    """Save all capsules to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump([c.to_dict() for c in capsules], f, indent=4)
