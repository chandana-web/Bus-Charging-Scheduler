from dataclasses import dataclass, field

@dataclass
class ChargeEvent:
    station: str
    arrival_time: int
    wait_time: int
    charge_start: int
    charge_end: int

@dataclass
class BusResult:
    bus_id: str
    operator: str
    direction: str
    departure_time: int
    charge_events: list = field(default_factory=list)
    final_arrival: int = 0