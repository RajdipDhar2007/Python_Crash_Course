<div align="center">

<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/hero-still.webp"><img src="docs/art/hero.webp" width="100%" alt="Python Crash Course: a blue and yellow python winds round the letters in a library after dark while twenty numbered chapter books hop out of the shelf"></picture>

### Python Crash Course, 3rd Edition: code and exercise solutions

![Python](https://img.shields.io/badge/Python-3.10%2B%20(3.13%20recommended)-3776AB?logo=python&logoColor=white)
![pygame](https://img.shields.io/badge/pygame-2.6%2B-green)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?logo=plotly&logoColor=white)
![Chapters](https://img.shields.io/badge/chapters-20-orange)
![Python files](https://img.shields.io/badge/.py%20files-1%2C115-blue)

</div>

The complete code for **[Python Crash Course, 3rd Edition](https://nostarch.com/python-crash-course-3rd-edition)** by **Eric Matthes** (No Starch Press), organized into one folder per chapter. Each chapter includes the book's example programs and the solutions to its **Try It Yourself** exercises.

One `requirements.txt` installs every package for the whole book with a single command.

> [!NOTE]
> All book code, exercise solutions, data files, images, and cheat sheets come from the author's official resources repository, **[ehmatthes/pcc_3e](https://github.com/ehmatthes/pcc_3e)**, and are unchanged. This repository only reorganizes them by chapter and adds setup tooling and documentation. All rights to the book and its code belong to Eric Matthes and No Starch Press.

<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/show-still.webp"><img src="docs/art/show.webp" width="100%" alt="A monitor in the library plays the real Alien Invasion game from chapter 14, beside a framed random walk from chapter 15"></picture>

## 📑 Table of Contents

- [Quick Start](#-quick-start)
- [Chapters](#-chapters)
- [Repository Structure](#-repository-structure)
- [Requirements](#-requirements)
- [Running Programs](#-running-programs)
- [Programs That Fail on Purpose](#-programs-that-fail-on-purpose)
- [Troubleshooting](#-troubleshooting)
- [Credits](#-credits)

<a name="-quick-start"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-start-still.webp"><img src="docs/art/title-start.webp" width="100%" alt="Quick start"></picture>

```bash
git clone https://github.com/RajdipDhar2007/Python_Crash_Course.git
cd Python_Crash_Course
```

**Windows** (the `py` launcher lets you choose the Python version):

```bat
py -3.13 -m pip install -r requirements.txt
py -3.13 check_setup.py
```

You can also double-click **`install_requirements.bat`** to do both steps.

**macOS / Linux:**

```bash
python3.13 -m pip install -r requirements.txt
python3.13 check_setup.py
```

Run your first program:

```bat
cd Chapter_01_Getting_Started
py -3.13 hello_world.py
```

<a name="-chapters"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-chapters-still.webp"><img src="docs/art/title-chapters.webp" width="100%" alt="20 chapters: Chapters"></picture>

| # | Chapter | Topics | Solutions |
|:-:|---|---|:-:|
| | **Part I — Basics** | | |
| 1 | [Getting Started](Chapter_01_Getting_Started/) | Installing Python, first program | — |
| 2 | [Variables and Simple Data Types](Chapter_02_Variables_and_Simple_Data_Types/) | Strings, numbers, comments | [✅](Chapter_02_Variables_and_Simple_Data_Types/Try_It_Yourself/) |
| 3 | [Introducing Lists](Chapter_03_Introducing_Lists/) | Lists, indexing, sorting | [✅](Chapter_03_Introducing_Lists/Try_It_Yourself/) |
| 4 | [Working with Lists](Chapter_04_Working_with_Lists/) | Loops, slices, tuples | [✅](Chapter_04_Working_with_Lists/Try_It_Yourself/) |
| 5 | [if Statements](Chapter_05_if_Statements/) | Conditional tests, `if`/`elif`/`else` | [✅](Chapter_05_if_Statements/Try_It_Yourself/) |
| 6 | [Dictionaries](Chapter_06_Dictionaries/) | Key-value pairs, nesting | [✅](Chapter_06_Dictionaries/Try_It_Yourself/) |
| 7 | [User Input and while Loops](Chapter_07_User_Input_and_while_Loops/) | `input()`, `while`, flags | [✅](Chapter_07_User_Input_and_while_Loops/Try_It_Yourself/) |
| 8 | [Functions](Chapter_08_Functions/) | Arguments, return values, modules | [✅](Chapter_08_Functions/Try_It_Yourself/) |
| 9 | [Classes](Chapter_09_Classes/) | OOP, inheritance, importing classes | [✅](Chapter_09_Classes/Try_It_Yourself/) |
| 10 | [Files and Exceptions](Chapter_10_Files_and_Exceptions/) | `pathlib`, exceptions, JSON | [✅](Chapter_10_Files_and_Exceptions/Try_It_Yourself/) |
| 11 | [Testing Your Code](Chapter_11_Testing_Your_Code/) | `pytest`, fixtures | [✅](Chapter_11_Testing_Your_Code/Try_It_Yourself/) |
| | **Part II — Projects** | | |
| 12 | [A Ship That Fires Bullets](Chapter_12_A_Ship_That_Fires_Bullets/) | 🎮 Alien Invasion with pygame | [✅](Chapter_12_A_Ship_That_Fires_Bullets/Try_It_Yourself/) |
| 13 | [Aliens!](Chapter_13_Aliens/) | 🎮 Alien fleet, collisions | [✅](Chapter_13_Aliens/Try_It_Yourself/) |
| 14 | [Scoring](Chapter_14_Scoring/) | 🎮 Play button, levels, scoreboard | [✅](Chapter_14_Scoring/Try_It_Yourself/) |
| 15 | [Generating Data](Chapter_15_Generating_Data/) | 📊 Matplotlib, random walks, Plotly dice | [✅](Chapter_15_Generating_Data/Try_It_Yourself/) |
| 16 | [Downloading Data](Chapter_16_Downloading_Data/) | 📊 CSV weather data, GeoJSON earthquake maps | [✅](Chapter_16_Downloading_Data/Try_It_Yourself/) |
| 17 | [Working with APIs](Chapter_17_Working_with_APIs/) | 📊 GitHub and Hacker News APIs | [✅](Chapter_17_Working_with_APIs/Try_It_Yourself/) |
| 18 | [Getting Started with Django](Chapter_18_Getting_Started_with_Django/) | 🌐 Learning Log: models, views, templates | [✅](Chapter_18_Getting_Started_with_Django/Try_It_Yourself/) |
| 19 | [User Accounts](Chapter_19_User_Accounts/) | 🌐 Forms, authentication, data ownership | [✅](Chapter_19_User_Accounts/Try_It_Yourself/) |
| 20 | [Styling and Deploying an App](Chapter_20_Styling_and_Deploying_an_App/) | 🌐 Bootstrap styling, deployment | [✅](Chapter_20_Styling_and_Deploying_an_App/Try_It_Yourself/) |

> Chapter 1's exercises (exploring python.org, deliberate typos, and listing project ideas) don't produce saved programs, so that chapter has no solution files.

<a name="-repository-structure"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-structure-still.webp"><img src="docs/art/title-structure.webp" width="100%" alt="Structure: Repository Structure"></picture>

```text
Python_Crash_Course/
├── Chapter_01_Getting_Started/
├── Chapter_02_Variables_and_Simple_Data_Types/
│   ├── hello_world.py            ← book programs (book's filenames)
│   ├── ...
│   └── Try_It_Yourself/          ← exercise solutions
├── ...
├── Chapter_20_Styling_and_Deploying_an_App/
├── Extras/
│   ├── cheat_sheets/             ← Beginner's Python Cheat Sheets (PDF)
│   ├── online_resources_site/    ← source of the author's resources website
│   └── ORIGINAL_REPO_README.md
├── requirements.txt              ← every third-party package, one install
├── install_requirements.bat      ← Windows one-click installer (Python 3.13)
├── check_setup.py                ← verifies Python version + packages
└── README.md
```

Inside each chapter:

| Item | Contents |
|---|---|
| `*.py` | The final version of each program in the chapter |
| `partial_programs/` | Intermediate versions as a program is built step by step (numbered in order) |
| Section folders (e.g. `rolling_dice/`, `shooting_bullets/`) | Programs grouped by book section. For Alien Invasion and Learning Log, each folder is a **complete, runnable snapshot** of the project at that stage. |
| `Try_It_Yourself/` | Exercise solutions. Multi-file solutions have their own folders, e.g. `ex_14_5_high_score/`. |

<a name="-requirements"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-needs-still.webp"><img src="docs/art/title-needs.webp" width="100%" alt="Imports: Requirements"></picture>

- **Python 3.10+**, with **3.13 recommended**
- Third-party packages, all listed in [`requirements.txt`](requirements.txt):

| Package | Used in |
|---|---|
| `pygame` | Ch. 12–14: Alien Invasion |
| `matplotlib` | Ch. 15–16: plots and charts |
| `plotly`, `pandas` | Ch. 15–17: interactive charts and maps |
| `requests` | Ch. 17: API calls |
| `pytest` | Ch. 11: testing |
| `Django`, `django-bootstrap5`, `platformshconfig` | Ch. 18–20: Learning Log web app |

Everything else the code uses (`pathlib`, `json`, `csv`, `random`, `datetime`, ...) is part of the Python standard library.

### Multiple Python versions installed?

Always name the version, so packages are installed into the Python you'll run them with:

```bat
py --list                                   :: see installed versions
py -3.13 -m pip install -r requirements.txt :: install everything
py -3.13 -m pip install pygame              :: install one package
py -3.13 some_program.py                    :: run with the same version
```

Packages installed for 3.13 aren't available to 3.12, and vice versa.

<details>
<summary><b>Optional: use a virtual environment</b></summary>

```bat
py -3.13 -m venv pcc_env
pcc_env\Scripts\activate
python -m pip install -r requirements.txt
```

On macOS/Linux, use `python3.13 -m venv pcc_env` and `source pcc_env/bin/activate`. Inside an activated environment, plain `python` means that environment's Python.

</details>

<a name="-running-programs"></a><a name="️-running-programs"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-run-still.webp"><img src="docs/art/title-run.webp" width="100%" alt="Run it: Running Programs"></picture>

> [!IMPORTANT]
> **Always `cd` into a program's folder before running it.** Many programs load files (CSV/JSON data, `images/ship.bmp`, text files) using paths relative to the current folder. Running them from another folder causes `FileNotFoundError`.

**Basic programs**

```bat
cd Chapter_06_Dictionaries
py -3.13 alien.py
```

**Alien Invasion (Ch. 12–14)** — press **Q** to quit

```bat
cd Chapter_14_Scoring\leveling_up
py -3.13 alien_invasion.py
```

**Tests (Ch. 11)**

```bat
cd Chapter_11_Testing_Your_Code
py -3.13 -m pytest
```

**Data visualization (Ch. 15–17)**

Matplotlib opens a plot window. Plotly opens charts in your browser. Chapter 17 needs an internet connection.

**Django projects (Ch. 18–20)**

Every folder with a `manage.py` is its own project. Databases aren't committed, so create one on first run:

```bat
cd Chapter_19_User_Accounts\allowing_users_to_own_their_data
py -3.13 manage.py migrate
py -3.13 manage.py createsuperuser
py -3.13 manage.py runserver
```

Then visit <http://localhost:8000/>. The admin site is at `/admin/`.

> The `requirements.txt` files *inside* the Chapter 20 deployment folders are the author's pinned versions for deploying to Platform.sh. Use the root `requirements.txt` for local work.

<a name="-programs-that-fail-on-purpose"></a><a name="️-programs-that-fail-on-purpose"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-fail-still.webp"><img src="docs/art/title-fail.webp" width="100%" alt="Meant to fail: Programs That Fail on Purpose"></picture>

The book sometimes shows broken code to explain error messages. These files are **meant** to fail:

| File | Demonstrates |
|---|---|
| `Chapter_03…/partial_programs/motorcycles_11_index_error.py` | `IndexError` |
| `Chapter_04…/partial_programs/dimensions_1_error_change_value.py` | Tuples are immutable (`TypeError`) |
| `Chapter_04…/partial_programs/hello_world_0_errors_indenting_unnecessarily.py` | `IndentationError` |
| `Chapter_04…/partial_programs/magicians_4_errors_forgetting_to_indent.py` | `IndentationError` |
| `Chapter_04…/partial_programs/magicians_7_errors_forgetting_colon.py` | `SyntaxError` |
| `Chapter_06…/partial_programs/alien_no_points_0_first_version.py` | `KeyError` |
| `Chapter_07…/partial_programs/counting_2_infinite_loop.py` | Infinite loop (stop with **Ctrl+C**) |
| `Chapter_08…/partial_programs/greeter_2_infinite_loop.py` | Loop with no exit (stop with **Ctrl+C**) |
| `Chapter_10…/partial_programs/exceptions/division_calculator_0_first_version.py` | `ZeroDivisionError` |
| `Chapter_16…/the_csv_file_format/partial_programs/death_valley_highs_lows_1_no_try_catch.py` | Crash on missing data |

<a name="-troubleshooting"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-help-still.webp"><img src="docs/art/title-help.webp" width="100%" alt="Debug: Troubleshooting"></picture>

| Problem | Fix |
|---|---|
| `'py' is not recognized` | Install Python from [python.org](https://www.python.org/downloads/) with the Python launcher enabled. On macOS/Linux, use `python3.13`. |
| `Python 3.13 not found` | Run `py --list` and use an installed version (e.g. `py -3.12`) in **every** command. |
| `'pip' is not recognized` | Use `py -3.13 -m pip ...` instead of `pip`. |
| `ModuleNotFoundError: No module named 'pygame'` | The package is installed in a different Python. Reinstall with `py -3.13 -m pip install -r requirements.txt`, then run the program with `py -3.13` too. |
| pygame won't install | Your Python may be newer than pygame's published wheels. Use 3.13, or try `pygame-ce`. |
| `FileNotFoundError` | `cd` into the program's own folder first. |
| `ModuleNotFoundError: No module named 'ship'` / `'settings'` / `'car'` | These are the book's local modules. Run the program from its own folder. |
| Django: `no such table` | Run `py -3.13 manage.py migrate` in that project folder. |
| Program seems frozen | It's probably waiting for keyboard input. Type a response, or `quit`/`q` where supported. |

<a name="-verification"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-checks-still.webp"><img src="docs/art/title-checks.webp" width="100%" alt="Verified: Verification"></picture>

- 1,115 `.py` files, matching the official repository with nothing missing or renamed
- Every file syntax-checked. The only failures are the intentional error examples above.
- Standard-library and matplotlib programs executed successfully
- All local imports and referenced data/image files confirmed present

<a name="-credits"></a>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/title-credits-still.webp"><img src="docs/art/title-credits.webp" width="100%" alt="Credits"></picture>

- **Book & code:** [*Python Crash Course, 3rd Edition*](https://nostarch.com/python-crash-course-3rd-edition) by **Eric Matthes**, published by **No Starch Press**
- **Official resources:** [github.com/ehmatthes/pcc_3e](https://github.com/ehmatthes/pcc_3e) · [ehmatthes.github.io/pcc_3e](https://ehmatthes.github.io/pcc_3e/)
- **Stuck on an exercise?** The author's annotated [solutions page](https://ehmatthes.github.io/pcc_3e/solutions/) explains the reasoning behind each solution.

If this helps you learn Python, consider buying the book to support the author.

## 👤 Maintainer

This repository was organized by **Rajdip Dhar** as a study resource. The organization and tooling are his; the book code and solutions are not.

- 📧 Email: [rajdipdharofficial@gmail.com](mailto:rajdipdharofficial@gmail.com)
- 🐙 GitHub: [@RajdipDhar2007](https://github.com/RajdipDhar2007)

<div align="center">

<a href="https://github.com/RajdipDhar2007/Python_Crash_Course/stargazers"><picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/foot-still.webp"><img src="docs/art/foot.webp" width="100%" alt="print(star): the letters of a print statement with a gold star between the brackets"></picture></a>

<sub>The films on this page are 3D scenes built and path traced in Blender for this README. The monitor plays the repository's own programs: the Alien Invasion game from chapter 14 and the random walk from chapter 15. Models and textures from <a href="https://polyhaven.com">Poly Haven</a> (CC0).</sub>

</div>
