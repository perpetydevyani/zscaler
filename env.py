from models import Observation, Action
from tasks import get_task
from grader import grade

class DevEnv:
    def __init__(self):
        self.current_task = None
        self.done = False

    def reset(self):
        self.current_task = get_task()
        self.done = False
        return Observation(input=self.current_task["input"])

    def step(self, action: Action):
        score = grade(self.current_task, action.output)

        reward = score
        self.done = True

        return (
            Observation(input=self.current_task["input"]),
            reward,
            self.done,
            {"score": score}
        )

    def state(self):
        return self.current_task
