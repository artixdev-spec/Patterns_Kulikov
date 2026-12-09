from abc import ABC, abstractmethod
class base_model(ABC):
    @abstractmethod
    def validate(self) -> None:
        raise NotImplementedError