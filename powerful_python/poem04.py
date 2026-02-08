from log02 import lines_from_file

def words_in_text(lines):     
    for line in lines:         
        for word in line.split():             
            yield word

if __name__ == "__main__":
    poem_lines = lines_from_file("poem.txt") 
    poem_words = words_in_text(poem_lines)
    result = []
    
    for word in poem_words:     
        result.append(word)
    
    print(result)
