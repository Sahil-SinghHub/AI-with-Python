import random
import time

class reflexvaccumcleaner:
    def __init__(self):
        self.rooms=['A','B','C','D']
        self.location=random.choice(self.rooms)
        self.environment={room:random.choice(['Clean','Dirty']) for room in self.rooms}
    def perceive(self):
        return self.environment[self.location]
    
    def act(self,status):
        if status=='Dirty':
           print(f"Vaccum in Room {self.location}: DIRTY->Cleaning...")
           self.environment[self.location]='Clean'
        else:
            old_location=self.location
            current_index=self.rooms.index(self.location)
            self.location=self.rooms[(current_index+1)%len(self.rooms)]
            print(f"Vaccum in Room {old_location}: CLEAN->Moving to Room {self.location}...")

    def is_done(self):
        return all(status=='Clean' for status in self.environment.values())
    
agent=reflexvaccumcleaner()
step=1
print("Initial Environment:",agent.environment,"\n")

while not agent.is_done():
    print(f"--Step {step}--")
    status=agent.perceive()
    agent.act(status)
    print("Current Environment:",agent.environment,"\n")
    step+=1
    time.sleep(1)

print("All rooms are clean!")