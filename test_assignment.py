import pytest
import ast
import importlib
from unittest.mock import patch

# Test to check for file docstring
def test_file_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your file. Please add a docstring explaining what your code does."

# Helper function to run the assignment.py script with mocked input
def run_function_with_input(inputs):
    with patch('builtins.input', side_effect=inputs):
        with patch('builtins.print') as mock_print:
            import assignment
            importlib.reload(assignment)  # Note to grader: This helps it re-execute
            assignment.get_input_between_1_and_100_inclusive()
            return mock_print

# Test to check the output of 'get_input_between_1_and_100_inclusive' function with specific inputs
def test_get_input_between_1_and_100_inclusive_case_1():
    inputs = [106, -206, 82]
    expected_output = "specified value = 82, number of tries = 3"
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: {inputs}\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, your code did not produce the expected output for the input flow {inputs}. Please check your logic and ensure it handles the input correctly."
        ) from e

def test_get_input_between_1_and_100_inclusive_case_2():
    inputs = ["test", 92]
    expected_output = "specified value = 92, number of tries = 2"
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: {inputs}\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, ensure you are handling non-integer inputs correctly."
        ) from e

def test_get_input_between_1_and_100_inclusive_case_3():
    inputs = [106, 0, 101, 100,50]
    expected_output = "specified value = 100, number of tries = 4"
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: {inputs}\n'
            f'Ignore the last 50, that is to try to prevent infinite loops.\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, ensure your code handles values inclusive of 1 and 100 correctly."
        ) from e

def test_get_input_between_1_and_100_inclusive_case_4():
    inputs = [106, 0, 101, 'q', 50]
    expected_output = "Program Exited."
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: {inputs}\n'
            f'Ignore the last 50, that is to try to prevent infinite loops.\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, ensure your code exits the while loop when 'q' is sent in."
        ) from e
    
def test_get_input_between_1_and_100_inclusive_case_5():
    inputs = [106, 0, 101, 'quit', 50]
    expected_output = "Program Exited."
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: {inputs}\n'
            f'Ignore the last 50, that is to try to prevent infinite loops.\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, ensure your code exits the while loop when 'quit' is sent in."
        ) from e
    
def test_get_input_between_1_and_100_inclusive_case_6():
    inputs = [106, 0, 101, 'exit', 50]
    expected_output = "Program Exited."
    mock_print = run_function_with_input(inputs)
    try:
        mock_print.assert_called_with(expected_output)
    except AssertionError as e:
        actual_output = mock_print.call_args[0][0] if mock_print.call_args else "No output"
        raise AssertionError(
            f'Tested using inputs: {inputs}\n'
            f'Ignore the last 50, that is to try to prevent infinite loops.\n'
            f"Expected print output: '{expected_output}'\n"
            f"Actual print output: '{actual_output}'\n"
            "DMACC Student, ensure your code exits the while loop when 'exit' is sent in."
        ) from e

if __name__ == "__main__":
    pytest.main()