from factory.easy_generator import EasyScenarioGenerator
from factory.medium_generator import MediumScenarioGenerator
from factory.hard_generator import HardScenarioGenerator


class ScenarioFactory:

    @staticmethod
    def create_generator(level):
        if level.lower() == "easy":
            return EasyScenarioGenerator()

        if level.lower() == "medium":
            return MediumScenarioGenerator()

        if level.lower() == "hard":
            return HardScenarioGenerator()

        raise ValueError(
            f"Nível de dificuldade inválido: {level}"
        )
