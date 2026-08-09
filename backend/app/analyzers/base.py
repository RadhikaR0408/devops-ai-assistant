from abc import ABC, abstractmethod

class BaseAnalyzer(ABC):

    @abstractmethod
    def analyze(self, text: str):
        """Analyze an error or log."""
        pass