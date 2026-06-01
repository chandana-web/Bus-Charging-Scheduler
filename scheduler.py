from models import BusResult, ChargeEvent

CHARGE_TIME = 25


def time_to_minutes(time_str):
    h, m = map(int, time_str.split(":"))
    return h * 60 + m


def minutes_to_time(minutes):
    h = (minutes // 60) % 24
    m = minutes % 60
    return f"{h:02d}:{m:02d}"


def get_priority(bus, weights):
    score = 0

    if bus["operator"] == "kpn":
        score += weights["operator"]

    score += weights["individual"]

    return score


def schedule_buses(buses, weights=None):

    if weights is None:
        weights = {
            "individual": 1.0,
            "operator": 1.0,
            "overall": 1.0
        }

    buses = sorted(
        buses,
        key=lambda x: time_to_minutes(x["departure"])
    )

    station_available = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0
    }

    station_orders = {
        "A": [],
        "B": [],
        "C": [],
        "D": []
    }

    results = []

    for bus in buses:

        departure = time_to_minutes(bus["departure"])

        result = BusResult(
            bus_id=bus["id"],
            operator=bus["operator"],
            direction=bus["direction"],
            departure_time=departure
        )

        if bus["direction"] == "BK":

            charging_stations = ["B", "D"]

        else:

            charging_stations = ["C", "A"]

        current_time = departure

        for station in charging_stations:

            arrival = current_time + 220

            start_charge = max(
                arrival,
                station_available[station]
            )

            wait_time = start_charge - arrival

            end_charge = start_charge + CHARGE_TIME

            station_available[station] = end_charge

            station_orders[station].append({
                "bus": bus["id"],
                "operator": bus["operator"],
                "priority": get_priority(bus, weights)
            })

            result.charge_events.append(
                ChargeEvent(
                    station,
                    arrival,
                    wait_time,
                    start_charge,
                    end_charge
                )
            )

            current_time = end_charge

        result.final_arrival = current_time + 100

        results.append(result)

    return results, station_orders