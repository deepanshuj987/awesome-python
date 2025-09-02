#!/usr/bin/env python3
"""
A simple stack-based virtual machine implementation in Python.

This VM supports:
- Stack-based operations
- Arithmetic operations (add, sub, mul, div)
- Memory operations (load, store)
- Control flow (jump, conditional jump)
- Function calls and returns
- Basic I/O operations
"""

import sys
from typing import List, Dict, Any, Optional, Union
from enum import Enum


class OpCode(Enum):
    """Virtual machine instruction opcodes."""
    # Stack operations
    PUSH = "PUSH"
    POP = "POP"
    DUP = "DUP"
    SWAP = "SWAP"
    
    # Arithmetic operations
    ADD = "ADD"
    SUB = "SUB"
    MUL = "MUL"
    DIV = "DIV"
    MOD = "MOD"
    NEG = "NEG"
    
    # Comparison operations
    EQ = "EQ"
    NE = "NE"
    LT = "LT"
    LE = "LE"
    GT = "GT"
    GE = "GE"
    
    # Logical operations
    AND = "AND"
    OR = "OR"
    NOT = "NOT"
    
    # Memory operations
    LOAD = "LOAD"
    STORE = "STORE"
    
    # Control flow
    JMP = "JMP"
    JZ = "JZ"      # Jump if zero
    JNZ = "JNZ"    # Jump if not zero
    CALL = "CALL"
    RET = "RET"
    HALT = "HALT"
    
    # I/O operations
    READ = "READ"
    WRITE = "WRITE"
    WRITELN = "WRITELN"


class Instruction:
    """Represents a single VM instruction."""
    
    def __init__(self, opcode: OpCode, operand: Optional[Union[int, str]] = None):
        self.opcode = opcode
        self.operand = operand
    
    def __repr__(self):
        if self.operand is not None:
            return f"{self.opcode.value} {self.operand}"
        return self.opcode.value


