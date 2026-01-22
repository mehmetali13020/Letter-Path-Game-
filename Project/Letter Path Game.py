directions = {"e":(1,0), "w":(-1,0), "n":(0,-1), "s":(0,1)} #where to go based on the given direction
all_words = []
used_words = {}
class Word:
    def __init__(self,text):
        self.text = text
        self.is_valid = False
    def lower(self,language):  # handles the lowercase "I" problem
        if language == "turkish":
                self.text=self.text.replace("I","ı")
                self.text=self.text.replace("İ","i")
        self.text=self.text.lower()
    
def display_usage_table():
        print("Word Usage Statistics")
        words_title = "Words"
        counts_title = "Usage Counts"
        words_width = max((len(key) for key,value in used_words)+ len(words_title))
        counts_width = max(len(value for key,value in used_words)+len(counts_title))
        print(f"{words_title:<{words_width}}\t{counts_title:>{counts_width}}" )
        print("-"*counts_width+words_width)
        for words, counts in used_words:
            print(f"{words:<{words_width}}\t{counts:>{counts_width}}")

def generate_path(start_x,start_y,word_lengths,word_directions):
    path = []
    start_x-= 1 #turning given coordinates into python indexing
    start_y -= 1

    path.append((start_x,start_y))
    for i in range(len(word_lengths)):
        length = word_lengths[i]
        x_direction, y_direction = directions[word_directions[i]]
        for j in range(length-1):
            start_x += x_direction
            start_y += y_direction
            path.append((start_x,start_y))
    return path

def get_word(word_lengths,start_letter,dictionary,path,language):
    replacement_letters = []
    words = []
    last_location = 0
    turnly_used_words = []
    for i in word_lengths:
        repeat = True
        while repeat:
            current_word = Word(input("Enter word: "))
            current_word.lower(language)
            if not(len(current_word.text) == i and current_word.text[0] == start_letter):
                print("invalid input")
            elif current_word.text in turnly_used_words:
                print("this word is used before")
            else:
                repeat = False
        if current_word.text in dictionary:
            current_word.is_valid = True
            if not(current_word.text in used_words):
                used_words[current_word.text] = 0
            used_words[current_word.text] += 1
        turnly_used_words.append(current_word.text)
        words.append(current_word)
        if len(replacement_letters)==0: #if this is not the first word I shouldnt add the first letter
            index = 0
        else:
            index=1
        while index < len(current_word.text):
            replacement_letters.append(current_word.text[index])
            index += 1
        last_location += len(current_word.text)
        start_letter = current_word.text[-1]
        display_path(path,start_letter,replacement_letters)
    return(words)

def calculate_points(word_list,golden_letter,total_points):
    for word in word_list:
        if word.is_valid == False:
            total_points = 0
            break
    else:
        for current_word in word_list:
            point_per_word = 0
            for letter in current_word.text:
                if letter == golden_letter:
                    point_per_word += 1

            
            total_points += point_per_word
    return total_points

def display_path(path,start_letter,replacement_letters=""):
    start_x, start_y = path[0]
    grid = []
    # variable adjusting
    for i in range(10):
        row = []
        for j in range(10):
            row.append("-")
        grid.append(row)
    # making the empty grid
    index = 0
    for (x,y) in path:
        if index < len(replacement_letters):
            grid[y][x] = replacement_letters[index]
        else:
            grid[y][x] = "+"
        index += 1
    if len(replacement_letters)==0:
        grid[start_y][start_x] = start_letter
    end_x,end_y = path[-1]
    if grid[end_y][end_x] in replacement_letters:
        grid[end_y][end_x] = replacement_letters[-1]
    else:    
        grid[end_y][end_x] = ">"
    #adding the path
    for row in grid:
        print("".join(row))
    print()
    #printing the result

def get_info(command_file):
    map_info = command_file.readline().strip().lower()
    start_y, start_x, start_letter, golden_letter = map_info.split(",")
    start_x, start_y = int(start_x), int(start_y)
    
    lengths = command_file.readline().strip()
    word_lengths = [int(length) for length in lengths.split(",")]

    direction_line = command_file.readline().strip().lower()
    word_directions = [direction for direction in direction_line.split(",")]
    path = generate_path(start_x,start_y,word_lengths,word_directions)
    return word_lengths,golden_letter,start_letter,path

def main():
    command_file = open("letter_path_game.txt","r",encoding="utf-8")
    language = command_file.readline().lower().strip()
    if language == "english":
        dictionary_file = open("english_word_list.txt","r")
    else:
        dictionary_file = open("turkish_word_list.txt","r",encoding="utf-8")
    dictionary = set(word.strip().lower() for word in dictionary_file)
    dictionary_file.close()

    #dictionary adlı set gerekli verilen dilin kelimeleri ile dolduruldu
    total_points = 0
    print(f"\nWelcome to Letter Path Game (in {language})\n")
    turn_count = int(command_file.readline())
    for turn in range(turn_count):
        print(f"stage {turn+1}(of {turn_count}) starts...")
        word_length_list,golden_letter,start_letter,path = get_info(command_file)
        print(f"Golden letter: {golden_letter}\n")
        display_path(path,start_letter)
        word_list = get_word(word_length_list,start_letter,dictionary,path,language)
        turnly_points = calculate_points(word_list,golden_letter,total_points)
        total_points += turnly_points
        print(f"stage {turn+1}(of {turn_count}) is completed")
        print(f"Your stage points: {turnly_points}\nYour total points: {total_points}\n\n")
    print("Game is over.\n")
    display_usage_table()
main()

#/home/users/emine/Desktop/Project/

# çirak düzeltilecek            # kontrol et    # çalışıyor
# küllük???                     # kontrol et    # çalışıyor
# puan sistemi bozuk çok bozuk  # düzeltilecek    
# son karakter < olmayacak      # kontrol et    # çalışıyor
# KİRPİK hatası                 # kontrol et    # çalışıyor


























