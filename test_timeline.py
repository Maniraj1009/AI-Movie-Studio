from pathlib import Path

from core.timeline import Timeline


timeline = Timeline()

assert timeline.scene_count() == 0
assert timeline.total_duration() == 0

first_scene = timeline.add_scene(
    image_path=Path("projects/demo/assets/images/first.png")
)

second_scene = timeline.add_scene(
    image_path=Path("projects/demo/assets/images/second.png"),
    duration=7.5,
    transition="Fade",
)

third_scene = timeline.add_scene(
    image_path=Path("projects/demo/assets/images/third.png"),
    duration=2.5,
)

assert timeline.scene_count() == 3
assert timeline.total_duration() == 15.0

assert first_scene.duration == 5.0
assert first_scene.transition == "None"
assert first_scene.order == 0

assert second_scene.duration == 7.5
assert second_scene.transition == "Fade"
assert second_scene.order == 1

assert third_scene.order == 2

moved = timeline.move_scene(third_scene.id, 0)

assert moved is True
assert timeline.scenes[0].id == third_scene.id
assert timeline.scenes[0].order == 0
assert timeline.scenes[1].id == first_scene.id
assert timeline.scenes[1].order == 1
assert timeline.scenes[2].id == second_scene.id
assert timeline.scenes[2].order == 2

invalid_move = timeline.move_scene(first_scene.id, 99)

assert invalid_move is False
assert timeline.scenes[1].id == first_scene.id

removed = timeline.remove_scene(first_scene.id)

assert removed is True
assert timeline.scene_count() == 2
assert timeline.scenes[0].order == 0
assert timeline.scenes[1].order == 1

missing_removed = timeline.remove_scene(first_scene.id)

assert missing_removed is False

timeline.clear()

assert timeline.scene_count() == 0
assert timeline.total_duration() == 0

print("Timeline tests passed.")
