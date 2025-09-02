# Virtual Machine Implementation

A complete stack-based virtual machine implementation in Python with assembler, examples, and comprehensive test suite.

## Features

- **Stack-based architecture** - Simple and efficient execution model
- **Comprehensive instruction set** - Arithmetic, memory, control flow, and I/O operations
- **Function calls** - Support for recursive function calls with call stack
- **Memory management** - Configurable memory size with bounds checking
- **Assembler** - Simple assembly language for easier program writing
- **Error handling** - Robust error handling with descriptive messages
- **Extensive examples** - Multiple example programs demonstrating VM capabilities
- **Test suite** - Comprehensive unit tests for all components

## Architecture

### Core Components

1. **VirtualMachine** - Main VM class that executes programs
2. **Instruction** - Represents individual VM instructions
3. **OpCode** - Enumeration of all supported operations
4. **Assembler** - Converts assembly code to VM instructions

### Memory Model

- **Stack** - For temporary values and function parameters
- **Memory** - Array-based memory for persistent storage
- **Call Stack** - For function call management
- **Program Counter** - Tracks current instruction

## Instruction Set

### Stack Operations
- `PUSH <value>` - Push value onto stack
- `POP` - Remove top value from stack
- `DUP` - Duplicate top stack value
- `SWAP` - Swap top two stack values

### Arithmetic Operations
- `ADD` - Add top two values
- `SUB` - Subtract top value from second value
- `MUL` - Multiply top two values
- `DIV` - Divide second value by top value
- `MOD` - Modulo operation
- `NEG` - Negate top value

### Comparison Operations
- `EQ` - Equal (returns 1 if equal, 0 otherwise)
- `NE` - Not equal
- `LT` - Less than
- `LE` - Less than or equal
- `GT` - Greater than
- `GE` - Greater than or equal

### Logical Operations
- `AND` - Logical AND
- `OR` - Logical OR
- `NOT` - Logical NOT

### Memory Operations
- `LOAD` - Load value from memory address (address from stack)
- `STORE` - Store value to memory address (address and value from stack)

### Control Flow
- `JMP <label>` - Unconditional jump to label
- `JZ <label>` - Jump if top of stack is zero
- `JNZ <label>` - Jump if top of stack is not zero
- `CALL <label>` - Call function at label
- `RET` - Return from function
- `HALT` - Stop execution

### I/O Operations
- `READ` - Read integer from user input
- `WRITE` - Write top of stack to output (no newline)
- `WRITELN` - Write top of stack to output with newline

## Usage

### Basic Usage

```python
from virtual_machine import VirtualMachine, Instruction, OpCode

# Create VM instance
vm = VirtualMachine()

# Create a simple program: 5 + 3
program = [
    Instruction(OpCode.PUSH, 5),
    Instruction(OpCode.PUSH, 3),
    Instruction(OpCode.ADD),
    Instruction(OpCode.WRITELN),
    Instruction(OpCode.HALT)
]

# Load and run program
vm.load_program(program)
vm.run()
```

### Using the Assembler

```python
from assembler import Assembler

assembler = Assembler()

# Assembly source code
source = """
PUSH 5
PUSH 3
ADD
WRITELN
HALT
"""

# Assemble and run
instructions = assembler.assemble(source)
vm.load_program(instructions)
vm.run()
```

### Assembly Language Syntax

The assembler supports:

- **Instructions**: `OPCODE [operand]`
- **Labels**: `:label_name` (for jumps and calls)
- **Comments**: `# comment text`
- **Integers**: Direct numeric values
- **Labels**: `:label_name` for jumps and calls

Example assembly program:

```assembly
# Calculate factorial of 5
PUSH 5
CALL :factorial
WRITELN
HALT

:factorial
DUP
PUSH 1
EQ
JZ :not_one
PUSH 1
RET

:not_one
DUP
PUSH 1
SUB
CALL :factorial
MUL
RET
```

## Example Programs

