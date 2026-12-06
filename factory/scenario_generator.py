from abc import ABC, abstractmethod


class ScenarioGenerator(ABC):

    @abstractmethod
    def generate(self):
        pass
