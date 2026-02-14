from signals.base_signal import TrafficSignal
from app_logger import logger
from config import(
     HIGHWAY_HIGH_TRAFFIC_TIME,
     HIGHWAY_LOW_GREEN_TIME,
     HIGHWAY_LOW_TRAFFIC_LIMIT
 )

class HighwaySignal(TrafficSignal):
    """
    HighwaySignal class represents a traffic signal operating on highways.

    It determines the green signal duration based on highway traffic
    configuration limits and vehicle count.
    """

    def green_time(self) -> int:
        """
        Calculate green signal time for the highway signal.

        Returns:
            int: Green signal duration in seconds based on vehicle count.
        """
        logger.info("Calulating green time for highway signal")
        if self._vehicle_count < HIGHWAY_LOW_TRAFFIC_LIMIT:
            return HIGHWAY_LOW_GREEN_TIME
        return HIGHWAY_HIGH_TRAFFIC_TIME

    def signal_type(self) -> str:
        """
        Return the type of the traffic signal.

        Returns:
            str: Type of the signal ("Highway Signal").
        """
        return "Highway Signal"
