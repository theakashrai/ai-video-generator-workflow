#!/usr/bin/env python3
"""Check for inline imports that should be at module level."""

import ast
import sys
from pathlib import Path


class InlineImportChecker(ast.NodeVisitor):
    def __init__(self):
        self.errors = []
        self.in_function = False
        self.function_depth = 0

    def visit_FunctionDef(self, node):
        old_in_function = self.in_function
        old_depth = self.function_depth

        self.in_function = True
        self.function_depth += 1

        self.generic_visit(node)

        self.in_function = old_in_function
        self.function_depth = old_depth

    def visit_AsyncFunctionDef(self, node):
        self.visit_FunctionDef(node)

    def visit_Import(self, node):
        if self.in_function:
            # Allow certain patterns like importing within try/except for optional dependencies
            if not self._is_allowed_inline_import(node):
                self.errors.append(
                    f"Line {node.lineno}: Import statement inside function - "
                    f"consider moving to module level: {ast.unparse(node)}"
                )

    def visit_ImportFrom(self, node):
        if self.in_function:
            if not self._is_allowed_inline_import(node):
                self.errors.append(
                    f"Line {node.lineno}: Import statement inside function - "
                    f"consider moving to module level: {ast.unparse(node)}"
                )

    def _is_allowed_inline_import(self, node):
        """Check if this inline import is allowed (e.g., for optional dependencies)."""
        # Allow imports in try/except blocks for optional dependencies
        return False  # For now, be strict


def check_file(filepath):
    """Check a single Python file for inline imports."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        tree = ast.parse(content, filename=str(filepath))
        checker = InlineImportChecker()
        checker.visit(tree)

        if checker.errors:
            print(f"\nFile: {filepath}")
            for error in checker.errors:
                print(f"  {error}")
            return len(checker.errors)

        return 0

    except SyntaxError as e:
        print(f"Syntax error in {filepath}: {e}")
        return 1
    except Exception as e:
        print(f"Error checking {filepath}: {e}")
        return 1


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: check-inline-imports.py <file1> [file2] ...")
        return 1

    total_errors = 0

    for filepath in sys.argv[1:]:
        path = Path(filepath)
        if path.suffix == ".py" and path.exists():
            total_errors += check_file(path)

    if total_errors > 0:
        print(f"\nFound {total_errors} inline import issues.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
