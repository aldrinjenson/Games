# Builds the C++ games on macOS / Linux using the Turbo C++ shims in compat/.
# Run with:  make  &&  PATH="$PWD/compat/bin:$PATH" ./build/<game>
CXX      ?= c++
CXXFLAGS ?= -w -std=c++11 -Icompat -include compat/prelude.h -ftrivial-auto-var-init=zero
BIN       = build

all: $(BIN)/tic-tac-toe $(BIN)/day-from-date $(BIN)/snake $(BIN)/bingo $(BIN)/3in1

$(BIN):
	mkdir -p $(BIN)

$(BIN)/tic-tac-toe: Tic-Tac-Toe/XO.cpp | $(BIN)
	$(CXX) $(CXXFLAGS) -x c++ $< -o $@
$(BIN)/day-from-date: DayFromDateCalculator/DayFromDateCalculator.c++ | $(BIN)
	$(CXX) $(CXXFLAGS) -x c++ $< -o $@
$(BIN)/snake: Snake-O-Mania/Snake.c++ | $(BIN)
	$(CXX) $(CXXFLAGS) -x c++ $< -o $@
$(BIN)/bingo: Bingo/Bingo.cpp | $(BIN)
	$(CXX) $(CXXFLAGS) -x c++ $< -o $@
$(BIN)/3in1: 3in1Game.c++ | $(BIN)
	$(CXX) $(CXXFLAGS) -x c++ $< -o $@

clean:
	rm -rf $(BIN)

.PHONY: all clean
