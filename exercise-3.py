class State:
    def insert_quarter(self, machine):
        pass

    def eject_quarter(self, machine):
        pass

    def turn_crank(self, machine):
        pass

    def dispense(self, machine):
        pass


class NoQuarterState(State):
    def insert_quarter(self, machine):
        print("You inserted a quarter")
        machine.set_state(machine.has_quarter_state)

    def eject_quarter(self, machine):
        print("You haven't inserted a quarter")

    def turn_crank(self, machine):
        print("You turned, but there's no quarter")

    def dispense(self, machine):
        print("You need to pay first")


class HasQuarterState(State):
    def insert_quarter(self, machine):
        print("You can't insert another quarter")

    def eject_quarter(self, machine):
        print("Quarter returned")
        machine.set_state(machine.no_quarter_state)

    def turn_crank(self, machine):
        print("You turned...")
        machine.set_state(machine.sold_state)

    def dispense(self, machine):
        print("No gumball dispensed")


class SoldState(State):
    def insert_quarter(self, machine):
        print("Please wait, we're already giving you a gumball")

    def eject_quarter(self, machine):
        print("Sorry, you already turned the crank")

    def turn_crank(self, machine):
        print("Turning twice doesn't get you another gumball")

    def dispense(self, machine):
        machine.release_ball()
        if machine.count > 0:
            machine.set_state(machine.no_quarter_state)
        else:
            print("Oops, out of gumballs!")
            machine.set_state(machine.sold_out_state)


class SoldOutState(State):
    def insert_quarter(self, machine):
        print("You can't insert a quarter, the machine is sold out")

    def eject_quarter(self, machine):
        print("You can't eject, you haven't inserted a quarter yet")

    def turn_crank(self, machine):
        print("You turned, but there are no gumballs")

    def dispense(self, machine):
        print("No gumball dispensed")


class GumballMachine:
    def __init__(self, count):
        self.no_quarter_state = NoQuarterState()
        self.has_quarter_state = HasQuarterState()
        self.sold_state = SoldState()
        self.sold_out_state = SoldOutState()

        self.count = count
        if count > 0:
            self.state = self.no_quarter_state
        else:
            self.state = self.sold_out_state

    def set_state(self, state):
        self.state = state

    def release_ball(self):
        print("A gumball comes rolling out the slot...")
        if self.count > 0:
            self.count -= 1

    def insert_quarter(self):
        self.state.insert_quarter(self)

    def eject_quarter(self):
        self.state.eject_quarter(self)

    def turn_crank(self):
        self.state.turn_crank(self)
        self.state.dispense(self)


if __name__ == "__main__":
    m = GumballMachine(2)
    m.insert_quarter()
    m.turn_crank()
    m.insert_quarter()
    m.eject_quarter()
    m.insert_quarter()
    m.turn_crank()
