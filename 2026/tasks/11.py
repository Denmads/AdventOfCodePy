from dataclasses import dataclass
from enum import IntEnum
from typing import Any

# //////////////////// PARSING & TYPES /////////////////////////

class Operation(IntEnum):
    ADD = 1
    SUB_VAL = 2
    SUB_ACC = 3

class Condition(IntEnum):
    GREATER_THAN = 1
    LESS_THAN = 2

@dataclass
class Instruction:
    operation: Operation
    op_value: int
    condition: Condition | None
    cond_value: int | None

    def apply(self, acc: int) -> int:
        if not self._is_condition_true(acc):
            return acc

        if self.operation == Operation.ADD:
            return acc + self.op_value
        elif self.operation == Operation.SUB_VAL:
            return acc - self.op_value
        elif self.operation == Operation.SUB_ACC:
            return self.op_value - acc

        raise Exception(f"Unknown operator: {self.operation}")

    def _is_condition_true(self, acc: int) -> bool:
        if self.condition is None:
            return True

        if self.condition == Condition.GREATER_THAN:
            return acc > self.cond_value
        elif self.condition == Condition.LESS_THAN:
            return acc < self.cond_value

        return False


def parse_operation(operand: str, val2: str) -> Operation:
    if operand == "+":
        return Operation.ADD
    elif operand == "-" and val2 == "acc":
        return Operation.SUB_ACC
    else:
        return Operation.SUB_VAL

def parse_op_value(operation: Operation, val1: str, val2: str) -> int:
    if operation in [Operation.ADD, Operation.SUB_VAL, Operation.SUB_ACC]:
        return int(val1) if val2 == "acc" else int(val2)

def parse_condition(op: str) -> Condition:
    if op == "<":
        return Condition.LESS_THAN
    elif op == ">":
        return Condition.GREATER_THAN

def parse_condition_str(cond_str: str) -> tuple[Condition, int]:
    operator_str, value_str = cond_str[4:].split(" ")

    return parse_condition(operator_str), int(value_str)
    

def parse_instruction(line: str) -> Instruction:
    operation_str, condition_str = line[6:].split(" if ") if "if" in line else (line[6:], None)

    op_value1, operand, op_value2 = operation_str.split(" ")
    operation = parse_operation(operand, op_value2)
    op_value = parse_op_value(operation, op_value1, op_value2)

    condition, cond_value = parse_condition_str(condition_str) if condition_str is not None else (None, None)

    return Instruction(operation, op_value, condition, cond_value)

def parse_input(data: str, part: str) -> list[Instruction]:
    return list(map(parse_instruction, data.splitlines()))


# //////////////////// PARTS /////////////////////////

def run_a(data: list[Instruction]):
    acc = 2026

    for inst in data:
        acc = inst.apply(acc)

    print(acc)

def run_b(data: list[Instruction]):
    pass
   