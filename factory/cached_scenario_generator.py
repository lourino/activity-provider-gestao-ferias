from decorator.scenario_generator_decorator import ScenarioGeneratorDecorator


class CachedScenarioGenerator(ScenarioGeneratorDecorator):

    def __init__(self, wrapped, cache=None, key=None):
        super().__init__(wrapped)
        self._cache = cache if cache is not None else {}
        self._key = key or type(wrapped).__name__

    def generate(self):
        if self._key not in self._cache:
            self._cache[self._key] = self._wrapped.generate()

        return self._cache[self._key].copy()
