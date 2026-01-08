from canvas import Canvas
import math

class Clock(Canvas):
    def __init__(self, radius, width, height):
        super().__init__(width, height)
        self.radius = radius
        self.refresh()

    def set_clock(self, hour, minute):
        self.minute = minute
        self.hour = hour
        self.draw()

    def draw(self):
        min_hand_length = self.radius * 0.8
        hour_hand_length = self.radius * 0.6
        hour_angle = (2*math.pi * self.hour/12) - 0.5 * math.pi
        minute_angle = (2*math.pi * self.minute/60) - 0.5 * math.pi

        self.refresh()

        self.draw_circle((self.width // 2, self.height // 2), self.radius, 12)

      #  for i in range(60):
      #      angle = 2*math.pi * i/60
      #      self.draw_line_from_centre(angle, self.radius-4, 4)

      #  for i in range(12):
      #      angle = 2*math.pi * i/12
      #      self.draw_line_from_centre(angle, self.radius-6, 6)

        self.draw_hand(minute_angle, min_hand_length, "▪")
        self.draw_hand(hour_angle, hour_hand_length, "#")
        

    def draw_hand(self, angle, length, char="X"):
        self.draw_line_from_centre(angle, 0, length, char)

    def draw_line_from_centre(self, angle, distance, length, char="X"):
        aspect_ratio = self.width / self.height
        cx, cy = (self.width // 2, self.height // 2)
        x0, y0 = (round(cx + distance * math.cos(angle)), round(cy + distance * math.sin(angle)))
        x1, y1 = (round(cx + (distance+length) * math.cos(angle)), round(cy + (distance+length) * math.sin(angle)))
        x0 = round(((x0 - cx) * aspect_ratio) + cx)
        x1 = round(((x1 - cx) * aspect_ratio) + cx)
        self.draw_line(x0, y0, x1, y1, char)
