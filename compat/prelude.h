// Force-included before every game (see Makefile) to paper over names that
// clash with, or were removed from, modern C/C++ standard libraries.
#pragma once
#include <cmath>
#include <cstdio>
#include <cstring>
#include <time.h>

// Snake uses a global called y1, which collides with the Bessel function y1() in <math.h>.
#define y1 food_y1

// gets() was removed in C++14; read one line with fgets() instead.
static inline char *compat_gets(char *s) {
    if (!std::fgets(s, 50, stdin)) return nullptr;
    s[std::strcspn(s, "\n")] = '\0';
    return s;
}
#define gets compat_gets

// Demo recordings only (demos/record.sh): pin the RNG seed so a scripted run
// plays out the same way every time.
#ifdef DEMO_SEED
#define time(x) ((time_t)DEMO_SEED)
#endif
