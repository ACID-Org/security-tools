CC = gcc
CFLAGS ?= -Wall -Wextra -O2
SRC = src/port_scanner.c
BIN = src/port_scanner

.PHONY: build test clean

build: $(BIN)

$(BIN): $(SRC)
	$(CC) $(CFLAGS) $(SRC) -o $(BIN)

test: build
	sh tests/test_port_scanner.sh

clean:
	rm -f $(BIN) tests/port_scanner_asan
