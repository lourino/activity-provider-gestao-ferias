from factory.scenario_generator import ScenarioGenerator


class MediumScenarioGenerator(ScenarioGenerator):

    def generate(self):
        return {
            "difficulty": "Medium",
            "employees": 50,
            "departments": 5,
            "vacation_requests": 30,
            "conflicts": 5
        }
