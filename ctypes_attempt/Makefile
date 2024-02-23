CC := gcc

LIB_FLAGS := -lpng
DEBUGGING_FLAGS := -Wall -Wextra -Wpedantic -Wunused -g -Og -fsanitize=undefined
CFLAGS := -std=c2x $(DEBUGGING_FLAGS) $(LIB_FLAGS)

SRC_DIR := png_processing
BIN_DIR := .

SHARED_OBJ := $(BIN_DIR)/lib_png_processing.so
MAIN_BIN := $(BIN_DIR)/main.out

SRC := $(shell find $(SRC_DIR) -name "*.c")
MAIN_SRC := main.c

.PHONY: all
all: $(SHARED_OBJ) $(MAIN_BIN)

$(SHARED_OBJ): $(SRC)
	$(CC) -fPIC -shared -o $@ $^ $(CFLAGS)

$(MAIN_BIN): CFLAGS += -fsanitize=address
$(MAIN_BIN): CFLAGS += -Wl,-rpath,'$$ORIGIN' # for dynamic linking
$(MAIN_BIN): $(MAIN_SRC) $(SHARED_OBJ)
	$(CC) -o $@ $^ $(CFLAGS)

.PHONY: clean
clean:
	@$(RM) $(SHARED_OBJ) $(MAIN_BIN)
