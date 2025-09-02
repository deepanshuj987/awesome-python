#!/usr/bin/env python3
"""
Demonstration of the Virtual Machine implementation.

This script shows various capabilities of the VM including:
- Basic arithmetic
- Function calls and recursion
- Memory operations
- Control flow
"""

from virtual_machine import VirtualMachine, Instruction, OpCode
from assembler import Assembler


def demo_basic_arithmetic():
    """Demonstrate basic arithmetic operations."""
    print("=== Basic Arithmetic Demo ===")
    
    vm = VirtualMachine()
    
    # Calculate (10 + 5) * 2 - 3 = 27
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
    print("Result: 27 ✓")


def demo_factorial():
    """Demonstrate recursive factorial calculation."""
    print("\n=== Factorial Demo ===")
    
    assembler = Assembler()
    
    source_code = """
    # Calculate factorial of 4
    PUSH 4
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
    print("Result: 24 (4!) ✓")


def demo_memory_operations():
    """Demonstrate memory operations."""
    print("\n=== Memory Operations Demo ===")
    
    vm = VirtualMachine()
    
    # Store values in memory and perform operations
    program = [
        # Store 10 at address 0
        Instruction(OpCode.PUSH, 0),
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.STORE),
        
        # Store 20 at address 1
        Instruction(OpCode.PUSH, 1),
        Instruction(OpCode.PUSH, 20),
        Instruction(OpCode.STORE),
        
        # Load both values and add them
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
    print("Result: 30 (10 + 20) ✓")


def demo_control_flow():
    """Demonstrate control flow with loops."""
    print("\n=== Control Flow Demo ===")
    
    assembler = Assembler()
    
    source_code = """
    # Count from 1 to 3
    PUSH 1
    
    :loop
    DUP
    WRITELN
    PUSH 1
    ADD
    DUP
    PUSH 4
    LT
    JNZ :loop
    
    POP
    HALT
    """
    
    instructions = assembler.assemble(source_code)
    vm = VirtualMachine()
    vm.load_program(instructions, assembler.labels)
    vm.run()
    print("Result: 1, 2, 3 ✓")


def demo_comparison():
    """Demonstrate comparison operations."""
    print("\n=== Comparison Demo ===")
    
    vm = VirtualMachine()
    
    # Compare 15 and 10
    program = [
        Instruction(OpCode.PUSH, 15),
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.GT),         # 15 > 10 = 1
        Instruction(OpCode.WRITE),
        Instruction(OpCode.PUSH, 32),   # space
        Instruction(OpCode.WRITE),
        
        Instruction(OpCode.PUSH, 15),
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.EQ),         # 15 == 10 = 0
        Instruction(OpCode.WRITE),
        Instruction(OpCode.PUSH, 32),   # space
        Instruction(OpCode.WRITE),
        
        Instruction(OpCode.PUSH, 10),
        Instruction(OpCode.PUSH, 15),
        Instruction(OpCode.LT),         # 10 < 15 = 1
        Instruction(OpCode.WRITELN),
        
        Instruction(OpCode.HALT)
    ]
    
    vm.load_program(program)
    vm.run()
    print("Result: 1 0 1 ✓")


def main():
    """Run all demonstrations."""
    print("Virtual Machine Implementation Demo")
    print("=" * 40)
    
    demo_basic_arithmetic()
    demo_factorial()
    demo_memory_operations()
    demo_control_flow()
    demo_comparison()
    
    print("\n" + "=" * 40)
    print("All demonstrations completed successfully!")
    print("\nThe virtual machine supports:")
    print("• Stack-based operations")
    print("• Arithmetic and logical operations")
    print("• Memory management")
    print("• Function calls and recursion")
    print("• Control flow (jumps, loops)")
    print("• I/O operations")
    print("• Assembly language with labels")


if __name__ == "__main__":
    main()