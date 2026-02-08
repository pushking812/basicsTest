from log02 import lines_from_file, matching_lines
def matching_lines_from_file(pattern, path):     
    lines = lines_from_file(path)     
    matching = matching_lines(lines, pattern)     
    
    # for line in matching:         
        # yield line
    yield from matching

if __name__ == "__main__":
    matching = matching_lines_from_file('WARNING:', "log.txt")
    result = []

    for line in matching:  
        result.append(line)

    print(result)