from env import DevEnv
from models import Action

env = DevEnv()
obs = env.reset()

print("Task:", obs.input)

# Dummy model (replace later)
action = Action(output="print('Hello')")

obs, reward, done, info = env.step(action)

print("Reward:", reward)
