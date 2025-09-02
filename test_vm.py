#!/usr/bin/env python3
"""
Test suite for the virtual machine.
"""

import unittest
from virtual_machine import VirtualMachine, Instruction, OpCode
from assembler import Assembler


class TestVirtualMachine(unittest.TestCase):
    """Test cases for the VirtualMachine class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.vm = VirtualMachine()
    
    def test_basic_arithmetic(self):
        """Test basic arithmetic operations."""
        # Test addition
        program = [
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.ADD),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 8)
        
        # Test subtraction
        program = [
            Instruction(OpCode.PUSH, 10),
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.SUB),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 7)
        
        # Test multiplication
        program = [
            Instruction(OpCode.PUSH, 4),
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.MUL),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 12)
        
        # Test division
        program = [
            Instruction(OpCode.PUSH, 15),
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.DIV),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 5)
    
    def test_stack_operations(self):
        """Test stack manipulation operations."""
        # Test DUP
        program = [
            Instruction(OpCode.PUSH, 42),
            Instruction(OpCode.DUP),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 42)
        self.assertEqual(self.vm.pop(), 42)
        
        # Test SWAP
        program = [
            Instruction(OpCode.PUSH, 1),
            Instruction(OpCode.PUSH, 2),
            Instruction(OpCode.SWAP),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 1)  # Top should be 1
        self.assertEqual(self.vm.pop(), 2)  # Bottom should be 2
    
    def test_comparison_operations(self):
        """Test comparison operations."""
        # Test equality
        program = [
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.EQ),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 1)  # True
        
        # Test inequality
        program = [
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.NE),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 1)  # True
        
        # Test less than
        program = [
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.LT),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 1)  # True
    
    def test_memory_operations(self):
        """Test memory load and store operations."""
        program = [
            # Store 42 at address 0
            Instruction(OpCode.PUSH, 0),
            Instruction(OpCode.PUSH, 42),
            Instruction(OpCode.STORE),
            
            # Load from address 0
            Instruction(OpCode.PUSH, 0),
            Instruction(OpCode.LOAD),
            Instruction(OpCode.HALT)
        ]
        self.vm.load_program(program)
        self.vm.run()
        self.assertEqual(self.vm.pop(), 42)
        self.assertEqual(self.vm.memory[0], 42)
    
    def test_control_flow(self):
        """Test control flow operations."""
        # Test unconditional jump
        program = [
            Instruction(OpCode.PUSH, 1),
            Instruction(OpCode.JMP, ':end'),
            Instruction(OpCode.PUSH, 2),  # This should be skipped
            Instruction(OpCode.HALT),
            Instruction(OpCode.PUSH, 3),  # This should be executed
            Instruction(OpCode.HALT)
        ]
        # Add label manually for this test
        self.vm.instructions = program
        self.vm.labels = {':end': 4}  # Fix label position
        self.vm.run()
        
        self.assertEqual(self.vm.pop(), 3)
    
    def test_function_calls(self):
        """Test function call and return operations."""
        # Simple function that adds 1 to the top of stack
        program = [
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.CALL, ':add_one'),
            Instruction(OpCode.HALT),
            Instruction(OpCode.PUSH, 1),  # add_one function
            Instruction(OpCode.ADD),
            Instruction(OpCode.RET)
        ]
        # Add label manually for this test
        self.vm.instructions = program
        self.vm.labels = {':add_one': 3}
        self.vm.run()
        
        self.assertEqual(self.vm.pop(), 6)
    
    def test_error_handling(self):
        """Test error handling."""
        # Test stack underflow
        with self.assertRaises(RuntimeError):
            self.vm.pop()
        
        # Test division by zero
        program = [
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.PUSH, 0),
            Instruction(OpCode.DIV)
        ]
        self.vm.load_program(program)
        with self.assertRaises(RuntimeError):
            self.vm.run()
        
        # Test memory access violation
        program = [
            Instruction(OpCode.PUSH, 2000),  # Invalid address
            Instruction(OpCode.PUSH, 42),
            Instruction(OpCode.STORE)
        ]
        self.vm.load_program(program)
        with self.assertRaises(RuntimeError):
            self.vm.run()


class TestAssembler(unittest.TestCase):
    """Test cases for the Assembler class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.assembler = Assembler()
    
    def test_simple_assembly(self):
        """Test simple assembly parsing."""
        source = """
        PUSH 5
        PUSH 3
        ADD
        HALT
        """
        instructions = self.assembler.assemble(source)
        
        expected = [
            Instruction(OpCode.PUSH, 5),
            Instruction(OpCode.PUSH, 3),
            Instruction(OpCode.ADD),
            Instruction(OpCode.HALT)
        ]
        
        self.assertEqual(len(instructions), len(expected))
        for i, (actual, exp) in enumerate(zip(instructions, expected)):
            self.assertEqual(actual.opcode, exp.opcode, f"Mismatch at instruction {i}")
            self.assertEqual(actual.operand, exp.operand, f"Mismatch at instruction {i}")
    
    def test_labels(self):
        """Test label handling."""
        source = """
        :start
        PUSH 1
        JMP :end
        PUSH 2
        :end
        HALT
        """
        instructions = self.assembler.assemble(source)
        
        # Check that labels are recorded
        self.assertIn(':start', self.assembler.labels)
        self.assertIn(':end', self.assembler.labels)
        
        # Check label positions
        self.assertEqual(self.assembler.labels[':start'], 0)
        self.assertEqual(self.assembler.labels[':end'], 3)
    
    def test_comments(self):
        """Test comment handling."""
        source = """
        # This is a comment
        PUSH 5  # Inline comment
        # Another comment
        HALT
        """
        instructions = self.assembler.assemble(source)
        
        # Should only have 2 instructions
        self.assertEqual(len(instructions), 2)
        self.assertEqual(instructions[0].opcode, OpCode.PUSH)
        self.assertEqual(instructions[0].operand, 5)
        self.assertEqual(instructions[1].opcode, OpCode.HALT)


def run_tests():
    """Run all tests."""
    unittest.main(verbosity=2)


if __name__ == "__main__":
    run_tests()