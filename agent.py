#!/usr/bin/env python3
from __future__ import annotations

import argparse
import ast
import datetime as dt
import operator
import shlex
from dataclasses import dataclass


class SafeCalculator(ast.NodeVisitor):
    """Evaluate basic arithmetic expressions without eval()."""

    _binary_ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
    }

    _unary_ops = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def evaluate(self, expression: str) -> float:
        tree = ast.parse(expression, mode="eval")
        return self.visit(tree)

    def visit_Expression(self, node: ast.Expression):
        return self.visit(node.body)

    def visit_Constant(self, node: ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are allowed in expressions.")

    def visit_BinOp(self, node: ast.BinOp):
        op_type = type(node.op)
        if op_type not in self._binary_ops:
            raise ValueError("Unsupported operator.")
        left = self.visit(node.left)
        right = self.visit(node.right)
        return self._binary_ops[op_type](left, right)

    def visit_UnaryOp(self, node: ast.UnaryOp):
        op_type = type(node.op)
        if op_type not in self._unary_ops:
            raise ValueError("Unsupported unary operator.")
        return self._unary_ops[op_type](self.visit(node.operand))

    def generic_visit(self, node):  # noqa: D401
        raise ValueError("Unsupported expression.")


@dataclass
class AgentResponse:
    message: str
    should_exit: bool = False


class MiniAgent:
    def __init__(self) -> None:
        self._calculator = SafeCalculator()
        self._commands = {
            "help": self._cmd_help,
            "time": self._cmd_time,
            "echo": self._cmd_echo,
            "calc": self._cmd_calc,
            "exit": self._cmd_exit,
            "quit": self._cmd_exit,
        }

    def handle(self, raw_input: str) -> AgentResponse:
        raw_input = raw_input.strip()
        if not raw_input:
            return AgentResponse("Tip: type `help` to see available commands.")

        try:
            parts = shlex.split(raw_input)
        except ValueError as exc:
            return AgentResponse(f"Parse error: {exc}")

        command = parts[0].lower()
        args = parts[1:]
        handler = self._commands.get(command)
        if handler is None:
            return AgentResponse(
                f"Unknown command: `{command}`. Type `help` for usage."
            )

        try:
            return handler(args)
        except Exception as exc:  # pragma: no cover
            return AgentResponse(f"Error: {exc}")

    def _cmd_help(self, args: list[str]) -> AgentResponse:
        _ = args
        return AgentResponse(
            "\n".join(
                [
                    "Available commands:",
                    "  help                 Show this help text",
                    "  time                 Show current local time",
                    "  echo <text>          Repeat text",
                    "  calc <expr>          Calculate expression (e.g. calc 2*(3+4))",
                    "  exit | quit          Stop the interactive agent",
                ]
            )
        )

    def _cmd_time(self, args: list[str]) -> AgentResponse:
        _ = args
        now = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return AgentResponse(f"Current local time: {now}")

    def _cmd_echo(self, args: list[str]) -> AgentResponse:
        if not args:
            return AgentResponse("Usage: echo <text>")
        return AgentResponse(" ".join(args))

    def _cmd_calc(self, args: list[str]) -> AgentResponse:
        if not args:
            return AgentResponse("Usage: calc <expression>")
        expr = " ".join(args)
        result = self._calculator.evaluate(expr)
        return AgentResponse(f"Result: {result}")

    def _cmd_exit(self, args: list[str]) -> AgentResponse:
        _ = args
        return AgentResponse("Bye!", should_exit=True)


def run_repl() -> None:
    agent = MiniAgent()
    print("MiniAgent is ready. Type `help` for commands.")
    while True:
        try:
            user_input = input("> ")
        except EOFError:
            print("\nBye!")
            break
        response = agent.handle(user_input)
        print(response.message)
        if response.should_exit:
            break


def main() -> None:
    parser = argparse.ArgumentParser(description="A simple extensible CLI agent.")
    parser.add_argument(
        "prompt",
        nargs="*",
        help="Optional single command to execute once (non-interactive).",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Force interactive mode.",
    )
    args = parser.parse_args()

    if args.interactive or not args.prompt:
        run_repl()
        return

    agent = MiniAgent()
    response = agent.handle(" ".join(args.prompt))
    print(response.message)


if __name__ == "__main__":
    main()
