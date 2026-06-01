# Bus Charging Scheduler

## Overview

This project simulates charging schedules for electric buses operating between Bengaluru and Kochi.

The application:

* Loads predefined scenarios
* Schedules charging operations at intermediate stations
* Resolves charger contention
* Calculates wait times
* Displays per-bus timelines
* Displays per-station charging order

Built using:

* Python
* Streamlit
* Pandas

---

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

---

## Project Structure

```
project/
│
├── app.py
├── scheduler.py
├── models.py
├── scenarios/
│   ├── scenario1.json
│   ├── scenario2.json
│   ├── scenario3.json
│   ├── scenario4.json
│   └── scenario5.json
│
├── README.md
├── ARCHITECTURE.md
└── requirements.txt
```

---

## Changing Weights

Scenario weights are defined inside each scenario file.

Example:

```json
"weights": {
  "individual": 1.0,
  "operator": 2.0,
  "overall": 1.0
}
```

No code changes are required.

---

## Adding a New Scenario

Create a new JSON file inside the scenarios directory and add it to the scenario dropdown.

---

## Assumptions

* Battery range is 240 km.
* Charging always takes 25 minutes.
* Chargers are single-capacity resources.
* All buses travel at a constant speed.
* Bengaluru and Kochi are treated as fully charged starting points.
