def lines_from_file(path):     
    with open(f'powerful_python\{path}') as handle:         
        for line in handle:             
            yield line.rstrip('\n')

def matching_lines(lines, pattern):     
    for line in lines:         
        if pattern in line:             
            level, message = line.split(": ", 1)         
            yield {"level": level, "message": message}

if __name__ == "__main__":
    lines = lines_from_file("log.txt") 
    matching = matching_lines(lines, 'WARNING:') 
    result = []

    for line in matching:     
        result.append(line)

    print(result)




