"""
Python 101 Educational Animation System
Main entry point for Manim scenes
"""

from src.python_animation import PythonAnimation

# Configuration for different code examples
EXAMPLE_CONFIGS = {
    "basic_assignment": {
        "code": [
            "x = 1",
            "x = x + 1",
            "print(x)"
        ],
        "title": "Basic Variable Assignment"
    },

    "multiple_variables": {
        "code": [
            "a = 5",
            "b = 3",
            "result = a + b",
            "print(result)"
        ],
        "title": "Multiple Variables"
    },

    "string_operations": {
        "code": [
            'name = "Python"',
            'greeting = "Hello " + name',
            "print(greeting)"
        ],
        "title": "String Operations"
    }
}

class BasicAssignment(PythonAnimation):
    """Scene for basic variable assignment demonstration"""
    def construct(self):
        self.code_lines = EXAMPLE_CONFIGS["basic_assignment"]["code"]
        super().construct()

class MultipleVariables(PythonAnimation):
    """Scene for multiple variables demonstration"""
    def construct(self):
        self.code_lines = EXAMPLE_CONFIGS["multiple_variables"]["code"]
        super().construct()

class StringOperations(PythonAnimation):
    """Scene for string operations demonstration"""
    def construct(self):
        self.code_lines = EXAMPLE_CONFIGS["string_operations"]["code"]
        super().construct()

# Default scene
if __name__ == "__main__":
    print("Python 101 Educational Animation System")
    print("Available scenes:")
    for key, config in EXAMPLE_CONFIGS.items():
        print(f"  - {key}: {config['title']}")
    print("\nUsage:")
    print("  manim -pql main.py BasicAssignment")
    print("  manim -pql main.py MultipleVariables")
    print("  manim -pql main.py StringOperations")