// Minimal Turbo C++ <conio.h> shim so the old games build on macOS / Linux.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <time.h>
#include <termios.h>
#include <unistd.h>

static inline int getch() {
    struct termios oldt, newt;
    tcgetattr(STDIN_FILENO, &oldt);
    newt = oldt;
    newt.c_lflag &= ~(ICANON | ECHO);
    tcsetattr(STDIN_FILENO, TCSANOW, &newt);
    int c = getchar();
    tcsetattr(STDIN_FILENO, TCSANOW, &oldt);
    return c;
}
static inline void clrscr() { std::printf("\033[2J\033[H"); std::fflush(stdout); }
static inline void randomize() { std::srand((unsigned)time(NULL)); }
static inline int random(int n) { return std::rand() % n; }
static inline int strcmpi(const char *a, const char *b) { return strcasecmp(a, b); }
