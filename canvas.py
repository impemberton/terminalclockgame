import math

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
        
    def draw_line(self, x0, y0, x1, y1, char="X"):

        if x0 - x1 == 0:
            if y0 > y1:
                x0, x1 = x1, x0
                y0, y1 = y1, y0
            points = [(x0, i) for i in range(y0, y1+1)]

        else:
            gradient = (y0 - y1) / (x0 - x1)
            intercept = y0 - gradient * x0
            if abs(x0 - x1) >= abs(y0 - y1):
                if x0 > x1:
                    x0, x1 = x1, x0
                    y0, y1 = y1, y0
                points = [(i, round(gradient * i + intercept)) for i in range(x0, x1+1)]
            else:
                if y0 > y1:
                    x0, x1 = x1, x0
                    y0, y1 = y1, y0
                points = [(round((i - intercept) / gradient), i) for i in range(y0, y1+1)]


        for x, y in points:
            self.grid[y][x] = char

    def draw_circle(self, centre, radius, segments):
        aspect_ratio = self.width / self.height
        cx, cy = centre
        rx, ry = (cx, cy + radius)
        points = []
        for i in range(segments):
            angle = i * ((2 * math.pi) / segments)
            x = ((rx - cx) * math.cos(angle) - (ry - cy) * math.sin(angle)) + cx
            y = ((ry - cy) * math.cos(angle) + (rx - cx) * math.sin(angle)) + cy
            
            x = ((x - cx) * aspect_ratio) + cx

            points.append((round(x), round(y)))

        for i in range(len(points)):
            j = (i + 1) % len(points)
            x0, y0 = points[i]
            x1, y1 = points[j]
            self.draw_line(x0, y0, x1, y1)
            




        



