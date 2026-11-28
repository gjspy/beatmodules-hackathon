# Install Python, Pygame and NumPy

Plan on 10–15 minutes. You only need Git, standard 64-bit CPython, and a terminal. VS Code or your favourite editor is optional. The commands work from the extracted kit for tonight's check and from the Git clone for shared development.

## 1. Install Git

Check `git --version`. If you get a version, carry on. Otherwise use [official Git downloads](https://git-scm.com/install/) or your Linux distro's package manager. On Windows use Git for Windows and leave Git Credential Manager enabled if the installer offers it. On macOS the Command Line Tools also provide Git. Open a fresh terminal after installing.

## 2. Install Python and run the check

Use standard **CPython 3.12 x64** on a typical Windows PC. Standard **3.13** is an alternative. Use the latest available patch for the chosen series from a trusted installer, your distro, or an existing managed Python. On Apple Silicon choose the native Apple Silicon or universal macOS installer. There is no need to change a system Python used by other projects. [Python downloads](https://www.python.org/downloads/) · [Python virtual environments](https://docs.python.org/3.12/library/venv.html)

Before pasting commands, open a terminal **inside the folder containing `requirements.txt`**. In VS Code, open that folder and select **Terminal → New Terminal**.

### Windows · PowerShell

Run `py -3.12 --version`. If the version is missing, use the [official Windows downloads](https://www.python.org/downloads/windows/) and choose a 64-bit installer for 3.12 or 3.13, or use the official Python install manager. If the install manager is already installed, `py install 3.12` selects the 3.12 line. Open PowerShell again and check the version. On a 3.13 installation, substitute `py -3.13` in the first command.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe scripts\check_setup.py
```

If you installed CPython and `py` is unavailable, run `python --version`. If it shows 3.12 or 3.13, use `python -m venv .venv` instead. These commands run the environment directly, so you can keep your PowerShell execution policy as it is.

### macOS · Terminal

Run `python3.12 --version`. If missing, choose an installer for the 3.12 or 3.13 series from the [official macOS downloads](https://www.python.org/downloads/macos/). If you're using 3.13, substitute `python3.13` in the first command.

```sh
python3.12 -m venv .venv
./.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
./.venv/bin/python -m pip check
./.venv/bin/python scripts/check_setup.py
```

### Linux · Terminal

Use 64-bit CPython 3.12 or 3.13 and the matching `venv` package provided by your distro. Check `python3 --version`. On Ubuntu 24.04 the normal starting point is `sudo apt install git python3 python3-venv` if your machine allows package installs. For other distros use their equivalent. If `python3` reports another major/minor, use the explicit `python3.12` or `python3.13` executable installed alongside it.

```sh
python3 -m venv .venv
./.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
./.venv/bin/python -m pip check
./.venv/bin/python scripts/check_setup.py
```

### What success looks like

A window says **SIGNAL 2D setup passed**. The terminal prints your Python, Pygame and NumPy versions and confirms that Pygame can render text and convert RGB pixels to and from a NumPy array. Escape or the window close button finishes the check. The window also closes automatically after 20 seconds. The kit is ready for setup before the integration lead adds the game entry point.

On a machine without a desktop, add `--headless` to the last command for an SDL dummy display check. The release still needs a normal desktop-window check on a judging machine.

## 3. If something gets stuck

| Symptom | First check |
| --- | --- |
| `py` or `python3` command is missing | Open a fresh terminal after installing. On Windows check the launcher or the path printed by `Get-Command python`. |
| `requirements.txt` cannot be opened | Run the command from the folder containing this kit's `requirements.txt`. |
| `venv` or `ensurepip` is missing | On Linux install the distro's matching Python venv package. |
| No matching Pygame distribution | Check Python 3.12/3.13 and the OS/architecture. First verify it is standard CPython. The check uses wheels and avoids compiling SDL. Native Windows ARM64 needs a supported x64 interpreter under available emulation or a verified alternate machine. |
| `ModuleNotFoundError` | Run the same `.venv` Python that installed your dependencies. Recreate the environment if the clone moved or you changed Python series. |
| Desktop window fails in a VM or through SSH | Run the headless check for imports and the RGB conversion, then book a real desktop test. |

Package pins are the shared release baseline. PyPI shows common desktop wheels for both Python minors, including Windows x64, macOS Intel/Apple Silicon and compatible glibc Linux x64/ARM64. See [verified setup](VERIFICATION.md) for the platform actually run. [Pygame files](https://pypi.org/project/pygame/2.6.1/#files) · [NumPy files](https://pypi.org/project/numpy/2.5.5/#files)

Next, [join GitHub](GITHUB.md).
