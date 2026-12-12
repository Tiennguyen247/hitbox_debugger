import pygame
from entities import Entity


class Renderer:
    def __init__(self, width: int = 960, height: int = 620) -> None:
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("2D Hitbox & Collision Debugger - Stage 4")
        self.font = pygame.font.SysFont("consolas", 15)
        self.panel_font = pygame.font.SysFont("consolas", 14)

        self.bg_color = (24, 27, 33)
        self.grid_color = (34, 38, 46)
        self.body_border = (210, 220, 235)
        self.hitbox_idle_color = (80, 220, 120)
        self.hitbox_hit_color = (245, 75, 75)
        self.selected_color = (250, 204, 21)
        self.label_color = (235, 240, 245)

        self.panel_bg = (17, 20, 25)
        self.panel_border = (65, 75, 90)

    def _draw_grid(self, step: int = 50) -> None:
        for x in range(0, self.width, step):
            pygame.draw.line(self.screen, self.grid_color, (x, 0), (x, self.height), 1)
        for y in range(0, self.height, step):
            pygame.draw.line(self.screen, self.grid_color, (0, y), (self.width, y), 1)

    def draw_entity(
        self,
        entity: Entity,
        is_colliding: bool,
        is_selected: bool,
    ) -> None:
        body_rect = pygame.Rect(
            round(entity.x),
            round(entity.y),
            round(entity.width),
            round(entity.height),
        )
        pygame.draw.rect(self.screen, entity.body_color, body_rect)
        pygame.draw.rect(self.screen, self.body_border, body_rect, width=1)

        if is_selected:
            sel_rect = body_rect.inflate(8, 8)
            pygame.draw.rect(self.screen, self.selected_color, sel_rect, width=2)

        left, top, right, bottom = entity.hitbox_bounds()
        hb_rect = pygame.Rect(
            round(left),
            round(top),
            round(right - left),
            round(bottom - top),
        )
        hb_color = self.hitbox_hit_color if is_colliding else self.hitbox_idle_color
        pygame.draw.rect(self.screen, hb_color, hb_rect, width=2)

        info_text = f"{entity.entity_id} ({entity.x:.0f}, {entity.y:.0f})"
        text_surf = self.font.render(info_text, True, self.label_color)
        self.screen.blit(text_surf, (hb_rect.x, max(4, hb_rect.y - 20)))

    def draw_debug_panel(
        self,
        selected: Entity | None,
        pairs: list[tuple[str, str]],
    ) -> None:
        panel_rect = pygame.Rect(16, 16, 330, 148)
        pygame.draw.rect(self.screen, self.panel_bg, panel_rect)
        pygame.draw.rect(self.screen, self.panel_border, panel_rect, width=1)

        if selected is not None:
            sel_id = selected.entity_id
            pos_str = f"({selected.x:.1f}, {selected.y:.1f})"
            hb_size_str = f"{selected.hitbox.width:.0f} x {selected.hitbox.height:.0f}"
        else:
            sel_id = "None"
            pos_str = "N/A"
            hb_size_str = "N/A"

        pairs_str = ", ".join(f"{a} & {b}" for a, b in pairs) if pairs else "None"

        lines = [
            f"Selected ID : {sel_id}",
            f"Position    : {pos_str}",
            f"Hitbox Size : {hb_size_str}",
            f"Active Pairs: {len(pairs)}",
            f"Colliding   : {pairs_str}",
            "Move: Drag or WASD/Arrows",
        ]

        y_cursor = panel_rect.y + 10
        for line in lines:
            surf = self.panel_font.render(line, True, self.label_color)
            self.screen.blit(surf, (panel_rect.x + 12, y_cursor))
            y_cursor += 21

    def render(
        self,
        entities: list[Entity],
        pairs: list[tuple[str, str]],
        selected: Entity | None,
    ) -> None:
        colliding_ids = {entity_id for pair in pairs for entity_id in pair}

        self.screen.fill(self.bg_color)
        self._draw_grid()

        for entity in entities:
            self.draw_entity(
                entity=entity,
                is_colliding=entity.entity_id in colliding_ids,
                is_selected=(selected is not None and entity.entity_id == selected.entity_id),
            )

        self.draw_debug_panel(selected=selected, pairs=pairs)
        pygame.display.flip()