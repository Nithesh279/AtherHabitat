# AtherHabitat Simulation Configuration

# Oxygen system values (hypothetical simulation values)

OXYGEN_INITIAL_LEVEL = 80.0       # kg
OXYGEN_MAX_CAPACITY = 100.0       # kg

OXYGEN_GENERATION_RATE = 2.0      # kg per hour
OXYGEN_CONSUMPTION_RATE = 1.5     # kg per hour

OXYGEN_WARNING_LEVEL = 50.0       # kg
OXYGEN_CRITICAL_LEVEL = 25.0      # kg


# Simulation time

TIME_STEP = 1                     # hour

# CO2 system values (hypothetical simulation values)

CO2_INITIAL_LEVEL = 5.0          # kg
CO2_MAX_CAPACITY = 20.0          # kg

CO2_PRODUCTION_RATE = 0.8        # kg per hour
CO2_REMOVAL_RATE = 1.0           # kg per hour

CO2_WARNING_LEVEL = 8.0          # kg
CO2_CRITICAL_LEVEL = 12.0        # kg

# Water system values (hypothetical simulation values)

WATER_INITIAL_LEVEL = 100.0       # Litres
WATER_MAX_CAPACITY = 150.0        # Litres

WATER_RECYCLING_RATE = 3.0        # Litres per hour
WATER_CONSUMPTION_RATE = 2.5      # Litres per hour

WATER_WARNING_LEVEL = 50.0        # Litres
WATER_CRITICAL_LEVEL = 25.0       # Litres

# Power system values (hypothetical simulation values)

BATTERY_INITIAL_LEVEL = 100.0    # kWh
BATTERY_MAX_CAPACITY = 150.0     # kWh

POWER_GENERATION_RATE = 10.0     # kW
POWER_CONSUMPTION_RATE = 8.0     # kW

BATTERY_WARNING_LEVEL = 40.0     # kWh
BATTERY_CRITICAL_LEVEL = 20.0    # kWh

# Temperature system values (hypothetical simulation values)

TEMPERATURE_INITIAL = 22.0       # Celsius
TEMPERATURE_TARGET = 22.0        # Celsius

EXTERNAL_TEMPERATURE = -60.0      # Celsius

TEMPERATURE_CONTROL_RATE = 0.5    # Celsius per hour
TEMPERATURE_DRIFT_RATE = 0.2     # Celsius per hour

TEMPERATURE_WARNING_LOW = 18.0
TEMPERATURE_WARNING_HIGH = 26.0

TEMPERATURE_CRITICAL_LOW = 10.0
TEMPERATURE_CRITICAL_HIGH = 35.0