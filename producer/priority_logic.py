import json
import os
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import List

from pydantic import TypeAdapter, BaseModel, Field

JSON_FILE = Path(__file__).resolve().parent.parent / "data/border_alerts.json"
URGENT_QUEUE = "urgent_queue"
NORMAL_QUEUE = "normal_queue"


class Border(Enum):
    EGYPT = "egypt"
    LEBANON = "lebanon"
    JORDAN = "jordan"
    SYRIA = "syria"
    GAZA = "gaza"


class VehicleType(Enum):
    NONE = "none"
    CAR = "car"
    TRUCK = "truck"
    JEEP = "jeep"
    MOTORCYCLE = "motorcycle"


class AlertsSystem(BaseModel):
    border: Border = Field(default=None)
    zone: str = Field(default="")
    timestamp: datetime = Field(default=datetime)
    people_count: int = Field(ge=0)
    weapons_count: int = Field(ge=0)
    vehicle_type: VehicleType = Field(default=VehicleType.NONE)
    distance_from_fence_m: int = Field(ge=0)
    visibility_quality: float = Field(ge=0.0, le=1.0)
    priority: str = Field(default="normal")
    description: str = Field(default="")


def read_json_file():
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        content = file.read()
    data = json.loads(content)
    adapter = TypeAdapter(List[AlertsSystem])
    parsed_objects = adapter.validate_python(data)
    return parsed_objects


def produce_orders(redis_client):
    if not os.path.exists(JSON_FILE):
        print(f"Error: {JSON_FILE} not found.")
        return
    alerts = read_json_file()
    for warning in alerts:
        is_weapons = bool(warning > 0)
        is_distance = bool(warning.distance_from_fence_m <= 50)
        is_people = bool(warning.people_count >= 8)
        is_vehicle = bool(warning.vehicle_type == VehicleType.TRUCK)
        is_distance_and_people = bool(warning.distance_from_fence_m <= 150) and bool(warning.people_count >= 4)
        is_vehicle_and_people = bool(warning.vehicle_type == VehicleType.JEEP) and bool(warning.people_count >= 3)
        condition = is_weapons or is_distance or is_people or is_vehicle or is_distance_and_people or is_vehicle_and_people

        queue = URGENT_QUEUE if condition else NORMAL_QUEUE
        warning.priority = queue
        redis_client.lpush(queue, json.dumps(warning))