class VirtualMachine:
    """A stack-based virtual machine."""
    
    def __init__(self, memory_size: int = 1024):
        self.memory_size = memory_size
        self.memory = [0] * memory_size
        self.stack = []
        self.call_stack = []  # For function calls
        self.pc = 0  # Program counter
        self.running = False
        self.instructions = []
        self.labels = {}  # Label to instruction index mapping
        self.variables = {}  # Variable storage
        
    def load_program(self, instructions: List[Instruction], labels: Optional[Dict[str, int]] = None):
        """Load a program into the VM."""
        self.instructions = instructions
        self.pc = 0
        self.running = True
        self.stack.clear()
        self.call_stack.clear()
        self.memory = [0] * self.memory_size
        
        # Use provided labels or build empty label table
        self.labels = labels or {}
    
    def push(self, value: int):
        """Push a value onto the stack."""
        if len(self.stack) >= 1000:  # Stack overflow protection
            raise RuntimeError("Stack overflow")
        self.stack.append(value)
    
    def pop(self) -> int:
        """Pop a value from the stack."""
        if not self.stack:
            raise RuntimeError("Stack underflow")
        return self.stack.pop()
    
    def peek(self) -> int:
        """Peek at the top of the stack without popping."""
        if not self.stack:
            raise RuntimeError("Stack underflow")
        return self.stack[-1]
    
    def execute_instruction(self, instruction: Instruction):
        """Execute a single instruction."""
        opcode = instruction.opcode
        operand = instruction.operand
        
        if opcode == OpCode.PUSH:
            self.push(operand)
            
        elif opcode == OpCode.POP:
            self.pop()
            
        elif opcode == OpCode.DUP:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            self.push(self.stack[-1])
            
        elif opcode == OpCode.SWAP:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            self.stack[-1], self.stack[-2] = self.stack[-2], self.stack[-1]
            
        elif opcode == OpCode.ADD:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(a + b)
            
        elif opcode == OpCode.SUB:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(a - b)
            
        elif opcode == OpCode.MUL:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(a * b)
            
        elif opcode == OpCode.DIV:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            if b == 0:
                raise RuntimeError("Division by zero")
            self.push(a // b)
            
        elif opcode == OpCode.MOD:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            if b == 0:
                raise RuntimeError("Division by zero")
            self.push(a % b)
            
        elif opcode == OpCode.NEG:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            self.push(-self.pop())
            
        elif opcode == OpCode.EQ:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a == b else 0)
            
        elif opcode == OpCode.NE:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a != b else 0)
            
        elif opcode == OpCode.LT:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a < b else 0)
            
        elif opcode == OpCode.LE:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a <= b else 0)
            
        elif opcode == OpCode.GT:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a > b else 0)
            
        elif opcode == OpCode.GE:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a >= b else 0)
            
        elif opcode == OpCode.AND:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a and b else 0)
            
        elif opcode == OpCode.OR:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            b = self.pop()
            a = self.pop()
            self.push(1 if a or b else 0)
            
        elif opcode == OpCode.NOT:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            self.push(0 if self.pop() else 1)
            
        elif opcode == OpCode.LOAD:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            addr = self.pop()
            if addr < 0 or addr >= self.memory_size:
                raise RuntimeError(f"Memory access violation: {addr}")
            self.push(self.memory[addr])
            
        elif opcode == OpCode.STORE:
            if len(self.stack) < 2:
                raise RuntimeError("Stack underflow")
            value = self.pop()
            addr = self.pop()
            if addr < 0 or addr >= self.memory_size:
                raise RuntimeError(f"Memory access violation: {addr}")
            self.memory[addr] = value
            
        elif opcode == OpCode.JMP:
            if operand in self.labels:
                self.pc = self.labels[operand]
            else:
                raise RuntimeError(f"Undefined label: {operand}")
                
        elif opcode == OpCode.JZ:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            if self.pop() == 0:
                if operand in self.labels:
                    self.pc = self.labels[operand]
                else:
                    raise RuntimeError(f"Undefined label: {operand}")
                    
        elif opcode == OpCode.JNZ:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            if self.pop() != 0:
                if operand in self.labels:
                    self.pc = self.labels[operand]
                else:
                    raise RuntimeError(f"Undefined label: {operand}")
                    
        elif opcode == OpCode.CALL:
            self.call_stack.append(self.pc + 1)  # Push next instruction address
            if operand in self.labels:
                self.pc = self.labels[operand]
            else:
                raise RuntimeError(f"Undefined label: {operand}")
                
        elif opcode == OpCode.RET:
            if not self.call_stack:
                raise RuntimeError("Return without call")
            self.pc = self.call_stack.pop()
            
        elif opcode == OpCode.HALT:
            self.running = False
            
        elif opcode == OpCode.READ:
            try:
                value = int(input("Enter a number: "))
                self.push(value)
            except ValueError:
                raise RuntimeError("Invalid input")
                
        elif opcode == OpCode.WRITE:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            print(self.pop(), end="")
            
        elif opcode == OpCode.WRITELN:
            if not self.stack:
                raise RuntimeError("Stack underflow")
            print(self.pop())
            
        else:
            raise RuntimeError(f"Unknown opcode: {opcode}")
    
    def run(self):
        """Run the loaded program."""
        if not self.instructions:
            raise RuntimeError("No program loaded")
        
        self.running = True
        self.pc = 0
        
        while self.running and self.pc < len(self.instructions):
            instruction = self.instructions[self.pc]
            old_pc = self.pc
            self.execute_instruction(instruction)
            # Only increment PC if it wasn't changed by the instruction
            if self.pc == old_pc:
                self.pc += 1
    
    def get_state(self) -> Dict[str, Any]:
        """Get the current state of the VM."""
        return {
            'pc': self.pc,
            'stack': self.stack.copy(),
            'memory': self.memory.copy(),
            'running': self.running,
            'call_stack': self.call_stack.copy()
        }
    
    def print_state(self):
        """Print the current state of the VM."""
        print(f"PC: {self.pc}")
        print(f"Stack: {self.stack}")
        print(f"Memory: {self.memory[:20]}...")  # Show first 20 memory locations
        print(f"Running: {self.running}")
        print(f"Call Stack: {self.call_stack}")


def main():
    """Example usage of the virtual machine."""
    vm = VirtualMachine()
    
    # Example program: calculate 5 + 3
    program = [
        Instruction(OpCode.PUSH, 5),
        Instruction(OpCode.PUSH, 3),
        Instruction(OpCode.ADD),
        Instruction(OpCode.WRITELN),
        Instruction(OpCode.HALT)
    ]
    
    print("Running program: 5 + 3")
    vm.load_program(program)
    vm.run()
    
    print("\nVM State after execution:")
    vm.print_state()


if __name__ == "__main__":
    main()