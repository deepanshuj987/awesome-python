#!/usr/bin/env python3
"""
Simple assembler for the virtual machine.

This assembler converts assembly-like code into VM instructions.
"""

import re
from typing import List, Dict, Tuple, Optional
from virtual_machine import Instruction, OpCode


class Assembler:
    """Simple assembler for the virtual machine."""
    
    def __init__(self):
        self.instructions = []
        self.labels = {}
        self.variables = {}
        
    def parse_line(self, line: str) -> Tuple[Optional[str], Optional[Instruction]]:
        """Parse a single line of assembly code."""
        line = line.strip()
        
        # Skip empty lines and comments
        if not line or line.startswith('#'):
            return None, None
        
        # Remove inline comments
        if '#' in line:
            line = line[:line.index('#')].strip()
        
        # Check for label definition
        label = None
        if line.startswith(':'):
            # This is a label definition line
            return line, None
        elif ':' in line and not any(op in line for op in ['CALL', 'JMP', 'JZ', 'JNZ']):
            # Only treat as label definition if it's not an instruction with label operand
            parts = line.split(':', 1)
            label = parts[0].strip()
            line = parts[1].strip()
            
            if not line:  # Label only line
                return label, None
        
        # Parse instruction
        parts = line.split()
        if not parts:
            return label, None
            
        opcode_str = parts[0].upper()
        operand = None
        
        if len(parts) > 1:
            operand_str = ' '.join(parts[1:])
            
            # Check if it's a label reference first
            if operand_str.startswith(':'):
                operand = operand_str
            else:
                # Try to parse as integer
                try:
                    operand = int(operand_str)
                except ValueError:
                    # Treat as string literal
                    operand = operand_str
        
        # Map opcode string to OpCode enum
        try:
            opcode = OpCode(opcode_str)
            instruction = Instruction(opcode, operand)
            return label, instruction
        except ValueError:
            raise ValueError(f"Unknown opcode: {opcode_str}")
    
    def assemble(self, source_code: str) -> List[Instruction]:
        """Assemble source code into VM instructions."""
        lines = source_code.split('\n')
        self.instructions = []
        self.labels = {}
        
        # First pass: collect labels and build instruction list
        for line_num, line in enumerate(lines, 1):
            try:
                label, instruction = self.parse_line(line)
                
                if label:
                    self.labels[label] = len(self.instructions)
                
                if instruction:
                    self.instructions.append(instruction)
                    
            except Exception as e:
                raise ValueError(f"Error on line {line_num}: {e}")
        
        return self.instructions
    
    def assemble_file(self, filename: str) -> List[Instruction]:
        """Assemble a file containing source code."""
        with open(filename, 'r') as f:
            source_code = f.read()
        return self.assemble(source_code)


def main():
    """Example usage of the assembler."""
    assembler = Assembler()
    
    # Example assembly program
    source_code = """
    # Simple program to calculate factorial of 5
    :start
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
    
    print("Assembling program...")
    instructions = assembler.assemble(source_code)
    
    print("Generated instructions:")
    for i, instr in enumerate(instructions):
        print(f"{i:3d}: {instr}")
    
    print(f"\nLabels: {assembler.labels}")


if __name__ == "__main__":
    main()