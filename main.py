import pygame
from collision import find_colliding_pairs
from entities import Entity, Hitbox
from renderer import Renderer


def create_sample_entities() -> list[Entity]:
    return [
        Entity(
            entity_id="player",
            x=180,
            y=250,
            width=70,
            height=70,
            hitbox=Hitbox(offset_x=12, offset_y=10, width=46, height=54),
            body_color=(65, 135, 215),
        ),
        Entity(
            entity_id="crate_a",
            x=400,
            y=220,
            width=100,
            height=70,
            hitbox=Hitbox(offset_x=0, offset_y=0, width=100, height=70),
            body_color=(165, 115, 65),
        ),
        Entity(
            entity_id="hazard_b",
            x=600,
            y=310,
            width=64,
            height=80,
            hitbox=Hitbox(offset_x=8, offset_y=16, width=48, height=48),
            body_color=(150, 75, 165),
        ),
    ]


def point_in_entity(px: float, py: float, entity: Entity) -> bool:
    in_body = (
        entity.x <= px <= entity.x + entity.width
        and entity.y <= py <= entity.y + entity.height
    )
    left, top, right, bottom = entity.hitbox_bounds()
    in_hitbox = left <= px <= right and top <= py <= bottom
    return in_body or in_hitbox


def clamp_entity(entity: Entity, win_w: int, win_h: int) -> None:
    max_x = max(0.0, win_w - entity.width)
    max_y = max(0.0, win_h - entity.height)
    entity.x = max(0.0, min(entity.x, max_x))
    entity.y = max(0.0, min(entity.y, max_y))


def main() -> None:
    pygame.init()
    width, height = 960, 620
    renderer = Renderer(width=width, height=height)
    clock = pygame.time.Clock()
    entities = create_sample_entities()

    selected: Entity | None = entities[0]
    dragging = False
    drag_offset_x = 0.0
    drag_offset_y = 0.0
    move_speed = 220.0  # pixels per second

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos
                clicked: Entity | None = None
                # Check topmost/last-drawn first so overlapping selections feel natural
                for entity in reversed(entities):
                    if point_in_entity(mx, my, entity):
                        clicked = entity
                        break

                selected = clicked
                if selected is not None:
                    dragging = True
                    drag_offset_x = mx - selected.x
                    drag_offset_y = my - selected.y
                else:
                    dragging = False

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                dragging = False

            elif event.type == pygame.MOUSEMOTION and dragging and selected is not None:
                mx, my = event.pos
                selected.move_to(mx - drag_offset_x, my - drag_offset_y)
                clamp_entity(selected, width, height)

        if selected is not None and not dragging:
            keys = pygame.key.get_pressed()
            dx = 0.0
            dy = 0.0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx -= move_speed * dt
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx += move_speed * dt
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                dy -= move_speed * dt
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy += move_speed * dt

            if dx != 0.0 or dy != 0.0:
                selected.move_by(dx, dy)
                clamp_entity(selected, width, height)

        pairs = find_colliding_pairs(entities)
        renderer.render(entities=entities, pairs=pairs, selected=selected)

    pygame.quit()


if __name__ == "__main__":
    main()