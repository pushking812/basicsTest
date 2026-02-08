def lines_from_file(path):     
    with open(f'powerful_python\{path}') as handle:         
        for line in handle:             
            yield line.rstrip('\n')

def matching_lines(lines, pattern):     
    for line in lines:         
        if pattern in line:             
            yield line

lines = lines_from_file("log.txt") 
matching = matching_lines(lines, 'WARNING:') 
for line in matching:     
    print(line)




