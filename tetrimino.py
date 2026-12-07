

class Tetrimino:
    def __init__(self, typ) -> None:
        self.smer = 0
        self.pole = []
        self.vyska = 4
        self.sirka = 4
        match typ % 6:
            case 0:
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 1, 0])

            case 1:
                self.pole.extend([0, 0, 0, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 1, 1, 0])
            case 2:
                self.pole.extend([0, 0, 0, 0])
                self.pole.extend([0, 1, 1, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 1, 0])

            case 3:
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 1, 1, 0])
                self.pole.extend([0, 1, 0, 0])
                self.pole.extend([0, 0, 0, 0])
            case 4:
                self.pole.extend([0, 1, 0, 0])
                self.pole.extend([0, 1, 1, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 0, 0])
            case 5:
                self.pole.extend([0, 0, 0, 0])
                self.pole.extend([0, 1, 1, 0])
                self.pole.extend([0, 1, 1, 0])
                self.pole.extend([0, 0, 0, 0])
            case 6:
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 1, 1, 0])
                self.pole.extend([0, 0, 1, 0])
                self.pole.extend([0, 0, 0, 0])


    def otoc(self, x, y, smer : int):
        match smer % 4:
            case 0:
                return y * 4 + x
            case 1:
                return 12 + y - (x * 4)
            case 2:
                return 15 - (y * 4) - x
            case 3:
                return 3 - y + (x * 4)
        return -1
