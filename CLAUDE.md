# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Status

This is a Python-based calculator project containing simple arithmetic functionality with both interactive and test implementations.

## Development Commands

### Running Python Code
- Use `python3` instead of `python` (the system doesn't have a `python` alias)
- Run interactive calculator: `python3 calculator.py`
- Run calculator tests: `python3 calculator_test.py`

### Code Runner Configuration
Code Runner should be configured to use `python3`:
```json
"code-runner.executorMap": {
    "python": "python3 -u"
}
```

## Architecture

### Project Structure
- `calculator.py` - Interactive calculator with menu-driven interface using Chinese language prompts
- `calculator_test.py` - Non-interactive test version that demonstrates all calculator functions
- `blank.txt` - Empty placeholder file

### Code Organization
Both calculator files contain the same core arithmetic functions:
- `add(a, b)` - Addition with two parameters
- `subtract(a, b)` - Subtraction with two parameters  
- `multiply(a, b)` - Multiplication with two parameters
- `divide(a, b)` - Division with zero-division error handling

The interactive version (`calculator.py`) includes a `calculator()` function with a menu loop for user interaction, while the test version runs automated tests of all functions.