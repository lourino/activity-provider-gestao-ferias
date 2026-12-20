from decorator.scenario_generator_decorator import ScenarioGeneratorDecorator


class ValidatingScenarioGenerator(ScenarioGeneratorDecorator):

    INTEGER_FIELDS = (
        "employees",
        "departments",
        "vacation_requests",
        "conflicts",
    )

    def generate(self):
        scenario = self._wrapped.generate()

        if not isinstance(scenario.get("difficulty"), str):
            raise ValueError("Cenário inválido: difficulty deve ser um texto")

        for field in self.INTEGER_FIELDS:
            value = scenario.get(field)
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise ValueError(
                    f"Cenário inválido: {field} deve ser um inteiro não negativo"
                )

        return scenario
