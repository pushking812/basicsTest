######

""""""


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