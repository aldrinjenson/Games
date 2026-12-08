"""Record a headless, autopiloted run of Space_Invaders.py into PNG frames.

The game itself is not modified: this script runs it unchanged with an SDL dummy
display, feeds it keyboard events from a tiny autopilot, and saves every Nth frame.

    uv run --python 3.12 --with pygame demos/record_space_invaders.py <out_dir>
"""
import os, sys, time

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
import pygame

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "frames")
TOTAL_FRAMES, EVERY = 1500, 3          # ~15 s of game time at the game's ~100 fps pace
os.makedirs(OUT, exist_ok=True)
GAME_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Space_Invaders")
os.chdir(GAME_DIR)

g = {}                                  # holds the game's globals dict once it starts
frame = [0]
held = [None]
real_get, real_update = pygame.event.get, pygame.display.update

def key(kind, k):
    return pygame.event.Event(kind, key=k)

def autopilot():
    """Steer under the lowest invader and fire whenever the gun is free."""
    evs = list(real_get())
    if frame[0] >= TOTAL_FRAMES:
        return evs + [pygame.event.Event(pygame.QUIT)]
    ns = g.get("__ns__")
    if not ns or "enemy" not in ns:
        return evs
    px = ns["playerX"] + 32
    target = max(ns["enemy"], key=lambda e: e.y)
    tx = target.x + 32 + target.x_change * 6     # lead the target a little
    want = None
    if tx > px + 12: want = pygame.K_RIGHT
    elif tx < px - 12: want = pygame.K_LEFT
    if want != held[0]:
        if held[0]: evs.append(key(pygame.KEYUP, held[0]))
        if want: evs.append(key(pygame.KEYDOWN, want))
        held[0] = want
    if not ns["bullet_in_motion"] and abs(tx - px) < 40:
        evs.append(key(pygame.KEYDOWN, pygame.K_SPACE))
    return evs

def update(*a, **k):
    real_update(*a, **k)
    if frame[0] % EVERY == 0:
        pygame.image.save(pygame.display.get_surface(), f"{OUT}/{frame[0]//EVERY:05d}.png")
    frame[0] += 1

pygame.event.get = autopilot
pygame.display.update = update
time.sleep = lambda s: None

# Run the game in a globals dict we keep a handle on, so the autopilot can see it.
ns = {"__name__": "__main__"}
g["__ns__"] = ns
exec(compile(open("Space_Invaders.py").read(), "Space_Invaders.py", "exec"), ns)
print(f"saved {frame[0] // EVERY} frames to {OUT}")
