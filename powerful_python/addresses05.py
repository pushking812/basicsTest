from log02 import lines_from_file

def house_records(lines):     
    record = {}     
    for line in lines:         
        if line == '':             
            yield record             
            record = {}             
            continue         
        key, value = line.split(': ', 1)         
        record[key] = value     
    yield record
    
def house_records_from_file(path):
    lines = lines_from_file(path)
    yield from house_records(lines)
    
if __name__ == "__main__":
    address_lines = house_records_from_file("addresses.txt") 
    result = []
    
    for house in address_lines:     
        result.append(house)
    
    print(result)