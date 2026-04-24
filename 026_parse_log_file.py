
import re

def parse_log(log_file, pattern):
    \"""Parses a log file for lines matching a regex pattern.\"""
    matches = []
    with open(log_file, 'r') as f:
        for line in f:
            if re.search(pattern, line):
                matches.append(line.strip())
    return matches

if __name__ == "__main__":
    log_data = "INFO: Success\nERROR: Failure\nINFO: Process complete"
    with open('test.log', 'w') as f: f.write(log_data)
    
    errors = parse_log('test.log', r'ERROR')
    print(f"Found errors: {errors}")
    
    # Cleanup
    os.remove('test.log')
