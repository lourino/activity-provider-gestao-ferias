from factory.scenario_generator import ScenarioGenerator


class EasyScenarioGenerator(ScenarioGenerator):

    def generate(self):
        return {
            "difficulty": "Easy",
            "employees": 20,
            "departments": 2,
            "vacation_requests": 10,
            "conflicts": 1
        }
