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
    
if __name__ == "__main__":
    address_lines = lines_from_file("addresses.txt") 
    result = []
    
    for house in house_records(address_lines):     
        result.append(house)
    
    print(result)