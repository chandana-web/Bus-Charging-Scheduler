# Architecture

## Scheduling Approach

The solution uses a rule-based scheduling framework.

The scheduler:

1. Loads scenario data.
2. Simulates bus movement.
3. Computes arrival times at charging stations.
4. Resolves charger contention using station availability.
5. Generates charging events and final arrival times.

This approach was chosen because it is simple, deterministic, explainable, and easy to extend.

---

## Data Model

Scenarios are represented as JSON files.

Each scenario contains:

* Metadata
* Weight configuration
* Bus definitions

Example:

```json
{
  "weights": {
    "individual": 1.0,
    "operator": 1.0,
    "overall": 1.0
  },
  "buses": []
}
```

This separates configuration from scheduling logic.

---

## Scalability Considerations

The design anticipates:

### Additional Stations

New stations can be added through data configuration without modifying scenario structure.

### Additional Chargers

Station capacity can be represented as a configurable attribute.

### New Operators

Operators are data-driven and require no code changes.

### Priority Buses

A priority attribute can be added to buses and incorporated into scheduling scores.

### Electricity Pricing

Time-based charging costs can be represented as an additional optimization factor.

### Multiple Routes

Routes can be introduced as independent scenario definitions.

### Driver Shift Constraints

Additional rule modules can evaluate shift duration and inject penalties into scheduling decisions.

---

## Weight Tunability

Weights are stored inside scenario files.

Example:

```json
{
  "individual": 1.0,
  "operator": 2.0,
  "overall": 1.0
}
```

Changing weights requires modifying a single value in one location.

---

## Adding a New Rule

Rules are evaluated independently from the scheduling engine.

Example:

```python
def driver_shift_penalty(bus):
    if bus.shift_hours > 8:
        return 100
    return 0
```

The scheduler can incorporate additional penalties without restructuring the scheduling framework.

---

## Assumptions

* Constant travel speed.
* Fixed charging duration.
* Single charger per station.
* Fully charged departure from Bengaluru and Kochi.
* No traffic variation.
* No charger failures.
