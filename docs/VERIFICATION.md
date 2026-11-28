# What was verified

Verified on 28 November 2026. The kit contains planning documents and a runnable setup check.

| Check | Observed result |
| --- | --- |
| Clean Python environment | Standard CPython 3.12.4, Windows x64. Created a local virtual environment and installed the two pinned PyPI wheels using pip with `--only-binary=:all:`. |
| Dependency consistency | `python -m pip check` exited 0 with “No broken requirements found.” |
| Team pins | `python scripts/check_setup.py --headless` exited 0 with Pygame 2.6.1, SDL 2.28.4 and NumPy 2.5.5. Text drew successfully and the RGB pixels survived conversion to a NumPy array and back to a Pygame surface. |
| Older NumPy compatibility sample | The same check exited 0 with NumPy 1.26.4 loaded from a separate local target directory. The shared requirement remains 2.5.5. This checks the specific surface conversion on an older NumPy line. |
| Native desktop driver | Pygame opened a hidden SDL window, drew and flipped the surface, and reported the `windows` driver. |
| Other desktop platforms | PyPI wheel listings were checked for standard CPython 3.12 and 3.13 on Windows x64, macOS Intel and Apple Silicon, and compatible glibc Linux x64 and ARM64. Runtime checks on macOS, Linux, and Python 3.13 are for the team's machines. |
| Shared GitHub | The kit includes authentication, invite, clone and PR instructions. The integration lead records the real private repo URL, coordination issue and scaffold SHA in the team card. |

The organiser's broad NumPy instruction did not name an exact release. The tested team pin is a compatibility baseline. If the organiser supplies a specific version or target machine, repeat the check there before changing the shared requirements. Pure game rules use standard Python data types.

[Install and test](SETUP.md) · [Pygame 2.6.1 release files](https://pypi.org/project/pygame/2.6.1/#files) · [NumPy 2.5.5 release files](https://pypi.org/project/numpy/2.5.5/#files) · [NumPy 1.26.4 release files](https://pypi.org/project/numpy/1.26.4/#files)
