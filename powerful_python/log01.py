def matching_lines_from_file(path, pattern):
     with open(f'powerful_python\{path}') as handle:
         for line in handle:             
             if pattern in line:                 
                  yield line.rstrip('\n')

def parse_log_records(lines):     
    for line in lines:         
        level, message = line.split(": ", 1)         
        yield {"level": level, "message": message}

if __name__ == "__main__":
    log_lines = matching_lines_from_file("log.txt", "WARNING:")
    result = []
    
    for record in parse_log_records(log_lines):             
        result.append(record)
    
    print(result)
