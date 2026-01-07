class Canvas:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.refresh()

    def refresh(self, char=" "):
        self.grid = [[char for _ in range(self.width)] for _ in range(self.height)]
        
    def print_grid(self):
        for line in self.grid:
            print("".join(line))
        
    def draw_line(self, x0, y0, x1, y1):
        if x0 > x1:
            x0, x1 = x1, x0
            y0, y1 = y1, y0

        if x0 - x1 == 0:
            points = [(x0, i) for i in range(y0, y1+1)]
        else:
            gradient = (y0 - y1) / (x0 - x1)
            intercept = y0 - gradient * x0
            if abs(x0 - x1) > abs(y0 - y1):
                points = [(i, round(gradient * i + intercept)) for i in range(x0, x1+1)]
            else:
                points = [(round((i - intercept) / gradient), i) for i in range(y0, y1+1)]

        print(points)
        for x, y in points:
            self.grid[y][x] = "X"
        



