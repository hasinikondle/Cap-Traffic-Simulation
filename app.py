"""
Main entry point for the Traffic Signal Simulation project.

This module:
- Collects vehicle input from the user
- Creates city and highway signal objects
- Uses SignalController to operate signals
- Logs simulation start and completion
"""
from signals.city_signal import CitySignal
from signals.highway_signal import HighwaySignal
from controller.controller import SignalController
from app_logger import logger

logger.info("Traffic Simulation Started")

controller = SignalController()

city_vehicle = int(input("Enter number of vehicle for city: "))
highway_vehicle = int(input("Enter number of vehicle for Highway: "))

citySignal = CitySignal(city_vehicle)
highwaySignal = HighwaySignal(highway_vehicle)

controller.operate(citySignal)
controller.operate(highwaySignal)

logger.info("Simulation Completed")

citySignal = CitySignal(30)
highwaySignal = HighwaySignal(40)