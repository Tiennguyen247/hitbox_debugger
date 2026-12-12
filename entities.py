from dataclasses import dataclass


@dataclass
class Hitbox:
    offset_x: float
    offset_y: float
    width: float
    height: float

    def bounds(self, origin_x: float, origin_y: float) -> tuple[float, float, float, float]:
        """Return (left, top, right, bottom) in world/screen coordinates."""
        left = origin_x + self.offset_x
        top = origin_y + self.offset_y
        right = left + self.width
        bottom = top + self.height
        return left, top, right, bottom


@dataclass
class Entity:
    entity_id: str
    x: float
    y: float
    width: float
    height: float
    hitbox: Hitbox
    body_color: tuple[int, int, int] = (70, 130, 180)

    def move_by(self, dx: float, dy: float) -> None:
        self.x += dx
        self.y += dy

    def move_to(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def hitbox_bounds(self) -> tuple[float, float, float, float]:
        return self.hitbox.bounds(self.x, self.y)