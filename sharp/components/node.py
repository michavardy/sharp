from abc import ABC, abstractmethod

class BaseNode(ABC):


    @classmethod
    def set_params(cls, params: dict):
        """Dynamically inject config parameters into the node instance."""
        for key, value in params.items():
            if hasattr(cls, key):
                setattr(cls, key, value)
            else:
                print(f"[WARN] {cls.__name__}: Unknown param '{key}' ignored.")

    @classmethod
    @abstractmethod
    def run(cls, input_data):
        """Each subclass must implement this method."""
        pass