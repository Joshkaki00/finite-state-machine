# Finite State Machine (FSM) Design Pattern

## Learning Objectives

By the end of this lesson, you will be able to:

1\. Explain what are finite state machines (FSM).  
2\. Design FMSs for various applications.  
3\. Implement FSM in python.

## Why Finite State Machines?

Finite State Machines are everywhere. From vehicle's gearbox to ion channel molecular machinery in your body to blockchain/cryptocurrency technologies. Learning this concept helps you to understand various technologies and use this concept in your own programs.

## What is an FSM?

FSM is a way to model the behavior of some systems (but not all).  Consider a door at your house. A door can be 'opened' or 'closed'. We call these two possibilities \--- the 'state' of a door. A simple door does not have any other state. We show each state of our FSM with a circle: 

Another part of an FSM is its transitions. A transition happens when the state of your machine changes. In our door example, we have two transitions:

1\. An 'opened' door becomes a 'closed' door.  
2\. A 'closed' door becomes an 'opened' door.

We show transitions with arrows from one state to another:

This FSM describes door behavior. 

### Exercise 1: 

Simulate the above FSM in python.

### Solution: 

Let's simulate this in python code (old-school way):

`class Door:`  
    `def __init__(self):`  
        `self.state = 'opened'`

    `def push(self):`  
        `if self.state == 'opened':`  
           `self.state = 'closed'`  
           `print('The door gets closed.')`  
        `elif self.state == 'closed':`  
           `# nothing happens as the door is already closed.`  
           `pass`

    `def pull(self):`  
        `if self.state == 'opened':`  
           `# nothing happens as the door is already opened.`  
           `pass`  
        `elif self.state == 'closed':`  
             `self.state = 'opened'`  
             `print('The door gets opened')`

`door = Door()`  
`door.push()`  
`door.pull()`

This design works for simple scenarios but can get complex and confusing for more sophisticated systems. The next section is an example of a system like that.

## Side-Scrolling Example

This section has been copied (with small modification) from [here](https://gameprogrammingpatterns.com/state.html). 

We’re working on a little side-scrolling platformer. Our job is to implement the heroine that is the player’s avatar in the game world. That means making her respond to user input. Push the B button and she should jump. Assume we have done our thinking and have come up with the following FSM for character movement:

![A flowchart containing boxes for Standing, Jumping, Diving, and Ducking. Arrows for button presses and releases connect some of the boxes.][image1]  
from: https\://gameprogrammingpatterns.com/state.html

### Exercise 2: List all actions (transitions) that the user can apply to these states. 

Here we have a box for each thing the heroine can be doing: standing, jumping, ducking, and diving. When she can respond to a button press in one of those states, you draw an arrow from that box, label it with that button, and connect it to the state she changes to.

Pressing down while standing transitions to the ducking state. Pressing down while jumping transitions to diving. If no transition is defined for input on the current state, the input is ignored.

In python code, we write the states of our heroine as follows:

`['standing', 'jumping', 'ducking', 'diving']`

 Now what things can cause state change? The transitions among states happen because of the following actions:

* press b  
* press down  
* release down

we show these actions with variable 'input'.

Now let's write the python code for this FSM:  
   
`def handle_input(input):`  
    **`if state == 'standing'`**`:`  
        `if input == 'press-b':`  
            `state = 'jumping'`  
            `y_velocity = JUMP_VELOCITY`  
            `set_graphics(IMAGE_JUMP)`  
        `if input == 'press-down':`  
            `state = 'ducking'`  
            `set_graphics(IMAGE_DUCK)`  
   `elif state == 'jumping':`  
        `if input == 'press-down':`  
            `state = 'diving'`  
            `set_graphics(IMAGE_DIVE)`  
  **`elif state == 'ducking':`**        `if input == 'release-down':`  
            `state = 'standing'`  
            `set_graphics(IMAGE_STAND)`

This is the simplest way to implement a state machine and is fine for some uses.

Say we want to add a move where our heroine can duck for a while to charge up and unleash a special attack. While she’s ducking, we need to track the charge time.

We add a charge\_time field to Heroine to store how long the attack has charged. Assume we already have an update() that gets called each frame. In there, we add:

`def update():`  
    `if state == 'ducking'`  
        `chargd_time += 1`  
        `if charge_time > MAX_CHARGE:`  
            `super_bomb()`

We need to reset the timer when she starts ducking, so we modify handle\_input():

`def handle_input(input):`  
    **`if state == 'standing'`**`:`  
        `if input == 'press-b':`  
            `state = 'jumping'`  
            `y_velocity = JUMP_VELOCITY`  
            `set_graphics(IMAGE_JUMP)`  
        `if input == 'press-down':`  
            `state = 'ducking'`  
            **`charge_time = 0`**  
            `set_graphics(IMAGE_DUCK)`  
`...`

## The FSM Pattern

We can rewrite the above program using a state pattern. In the words of Gang of Four (the creator of the design pattern book):

*Allow an object to alter its behavior when its internal state changes. The object will appear to change its class.*

![DiagramDescription automatically generated][image2]  
from [Head First Design Pattern book](https://www.amazon.com/Head-First-Design-Patterns-Brain-Friendly/dp/0596007124/ref=sr_1_3?crid=S5O9YNY0OUQ1&dchild=1&keywords=head+first+design+patterns&qid=1614866371&sprefix=head+first+de%2Caps%2C352&sr=8-3)

The State class:

`class State:`  
    `def handle_input(heroine, input)`  
        `pass`  
    `def update(heroine)`  
        `pass`

## Classes for each state

For each state, we define a class that implements the interface. Its methods define the heroine’s behavior when in that state.

`class StandingState(State):`  
    `def handle_input(heroine, input):`  
            `if input == 'press-b':`  
                `self.y_velocity = JUMP_VELOCITY`  
                `set_graphics(IMAGE_JUMP)`  
                `# state = 'jumping'`  
                `return JumpingState()`  
        `if input == 'press-down':`  
            `set_graphics(IMAGE_DUCK)`  
            `state = 'ducking'`  
            `return DuckingState()`

    `def update(heroine):`  
        `self.charge_time += 1`  
        `if charge_time > MAX_CHARGE:`  
            `herione.super_bomb()`

We write this for all other states:

`class JumpingState(State):`  
`...`  
`class DuckingState(State):`  
`...`

Our *Context* class is *Heroine* class:

`class Heroine:`  
    `def __init__(self):`  
        `self.state = StandingState(self)`

    `def handle_input(input):`  
       `self.state.handle(input)`  
     
For each action we can do on the state, we create a method on the context class (Heroine).

## Problems with FSM ([\+](https://web.stanford.edu/class/cs123/lectures/CS123_lec08_HFSM_BT.pdf))

• Maintainability: when adding or removing a state, it is necessary to change the conditions of all other states that have transitioned to the new or old one. Big changes are more susceptible to errors that may pass unnoticed.  
• Scalability: FSMs with many states lose the advantage of graphical readability, becoming a nightmare of boxes and arrows.  
• Reusability: as the conditions are inside the states, the coupling between the states is strong, being practically impossible to use the same behavior in multiple projects.

### Exercise 3: 

Implement the following FSM in python.

![DiagramDescription automatically generated][image3]

**Note: You do not need to submit any exercise for this lesson.**