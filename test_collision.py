from collision import bounds_overlap, find_colliding_pairs
from entities import Entity, Hitbox


def make_entity(entity_id: str, x: float, y: float, w: float, h: float) -> Entity:
    return Entity(
        entity_id=entity_id,
        x=x,
        y=y,
        width=w,
        height=h,
        hitbox=Hitbox(offset_x=0, offset_y=0, width=w, height=h),
    )


def run_tests() -> None:
    # 1. Separated
    assert bounds_overlap((0, 0, 50, 50), (100, 100, 150, 150)) is False

    # 2. Overlapping
    assert bounds_overlap((0, 0, 60, 60), (40, 20, 100, 50)) is True

    # 3. Touching at an edge (x=60)
    assert bounds_overlap((0, 0, 60, 60), (60, 10, 120, 50)) is False

    # 4. Touching at a corner (60, 60)
    assert bounds_overlap((0, 0, 60, 60), (60, 60, 120, 120)) is False

    # 5. One inside another
    assert bounds_overlap((0, 0, 100, 100), (20, 20, 40, 40)) is True

    # 6. Zero / invalid width or height
    assert bounds_overlap((0, 0, 0, 50), (0, 0, 50, 50)) is False
    assert bounds_overlap((0, 0, 50, 50), (20, 20, 20, 40)) is False

    # 7. Multiple simultaneous overlaps with unique pairs
    a = make_entity("a", 0, 0, 60, 60)
    b = make_entity("b", 40, 10, 40, 40)
    c = make_entity("c", 10, 50, 40, 30)
    d = make_entity("d", 200, 200, 40, 40)
    pairs = find_colliding_pairs([a, b, c, d])    
    assert pairs == [("a", "b"), ("a", "c")]

    print("All Stage 5 collision QA assertions passed.")


if __name__ == "__main__":
    run_tests()