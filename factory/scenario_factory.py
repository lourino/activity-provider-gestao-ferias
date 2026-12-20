from factory.cached_scenario_generator import CachedScenarioGenerator
from factory.easy_generator import EasyScenarioGenerator
from factory.hard_generator import HardScenarioGenerator
from factory.medium_generator import MediumScenarioGenerator
from factory.validating_scenario_generator import ValidatingScenarioGenerator


class ScenarioFactory:

    _SCENARIO_CACHE = {}

    @staticmethod
    def create_generator(level):
        normalized_level = level.lower()

        if normalized_level == "easy":
            generator = EasyScenarioGenerator()
        elif normalized_level == "medium":
            generator = MediumScenarioGenerator()
        elif normalized_level == "hard":
            generator = HardScenarioGenerator()
        else:
            raise ValueError(
                f"Nível de dificuldade inválido: {level}"
            )

        cached = CachedScenarioGenerator(
            generator,
            cache=ScenarioFactory._SCENARIO_CACHE,
            key=normalized_level,
        )
        return ValidatingScenarioGenerator(cached)
