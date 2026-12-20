from factory.scenario_generator import ScenarioGenerator


class ScenarioGeneratorDecorator(ScenarioGenerator):

    def __init__(self, wrapped):
        self._wrapped = wrapped

    def generate(self):
        return self._wrapped.generate()
