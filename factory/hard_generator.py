from factory.scenario_generator import ScenarioGenerator


class HardScenarioGenerator(ScenarioGenerator):

    def generate(self):
        return {
            "difficulty": "Hard",
            "employees": 100,
            "departments": 10,
            "vacation_requests": 80,
            "conflicts": 15
        }
