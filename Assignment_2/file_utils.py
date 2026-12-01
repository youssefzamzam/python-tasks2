def read_lines(path):
    with open(path,"r",encoding="utf-8") as file:
        return file.read().splitlines()

def write_lines(path, lines):
    with open(path,"w",encoding="utf-8") as file:
            for line in lines:
                file.write(line + "\n")

def count_words(path):
     with open(path,"r",encoding="utf-8") as file:
          word_count = len(file.read().split())
          return word_count