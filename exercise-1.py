class Door:
    def __init__(self):
        self.state = "opened"

    def push(self):
        if self.state == "opened":
            self.state = "closed"
            print("The door gets closed.")
        elif self.state == "closed":
            pass  # already closed

    def pull(self):
        if self.state == "opened":
            pass  # already opened
        elif self.state == "closed":
            self.state = "opened"
            print("The door gets opened")


door = Door()
door.push()  # opened -> closed
door.pull()  # closed -> opened
