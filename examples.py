#!/usr/bin/env python3
"""
Example programs and test cases for the virtual machine.
"""

from virtual_machine import VirtualMachine, Instruction, OpCode
from assembler import Assembler


def example_basic_arithmetic():
    """Example: Basic arithmetic operations."""
    print("=== Basic Arithmetic Example ===")
    
    vm = VirtualMachine()
    
    # Program: (10 + 5) * 2 - 3
    program = [
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.PUSH, 5),
        Instruction(OpCode.ADD),      # 15
        Instruction(OpCode.PUSH, 2),
        Instruction(OpCode.MUL),      # 30
        Instruction(OpCode.PUSH, 3),
        Instruction(OpCode.SUB),      # 27
        Instruction(OpCode.WRITELN),
        Instruction(OpCode.HALT)
    ]
    
    vm.load_program(program)
    vm.run()
    print(f"Expected: 27, Got: {vm.stack[0] if vm.stack else 'No result'}")


def example_factorial():
    """Example: Calculate factorial using recursion."""
    print("\n=== Factorial Example ===")
    
    assembler = Assembler()
    
    source_code = """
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
    """
    
    instructions = assembler.assemble(source_code)
    vm = VirtualMachine()
    vm.load_program(instructions, assembler.labels)
    vm.run()
    print(f"Expected: 120 (5!), Got: {vm.stack[0] if vm.stack else 'No result'}")


def example_fibonacci():
    """Example: Calculate Fibonacci numbers."""
    print("\n=== Fibonacci Example ===")
    
    assembler = Assembler()
    
    source_code = """
    # Calculate 10th Fibonacci number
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
    """
    
    instructions = assembler.assemble(source_code)
    vm = VirtualMachine()
    vm.load_program(instructions, assembler.labels)
    vm.run()
    print(f"Expected: 55 (10th Fibonacci), Got: {vm.stack[0] if vm.stack else 'No result'}")


def example_loop():
    """Example: Simple loop to count from 1 to 5."""
    print("\n=== Loop Example ===")
    
    assembler = Assembler()
    
    source_code = """
    # Count from 1 to 5
    PUSH 1
    
    :loop
    DUP
    WRITELN
    PUSH 1
    ADD
    DUP
    PUSH 6
    LT
    JNZ :loop
    
    POP
    HALT
    """
    
    instructions = assembler.assemble(source_code)
    vm = VirtualMachine()
    vm.load_program(instructions, assembler.labels)
    vm.run()
    print("Expected: 1, 2, 3, 4, 5")


def example_memory_operations():
    """Example: Memory operations."""
    print("\n=== Memory Operations Example ===")
    
    vm = VirtualMachine()
    
    # Program: Store values in memory and retrieve them
    program = [
        # Store 42 at memory address 0
        Instruction(OpCode.PUSH, 0),    # address
        Instruction(OpCode.PUSH, 42),   # value
        Instruction(OpCode.STORE),
        
        # Store 100 at memory address 1
        Instruction(OpCode.PUSH, 1),    # address
        Instruction(OpCode.PUSH, 100),  # value
        Instruction(OpCode.STORE),
        
        # Load from address 0 and print
        Instruction(OpCode.PUSH, 0),
        Instruction(OpCode.LOAD),
        Instruction(OpCode.WRITELN),
        
        # Load from address 1 and print
        Instruction(OpCode.PUSH, 1),
        Instruction(OpCode.LOAD),
        Instruction(OpCode.WRITELN),
        
        # Add the two values
        Instruction(OpCode.PUSH, 0),
        Instruction(OpCode.LOAD),
        Instruction(OpCode.PUSH, 1),
        Instruction(OpCode.LOAD),
        Instruction(OpCode.ADD),
        Instruction(OpCode.WRITELN),
        
        Instruction(OpCode.HALT)
    ]
    
    vm.load_program(program)
    vm.run()
    print("Expected: 42, 100, 142")


def example_comparison():
    """Example: Comparison operations."""
    print("\n=== Comparison Example ===")
    
    vm = VirtualMachine()
    
    # Program: Compare 10 and 5
    program = [
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.PUSH, 5),
        Instruction(OpCode.GT),         # 10 > 5 = 1
        Instruction(OpCode.WRITE),
        Instruction(OpCode.PUSH, 32),   # space
        Instruction(OpCode.WRITE),
        
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.PUSH, 5),
        Instruction(OpCode.LT),         # 10 < 5 = 0
        Instruction(OpCode.WRITE),
        Instruction(OpCode.PUSH, 32),   # space
        Instruction(OpCode.WRITE),
        
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.EQ),         # 10 == 10 = 1
        Instruction(OpCode.WRITELN),
        
        Instruction(OpCode.HALT)
    ]
    
    vm.load_program(program)
    vm.run()
    print("Expected: 1 0 1")


def example_stack_operations():
    """Example: Stack manipulation operations."""
    print("\n=== Stack Operations Example ===")
    
    vm = VirtualMachine()
    
    # Program: Demonstrate stack operations
    program = [
        Instruction(OpCode.PUSH, 1),
        Instruction(OpCode.PUSH, 2),
        Instruction(OpCode.PUSH, 3),
        Instruction(OpCode.DUP),        # Duplicate top (3)
        Instruction(OpCode.WRITELN),    # Print 3
        Instruction(OpCode.SWAP),       # Swap top two
        Instruction(OpCode.WRITELN),    # Print 2
        Instruction(OpCode.POP),        # Remove top
        Instruction(OpCode.WRITELN),    # Print 3
        Instruction(OpCode.HALT)
    ]
    
    vm.load_program(program)
    vm.run()
    print("Expected: 3, 2, 3")


def run_all_examples():
    """Run all example programs."""
    try:
        example_basic_arithmetic()
        example_factorial()
        example_fibonacci()
        example_loop()
        example_memory_operations()
        example_comparison()
        example_stack_operations()
        print("\n=== All examples completed successfully! ===")
    except Exception as e:
        print(f"Error running examples: {e}")


if __name__ == "__main__":
    run_all_examples()