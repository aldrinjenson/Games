# Games

Small games and programs I wrote in my early years, before I joined college. Most are terminal games in old-school Turbo C++ (`conio.h`, `clrscr()`, `randomize()` and all), plus a Space Invaders clone in Pygame and an analog clock in plain JavaScript.

The code is left the way I wrote it back then. A thin compatibility layer in [`compat/`](compat) lets the C++ games build on a modern Mac or Linux machine without rewriting them.

| Game | Language | Folder |
| --- | --- | --- |
| [Space Invaders](#space-invaders) | Python, Pygame | [`Space_Invaders/`](Space_Invaders) |
| [Snake-O-Mania](#snake-o-mania) | C++ | [`Snake-O-Mania/`](Snake-O-Mania) |
| [Bingo vs. Computer](#bingo-vs-computer) | Turbo C++ | [`Bingo/`](Bingo) |
| [3-in-1 Game](#3-in-1-game) | Turbo C++ | [`3in1Game.c++`](3in1Game.c++) |
| [Tic-Tac-Toe](#tic-tac-toe) | C++ | [`Tic-Tac-Toe/`](Tic-Tac-Toe) |
| [Day From Date Calculator](#day-from-date-calculator) | C++ | [`DayFromDateCalculator/`](DayFromDateCalculator) |
| [JS Clock](#js-clock) | HTML, CSS, JavaScript | [`JS-Clock/`](JS-Clock) |

## Space Invaders

![Space Invaders demo](demos/space-invaders.gif)

A Pygame take on the arcade classic. Move with **←** / **→** and fire with **Space**. Each hit is worth 5 points, and invaders drop a row every time they reach the edge of the screen. The game ends when one of them reaches your ship. Background music loops while you play.

```sh
cd Space_Invaders
pip install pygame
python Space_Invaders.py
```

(In the demo the ship is flown by a small autopilot script, so the aim is better than mine.)

## Snake-O-Mania

![Snake-O-Mania demo](demos/snake.gif)

Snake in the terminal. Steer with the number pad: **8** up, **2** down, **4** left, **6** right. Eat the `o` to grow. Hitting the wall or your own tail ends the game, and `#` quits.

```sh
make && ./build/snake
```

## Bingo vs. Computer

![Bingo demo](demos/bingo.gif)

You and the computer each get a 5×5 board with the numbers 1–25, either typed in or auto-generated. You take turns calling numbers and every called number is struck off both boards. Each completed row, column or diagonal earns a letter of **B-I-N-G-O**, and the first to spell the whole word wins. `Bingo.cpp` also includes the two-player Tic Tac Toe from the 3-in-1 game.

```sh
make && PATH="$PWD/compat/bin:$PATH" ./build/bingo
```

## 3-in-1 Game

![3-in-1 demo](demos/3in1.gif)

One menu with three games: **Bingo**, **Tic Tac Toe** (laid out like a number pad, so `7 8 9` is the top row) and a **Quiz**. The quiz reads its questions from a `question.txt` file, which isn't in this repo, so it only prints *File not found!* for now.

```sh
make && PATH="$PWD/compat/bin:$PATH" ./build/3in1
```

## Tic-Tac-Toe

![Tic-Tac-Toe demo](demos/tic-tac-toe.gif)

Two-player Tic-Tac-Toe written as one `main()` with nine `char` variables, a `switch` per move and a `goto` for "play again". Cells are numbered like a number pad, with 1–3 on the bottom row.

```sh
make && ./build/tic-tac-toe
```

## Day From Date Calculator

![Day From Date Calculator demo](demos/day-from-date.gif)

Type a date between 1700 and 2300 and it tells you the weekday. Instead of using a date library, it works the answer out by hand with century, year and month codes and a leap-year correction, the same mental-math method you'd use on paper.

```sh
make && ./build/day-from-date
```

## JS Clock

![JS Clock demo](demos/js-clock.gif)

An analog clock built with HTML, CSS and vanilla JavaScript. The 60 tick marks and 12 numerals are generated with JS and positioned with CSS rotations, and the hands are rotated once a second.

Open [`JS-Clock/index.html`](JS-Clock/index.html) in a browser.

## Building the C++ games

```sh
make            # builds everything into build/
```

The original C++ targets Turbo C++, so it uses headers and functions that modern compilers don't ship. The [`compat/`](compat) folder fills those gaps without changing the game code:

- `conio.h` provides `getch()` (via `termios`), `clrscr()`, `randomize()`, `random(n)` and `strcmpi()`.
- `iostream.h`, `fstream.h` and `process.h` wrap the standard headers.
- `prelude.h` is force-included by the Makefile. It works around a `y1` name clash with `<math.h>` and stands in for `gets()`, which C++14 removed.
- `bin/cls` lets `system("cls")` clear the screen on macOS and Linux. That's why the commands above add `compat/bin` to `PATH`.

## Re-recording the demos

All the GIFs in [`demos/`](demos) are generated from scripts, so they can be re-recorded:

```sh
brew install vhs ffmpeg uv    # plus Google Chrome for the clock
./demos/record.sh
```

- The terminal games are typed by [VHS](https://github.com/charmbracelet/vhs) from the scripts in [`demos/tapes/`](demos/tapes). Snake, Bingo and 3-in-1 are built with a fixed random seed (`-DDEMO_SEED`) so each scripted run plays out the same way.
- Space Invaders runs headless through [`record_space_invaders.py`](demos/record_space_invaders.py), which plays it with a small autopilot and saves the frames.
- The clock is screenshotted in headless Chrome by [`record_js_clock.py`](demos/record_js_clock.py).
