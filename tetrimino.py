

class Tetrimino:
    def __init__(self, typ) -> None:
        self.smer = 0
        self.pole = []
        self.vyska = 4
        self.sirka = 4
        self.farba = self.get_color(typ)
        match typ % 7:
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


    def get_color(self, typ):
        match typ % 7:
            case 0:
                return "cyan"
            case 1:
                return "orange"
            case 2:
                return "blue"
            case 3:
                return "green"
            case 4:
                return "red"
            case 5:
                return "yellow"
            case 6:
                return "purple"
        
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
