def words_in_text(lines):     
    for line in lines:         
        for word in line.split():             
            yield word

def lines_from_file(path):     
    with open(f'powerful_python\{path}') as handle:         
        for line in handle:             
            yield line.rstrip('\n')

poem_lines = lines_from_file("poem.txt") 
poem_words = words_in_text(poem_lines) 
for word in poem_words:     
    print(word)

