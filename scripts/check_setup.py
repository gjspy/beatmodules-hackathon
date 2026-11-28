"""Check the desktop toolchain independently of any SIGNAL game code."""

import argparse
import os
import platform
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Use SDL's dummy display")
    args = parser.parse_args()

    print(f"Python {platform.python_version()} ({platform.system()}, {platform.machine()})")
    if sys.implementation.name != "cpython" or sys.version_info[:2] not in {(3, 12), (3, 13)}:
        print("Use standard CPython 3.12 or 3.13 and recreate the virtual environment.", file=sys.stderr)
        return 1

    os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
    if args.headless:
        os.environ["SDL_VIDEODRIVER"] = "dummy"

    try:
        import numpy as np
        import pygame
    except ImportError as error:
        print(f"Import failed: {error}", file=sys.stderr)
        print("Use the virtual environment's Python to install requirements.txt.", file=sys.stderr)
        return 1

    print(f"Pygame {pygame.version.ver} / SDL {pygame.get_sdl_version()}")
    print(f"NumPy {np.__version__}")

    try:
        pygame.display.init()
        pygame.font.init()
        screen = pygame.display.set_mode((520, 180))
        pygame.display.set_caption("SIGNAL 2D setup check")

        swatch = pygame.Surface((3, 2), depth=32)
        rgb = (248, 187, 110)
        swatch.fill(rgb)
        pixels = pygame.surfarray.array3d(swatch)
        restored = pygame.surfarray.make_surface(pixels)
        if not (
            pixels.shape == (3, 2, 3)
            and pixels.dtype == np.uint8
            and np.all(pixels == rgb)
            and restored.get_at((1, 1))[:3] == rgb
        ):
            raise RuntimeError("Pygame and NumPy did not preserve the RGB pixels.")

        screen.fill((18, 32, 44))
        heading = pygame.font.Font(None, 40).render("SIGNAL 2D setup passed", True, rgb)
        hint = pygame.font.Font(None, 25).render("Press Escape or close this window.", True, (234, 239, 243))
        screen.blit(heading, (24, 42))
        screen.blit(hint, (24, 100))
        pygame.display.flip()
        print(f"OK: SDL {pygame.display.get_driver()} display, text draw, and NumPy RGB round trip.", flush=True)

        if not args.headless:
            clock = pygame.time.Clock()
            deadline = pygame.time.get_ticks() + 20_000
            while pygame.time.get_ticks() < deadline:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT or (
                        event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                    ):
                        return 0
                clock.tick(30)
    except (pygame.error, RuntimeError) as error:
        print(f"Display or NumPy check failed: {error}", file=sys.stderr)
        return 1
    finally:
        pygame.quit()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
