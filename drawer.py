from turtle import *

def play_turtle():
    def turtle_controller(do, val):
        do = do.upper()
        if do == "F":
            forward(val)
        elif do == "B":
            backward(val)
        elif do == "R":
            right(val)
        elif do == "L":
            left(val)
        elif do == "U":
            penup()
        elif do == "D":
            pendown()
        elif do == "N":
            reset()  # restart drawing, clears screen and resets turtle

    def string_artist(program):
        cmd_list = program.split("-")
        for command in cmd_list:
            if len(command) == 0:
                continue
            cmd_type = command[0]          # Fixed: was command(0), should be command[0]
            num = 0
            if len(command) > 1:
                num_string = command[1:]
                try:
                    num = int(num_string)
                except ValueError:
                    num = 0  # If no number or invalid, default to 0
            print(command, ":", cmd_type, num)
            turtle_controller(cmd_type, num)

    instructions = '''Enter a program for the turtle:
    eg L90-F100-R45-F70-R90-F70-R45-N-F100-R45-F70-R90-F70-R45
    N = New drawing
    U/D = Pen Up/Down
    F100 = Forward 100
    B50 = Backward 50
    R90 = Right turn 90 deg
    L45 = Left turn 45 deg'''

    screen = getscreen()

    while True:
        t_program = screen.textinput("Drawing Machine", instructions)
        if t_program is None or t_program.upper() == "END":
            break
        string_artist(t_program)

    done()
