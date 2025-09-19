class SimpleReflexVacuumAgent:
    def __init__(self):
        pass

    def perceive(self, location, status):
        action=None
        if status not in ['Clean','Dirty']:
            return "Invalid status. Use 'Clean' or 'Dirty'."

        if status == 'Dirty':
            action = 'Suck'
        elif location == 'A':
            action = 'Move Right'
        else:
            action = 'Move Left'

        return action
    
agent=SimpleReflexVacuumAgent()
print(agent.perceive('A','Dirty'))  # Output: Suck  
print(agent.perceive('B','Dirty'))  # Output: Move Right
print(agent.perceive('A','Clean'))  # Output: Move Right
print(agent.perceive('B','Suck'))  # Output: Move Left

