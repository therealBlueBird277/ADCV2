class Action:
    pass


class EscapeAction(Action): #putting ()after the classes name and putting another classes name in it makes it into a sub class
    pass


class MovementAction(Action):
    def __init__(self, dx: int, dy: int):
        super().__init__()

        self.dx = dx
        self.dy = dy
