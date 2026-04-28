import json
import os

class ReflectionAgent:
    def __init__(self, tree_path):
        with open(tree_path, 'r', encoding='utf-8') as f:
            self.tree = json.load(f)['nodes']

        self.state = {
            "axis1_internal": 0,
            "axis1_external": 0,
            "axis2_contribution": 0,
            "axis2_entitlement": 0,
            "axis3_altrocentric": 0,
            "axis3_self_centric": 0
        }

        self.answers = {}

    def get_node(self, node_id):
        return next((n for n in self.tree if n['id'] == node_id), None)

    def update_state(self, signal):
        axis, value = signal.split(':')
        value = value.replace("-", "_")
        key = f"{axis}_{value}"

        if key in self.state:
            self.state[key] += 1

    def evaluate_condition(self, condition):
        try:
            return eval(condition, {}, self.state)
        except:
            return False

    def generate_summary(self):
        if self.state["axis1_internal"] >= self.state["axis1_external"]:
            axis1 = "You noticed your role in how situations played out"
        else:
            axis1 = "Many situations felt shaped by external factors"

        if self.state["axis2_contribution"] >= self.state["axis2_entitlement"]:
            axis2 = "and you leaned toward contributing where you could"
        else:
            axis2 = "and there were moments where expectations from others stood out"

        if self.state["axis3_altrocentric"] >= self.state["axis3_self_centric"]:
            axis3 = "You also showed awareness beyond just yourself"
        else:
            axis3 = "Your focus stayed mostly around your own experience"

        sample = next(iter(self.answers.values()), "your day")

        return f"""
--- SUMMARY ---

{axis1}, {axis2}.

{axis3}.

One moment that stood out: "{sample}"

Notice the pattern — it tends to repeat.
"""

    def run(self):
        current = self.get_node("START")

        while current:
            print(f"\n--- {current['type'].upper()} ---")

            if 'text' in current and current['text']:
                print(current['text'])

            if current['type'] == "end":
                break

            elif current['type'] == "question":
                for i, opt in enumerate(current['options']):
                    print(f"{i+1}. {opt['text']}")

                try:
                    choice = int(input("\nChoose: ")) - 1
                    selected = current['options'][choice]

                    self.answers[current['id']] = selected['text']

                    if 'signal' in selected:
                        self.update_state(selected['signal'])

                    next_id = selected['target']

                except:
                    print("Invalid input")
                    continue

            elif current['type'] == "decision":
                next_id = None
                for cond in current['conditions']:
                    if self.evaluate_condition(cond['if']):
                        next_id = cond['target']
                        break

            elif current['type'] == "summary":
                print(self.generate_summary())
                next_id = current['target']

            else:
                input("\n[Enter]")
                next_id = current.get('target')

            current = self.get_node(next_id)


if __name__ == "__main__":
    tree_file = os.path.join(os.path.dirname(__file__), '../tree/reflection-tree.json')
    agent = ReflectionAgent(tree_file)
    agent.run()