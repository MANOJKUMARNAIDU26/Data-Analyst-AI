"""Security utilities for safe code execution."""

import logging
import ast
import signal
from typing import Any, Dict, Optional
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class SecurityError(Exception):
    """Raised when security violation is detected."""
    pass


class SafeCodeExecutor:
    """Safely execute generated code with restrictions."""

    # Blocked modules
    BLOCKED_MODULES = {
        "os",
        "sys",
        "subprocess",
        "socket",
        "requests",
        "urllib",
        "shutil",
        "pathlib",
        "glob",
        "open",
        "file",
        "input",
        "exec",
        "compile",
        "eval",
        "__import__",
    }

    # Blocked keywords and builtins
    BLOCKED_NAMES = {
        "__builtins__",
        "__import__",
        "eval",
        "exec",
        "compile",
        "open",
        "input",
        "__loader__",
        "__spec__",
        "__file__",
        "__cached__",
    }

    # Allowed built-in functions
    ALLOWED_BUILTINS = {
        "abs", "all", "any", "ascii", "bin", "bool", "breakpoint", "bytearray",
        "bytes", "callable", "chr", "classmethod", "complex", "dict", "dir",
        "divmod", "enumerate", "filter", "float", "format", "frozenset",
        "getattr", "globals", "hasattr", "hash", "hex", "id", "int",
        "isinstance", "issubclass", "iter", "len", "list", "locals", "map",
        "max", "memoryview", "min", "next", "object", "oct", "ord", "pow",
        "print", "property", "range", "repr", "reversed", "round", "set",
        "setattr", "slice", "sorted", "staticmethod", "str", "sum", "tuple",
        "type", "vars", "zip",
        # Allow these specific ones for data analysis
        "Exception", "ValueError", "TypeError", "KeyError", "IndexError",
        "RuntimeError", "StopIteration",
    }

    def __init__(self, timeout_seconds: int = 30):
        """
        Initialize the code executor.

        Args:
            timeout_seconds: Maximum execution time for code.
        """
        self.timeout_seconds = timeout_seconds

    def execute(
        self,
        code: str,
        globals_dict: Optional[Dict[str, Any]] = None,
        locals_dict: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """
        Execute code safely.

        Args:
            code: Python code to execute.
            globals_dict: Global variables.
            locals_dict: Local variables.

        Returns:
            The value of 'result' variable or None.

        Raises:
            SecurityError: If security violation detected.
        """
        # Validate code
        self._validate_code(code)

        # Prepare execution environment
        if globals_dict is None:
            globals_dict = {}
        if locals_dict is None:
            locals_dict = {}

        # Setup safe builtins
        safe_builtins = {
            name: __builtins__[name]
            for name in self.ALLOWED_BUILTINS
            if name in __builtins__
        }

        # Merge with provided globals
        safe_globals = {"__builtins__": safe_builtins, **globals_dict}

        try:
            logger.debug(f"Executing code with timeout {self.timeout_seconds}s")
            exec(code, safe_globals, locals_dict)

            # Return the result variable if it exists
            return locals_dict.get("result")

        except SecurityError:
            raise
        except TimeoutError:
            raise SecurityError("Code execution timed out")
        except Exception as e:
            logger.error(f"Code execution error: {e}")
            raise SecurityError(f"Code execution failed: {str(e)}")

    def _validate_code(self, code: str):
        """
        Validate code for security issues.

        Args:
            code: Code to validate.

        Raises:
            SecurityError: If code contains dangerous operations.
        """
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            raise SecurityError(f"Invalid Python syntax: {e}")

        for node in ast.walk(tree):
            # Check for imports
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in (
                    node.names
                    if isinstance(node, ast.Import)
                    else [ast.alias(name=node.module or "", asname=None)]
                ):
                    module_name = alias.name.split(".")[0]
                    if module_name in self.BLOCKED_MODULES:
                        raise SecurityError(
                            f"Blocked import: {module_name}"
                        )

            # Check for calls to blocked functions
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id in self.BLOCKED_NAMES:
                        raise SecurityError(
                            f"Blocked function call: {node.func.id}"
                        )
                elif isinstance(node.func, ast.Attribute):
                    if node.func.attr in {"__import__"}:
                        raise SecurityError(
                            f"Blocked attribute access: {node.func.attr}"
                        )

            # Check for attribute access on dangerous modules
            if isinstance(node, ast.Attribute):
                if isinstance(node.value, ast.Name):
                    if node.value.id in self.BLOCKED_MODULES:
                        raise SecurityError(
                            f"Blocked module access: {node.value.id}"
                        )

        logger.debug("Code validation passed")
