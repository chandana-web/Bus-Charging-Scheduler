import streamlit as st
import json
import pandas as pd

from scheduler import schedule_buses, minutes_to_time

st.set_page_config(page_title="Bus Charging Scheduler")

st.title("Bus Charging Scheduler")

scenario_files = [
    "scenario1.json",
    "scenario2.json",
    "scenario3.json",
    "scenario4.json",
    "scenario5.json"
]

selected = st.selectbox(
    "Choose Scenario",
    scenario_files
)

with open(f"scenarios/{selected}") as f:
    scenario = json.load(f)

st.subheader("Scenario Input")

st.dataframe(pd.DataFrame(scenario["buses"]))

results, station_orders = schedule_buses(
    scenario["buses"],
    scenario["weights"]
)

st.subheader("Bus Timetable")

rows = []

for bus in results:

    for event in bus.charge_events:

        rows.append({
            "Bus": bus.bus_id,
            "Station": event.station,
            "Arrival": minutes_to_time(event.arrival_time),
            "Wait(min)": event.wait_time,
            "Charge Start": minutes_to_time(event.charge_start),
            "Charge End": minutes_to_time(event.charge_end),
            "Final Arrival": minutes_to_time(bus.final_arrival)
        })

st.dataframe(pd.DataFrame(rows))

st.subheader("Station Charging Order")

for station, buses in station_orders.items():

    st.write(f"### Station {station}")

    if len(buses) > 0:

        station_rows = []

        for idx, bus in enumerate(buses, start=1):

            if isinstance(bus, dict):

                station_rows.append({
                    "Order": idx,
                    "Bus": bus["bus"],
                    "Operator": bus["operator"],
                    "Priority": bus["priority"]
                })

            else:

                station_rows.append({
                    "Order": idx,
                    "Bus": bus
                })

        st.dataframe(pd.DataFrame(station_rows))

    # st.write(f"### Station {station}")

    # st.dataframe(
    #     pd.DataFrame(
    #         {"Order": range(1, len(buses)+1),
    #          "Bus": buses}
    #     )
    # )