### 1. Basic Arithmetic
```python
# (10 + 5) * 2 - 3 = 27
program = [
    Instruction(OpCode.PUSH, 10),
    Instruction(OpCode.PUSH, 5),
    Instruction(OpCode.ADD),
    Instruction(OpCode.PUSH, 2),
    Instruction(OpCode.MUL),
    Instruction(OpCode.PUSH, 3),
    Instruction(OpCode.SUB),
    Instruction(OpCode.WRITELN),
    Instruction(OpCode.HALT)
]
```

### 2. Factorial (Recursive)
```assembly
PUSH 5
CALL :factorial
WRITELN
HALT

:factorial
DUP
PUSH 1
EQ
JZ :not_one
PUSH 1
RET

:not_one
DUP
PUSH 1
SUB
CALL :factorial
MUL
RET
```

### 3. Fibonacci Numbers
```assembly
PUSH 10
CALL :fibonacci
WRITELN
HALT

:fibonacci
DUP
PUSH 1
LE
JZ :not_base
RET

:not_base
DUP
PUSH 1
SUB
CALL :fibonacci
SWAP
PUSH 2
SUB
CALL :fibonacci
ADD
RET
```

### 4. Memory Operations
```python
# Store and retrieve values from memory
program = [
    Instruction(OpCode.PUSH, 0),    # address
    Instruction(OpCode.PUSH, 42),   # value
    Instruction(OpCode.STORE),
    Instruction(OpCode.PUSH, 0),    # address
    Instruction(OpCode.LOAD),       # load value
    Instruction(OpCode.WRITELN),
    Instruction(OpCode.HALT)
]
```

## Running the Examples

### Run all examples:
```bash
python examples.py
```

### Run tests:
```bash
python test_vm.py
```

### Run individual components:
```bash
python virtual_machine.py  # Basic VM demo
python assembler.py        # Assembler demo
```

## Error Handling

The VM provides comprehensive error handling:

- **Stack underflow/overflow** - When stack operations exceed limits
- **Memory access violations** - When accessing invalid memory addresses
- **Division by zero** - When attempting division by zero
- **Invalid opcodes** - When encountering unknown instructions
- **Undefined labels** - When jumping to non-existent labels
- **Return without call** - When returning without a corresponding call

## Performance Considerations

- **Stack size limit**: 1000 elements (configurable)
- **Memory size**: 1024 words by default (configurable)
- **No optimization**: Direct interpretation for simplicity
- **Error checking**: Comprehensive bounds checking

## Extending the VM

### Adding New Instructions

1. Add opcode to `OpCode` enum
2. Add execution logic in `execute_instruction` method
3. Update assembler if needed
4. Add tests

### Example: Adding a new instruction

```python
# In OpCode enum
SQUARE = "SQUARE"

# In execute_instruction method
elif opcode == OpCode.SQUARE:
    if not self.stack:
        raise RuntimeError("Stack underflow")
    value = self.pop()
    self.push(value * value)
```

## File Structure

```
├── virtual_machine.py    # Core VM implementation
├── assembler.py          # Assembly language parser
├── examples.py           # Example programs and demos
├── test_vm.py           # Comprehensive test suite
└── VM_README.md         # This documentation
```

## License

This implementation is provided as educational material and can be freely used and modified.

## Contributing

Feel free to extend this VM with additional features:

- More sophisticated memory management
- Floating-point arithmetic
- String operations
- File I/O
- Debugging features
- Performance optimizations
- Additional instruction sets

## Future Enhancements

Potential improvements:

1. **Bytecode optimization** - Pre-process instructions for better performance
2. **Debugger** - Step-through debugging capabilities
3. **Standard library** - Common functions and utilities
4. **Compiler** - Higher-level language to VM bytecode
5. **Garbage collection** - Automatic memory management
6. **Multi-threading** - Concurrent execution support
7. **Networking** - Network I/O operations
8. **Graphics** - Simple graphics operations