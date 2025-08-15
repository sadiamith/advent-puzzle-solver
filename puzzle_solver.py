def is_safe_report(levels):
    """
    Check if a report is safe according to the reactor safety rules.
    
    A report is safe if:
    1. All levels are either increasing or decreasing
    2. Adjacent levels differ by at least 1 and at most 3
    """
    if len(levels) < 2:
        return True
    
    # Calculate differences between adjacent levels
    differences = []
    for i in range(1, len(levels)):
        diff = levels[i] - levels[i-1]
        differences.append(diff)
    
    # Check if all differences are within valid range (1 to 3 in absolute value)
    for diff in differences:
        if abs(diff) < 1 or abs(diff) > 3:
            return False
    
    # Check if all differences have the same sign (all positive or all negative)
    all_increasing = all(diff > 0 for diff in differences)
    all_decreasing = all(diff < 0 for diff in differences)
    
    return all_increasing or all_decreasing


def count_safe_reports(data):
    """
    Count the number of safe reports in the input data.
    """
    safe_count = 0
    
    for line in data.strip().split('\n'):
        if line.strip():  # Skip empty lines
            levels = list(map(int, line.split()))
            if is_safe_report(levels):
                safe_count += 1
    
    return safe_count


def solve_puzzle(input_data):
    """
    Main function to solve the puzzle with input data.
    """
    safe_count = count_safe_reports(input_data)
    return safe_count


# Process the actual puzzle input
if __name__ == "__main__":
    with open('puzzle_input.txt', 'r') as f:
        puzzle_data = f.read()
        
    result = solve_puzzle(puzzle_data)
    print(f"Puzzle Answer: {result} safe reports")

