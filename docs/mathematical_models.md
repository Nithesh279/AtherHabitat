# AtherHabitat – Mathematical Models

## 1. Introduction

The AtherHabitat simulation engine uses mathematical models to simulate the operation of a hypothetical Mars colony.

Five major life-support systems are simulated:

1. Oxygen management
2. CO₂ removal
3. Water recycling
4. Power management
5. Temperature control

All values used in these models are hypothetical demonstration values.

---

## 2. Oxygen Management Model

The oxygen system calculates the available oxygen inside the habitat.

### Mathematical Formula

O_new = O_current + O_generated - O_consumed - O_lost

Where:

- O_new = New oxygen quantity (kg)
- O_current = Previous oxygen quantity (kg)
- O_generated = Oxygen generated (kg)
- O_consumed = Oxygen consumed (kg)
- O_lost = Oxygen lost through leakage (kg)

### Simulation Values

| Parameter | Value |
|---|---:|
| Initial oxygen | 80 kg |
| Maximum capacity | 100 kg |
| Generation rate | 2 kg/hour |
| Consumption rate | 1.5 kg/hour |
| Warning level | 50 kg |
| Critical level | 25 kg |

### Example

80 + 2 - 1.5 - 0 = 80.5 kg

The resulting oxygen level is 80.5 kg.

---

## 3. CO₂ Removal Model

The CO₂ system calculates the accumulation and removal of carbon dioxide.

### Mathematical Formula

CO2_new = CO2_current + CO2_produced - CO2_removed

Where:

- CO2_new = New CO₂ quantity (kg)
- CO2_current = Previous CO₂ quantity (kg)
- CO2_produced = CO₂ generated (kg)
- CO2_removed = CO₂ removed by the scrubber (kg)

### Simulation Values

| Parameter | Value |
|---|---:|
| Initial CO₂ | 5 kg |
| Maximum capacity | 20 kg |
| Production rate | 0.8 kg/hour |
| Removal rate | 1 kg/hour |
| Warning level | 8 kg |
| Critical level | 12 kg |

### Example

5 + 0.8 - 1 = 4.8 kg

During scrubber failure, CO₂ removal becomes zero and CO₂ accumulates.

---

## 4. Water Recycling Model

The water system calculates available water after recycling, consumption and leakage.

### Mathematical Formula

W_new = W_current + W_recycled - W_consumed - W_lost

Where:

- W_new = New water quantity (litres)
- W_current = Previous water quantity (litres)
- W_recycled = Recycled water (litres)
- W_consumed = Water consumed (litres)
- W_lost = Water lost through leakage (litres)

### Simulation Values

| Parameter | Value |
|---|---:|
| Initial water | 100 litres |
| Maximum capacity | 150 litres |
| Recycling rate | 3 litres/hour |
| Consumption rate | 2.5 litres/hour |
| Warning level | 50 litres |
| Critical level | 25 litres |

### Example

100 + 3 - 2.5 - 0 = 100.5 litres

During power failure, the recycling system stops operating in the simplified model.

---

## 5. Power Management Model

The power system monitors battery energy, power generation and consumption.

### Mathematical Formula

E_new = E_current + (P_generated - P_consumed) × t

Where:

- E_new = New battery energy (kWh)
- E_current = Previous battery energy (kWh)
- P_generated = Generated power (kW)
- P_consumed = Consumed power (kW)
- t = Time duration (hours)

### Simulation Values

| Parameter | Value |
|---|---:|
| Initial battery energy | 100 kWh |
| Maximum battery capacity | 150 kWh |
| Generation rate | 10 kW |
| Consumption rate | 8 kW |
| Warning level | 40 kWh |
| Critical level | 20 kWh |

### Example

100 + (10 - 8) × 1 = 102 kWh

During generation failure:

102 + (0 - 8) × 1 = 94 kWh

The battery gradually decreases during power generation failure.

---

## 6. Temperature Control Model

The temperature system maintains the habitat temperature near a predefined target.

### Normal Operation

The temperature moves toward the target temperature.

T_new = T_current + ΔT

The temperature adjustment is limited by the configured control rate.

### Power or Equipment Failure

T_new = T_current - r × t

Where:

- T_new = New temperature (°C)
- T_current = Previous temperature (°C)
- r = Temperature drift rate (°C/hour)
- t = Time duration (hours)

### Simulation Values

| Parameter | Value |
|---|---:|
| Initial temperature | 22°C |
| Target temperature | 22°C |
| External temperature | -60°C |
| Temperature control rate | 0.5°C/hour |
| Temperature drift rate | 0.2°C/hour |
| Warning range | Below 18°C or above 26°C |
| Critical range | Below 10°C or above 35°C |

During equipment failure, the simplified model decreases habitat temperature by 0.2°C per hour.

---

## 7. Module Health Monitoring

The module health system monitors all five life-support systems.

Possible statuses:

- NORMAL
- WARNING
- CRITICAL

### Overall Health Logic

1. If any module is CRITICAL, overall status becomes CRITICAL.
2. Otherwise, if any module is WARNING, overall status becomes WARNING.
3. If all modules are NORMAL, overall status becomes NORMAL.

---

## 8. Emergency Intelligence Model

The emergency coordinator uses predefined rules to identify dangerous conditions.

Examples:

| Condition | Emergency | Recommended action |
|---|---|---|
| Low oxygen | Oxygen shortage | Activate backup oxygen |
| High CO₂ | CO₂ accumulation | Activate backup scrubber |
| Low water | Water shortage | Start water conservation |
| Low battery | Power emergency | Conserve battery energy |
| Extreme temperature | Temperature emergency | Activate backup temperature control |

The coordinator supports multiple simultaneous emergencies.

---

## 9. Model Limitations

- All simulation values are hypothetical.
- The models use simplified mathematical calculations.
- The temperature model is not a detailed thermal simulation.
- The system uses rule-based emergency decisions rather than machine learning.
- The current simulation does not represent a validated engineering design for a real Mars colony.

---

## 10. Conclusion

The mathematical models provide the foundation for simulating life-support operations in AtherHabitat.

The central simulation engine combines all five systems and passes their results to the module health monitor and emergency coordinator.