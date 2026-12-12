from entities import Entity

Bounds = tuple[float, float, float, float]


def has_valid_bounds(bounds: Bounds) -> bool:
    left, top, right, bottom = bounds
    return right > left and bottom > top


def bounds_overlap(a: Bounds, b: Bounds) -> bool:
    """Return True iff two axis-aligned rectangles overlap with positive area."""
    if not (has_valid_bounds(a) and has_valid_bounds(b)):
        return False

    a_left, a_top, a_right, a_bottom = a
    b_left, b_top, b_right, b_bottom = b

    overlap_x = (a_left < b_right) and (a_right > b_left)
    overlap_y = (a_top < b_bottom) and (a_bottom > b_top)
    return overlap_x and overlap_y


def entities_collide(entity_a: Entity, entity_b: Entity) -> bool:
    return bounds_overlap(entity_a.hitbox_bounds(), entity_b.hitbox_bounds())


def find_colliding_pairs(entities: list[Entity]) -> list[tuple[str, str]]:
    """Return unique (id_a, id_b) pairs for overlapping hitboxes without duplicates."""
    pairs: list[tuple[str, str]] = []
    count = len(entities)

    for i in range(count):
        for j in range(i + 1, count):
            if entities_collide(entities[i], entities[j]):
                pairs.append((entities[i].entity_id, entities[j].entity_id))

    return pairs