from app_logger import logger
from signals.base_signal import TrafficSignal


class SignalController:
    """
    SignalController is responsible for operating traffic signals.

    It interacts with different signal types and executes
    their green time logic.
    """

    def operate(self, signal: TrafficSignal) -> None:
        """
        Operate the given traffic signal.

        Args:
            signal (TrafficSignal): Instance of a traffic signal
                                    (CitySignal or HighwaySignal).

        Returns:
            None
        """
        logger.info(f"SignalController started for {signal.signal_type()}")
        time = signal.green_time()
        logger.info(f"{signal.signal_type()} ---> Green for {time} seconds")
        logger.info("SignalController operation completed")
