from signals.base_signal import TrafficSignal
from app_logger import logger
from config import(
     CITY_HIGH_TRAFFIC_TIME,
     CITY_LOW_GREEN_TIME,
     CITY_LOW_TRAFFIC_LIMIT
 )

class CitySignal(TrafficSignal):
    """
    CitySignal class represents a traffic signal operating in a city area.

    It determines the green signal time based on the number of vehicles
    and predefined city traffic configuration limits.
    """

    def green_time(self) -> int:
        """
        Calculate green signal time for the city signal.

        Returns:
            int: Green signal duration in seconds based on vehicle count.
        """
        logger.info("Calulating green time for city signal")
        if self._vehicle_count < CITY_LOW_TRAFFIC_LIMIT:
            return CITY_LOW_GREEN_TIME
        return CITY_HIGH_TRAFFIC_TIME
    
    def signal_type(self) -> str:
        """
        Return the type of the traffic signal.

        Returns:
            str: Type of the signal ("City Signal").
        """
        return "City Signal"
    
