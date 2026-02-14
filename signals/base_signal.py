from abc import ABC, abstractmethod
from app_logger import logger

class TrafficSignal(ABC):
    """
    Abstract base class representing a generic traffic signal.

    This class defines the common structure for all traffic signal types.
    Subclasses must implement the green_time and signal_type methods.
    """

    def __init__(self, vehicle_count: int):
        """
        Initialize the traffic signal with vehicle count.

        Args:
            vehicle_count (int): Number of vehicles at the signal.
        """
        self._vehicle_count = vehicle_count
        logger.info(f"Traffic signal created with vehicle count = {vehicle_count}")  
    
    @abstractmethod
    def green_time(self):
        pass
    
    @abstractmethod
    def signal_type(self):
        pass
