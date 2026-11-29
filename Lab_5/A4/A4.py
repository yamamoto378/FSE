from collections import Counter

def decode_rle(encoded_seq):
    """Распаковывает RLE-последовательность (например, 'FK3I' -> 'FKIII')."""
    decoded = []
    i = 0
    while i < len(encoded_seq):
        if encoded_seq[i].isdigit():
            count = int(encoded_seq[i])
            #по условию за цифрой всегда идет буква, повторяем её count раз
            decoded.append(encoded_seq[i + 1] * count)
            i += 2
        else:
            decoded.append(encoded_seq[i])
            i += 1
    return "".join(decoded)

def load_sequences(filename):
    """Читает sequences.txt и возвращает список кортежей и словарь для быстрого поиска."""
    proteins_list = []  #сохраняет порядок для операции search
    proteins_dict = {}  #удобен для быстрого доступа по имени белка в diff и mode
    
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\r\n')
            if not line:
                continue
            parts = line.split('\t')
            if len(parts) == 3:
                protein, organism, raw_seq = parts
                decoded_seq = decode_rle(raw_seq)
                proteins_list.append((protein, organism, decoded_seq))
                proteins_dict[protein] = (organism, decoded_seq)
                
    return proteins_list, proteins_dict

def process_commands(commands_file, output_file, proteins_list, proteins_dict, student_name):
    """Выполняет команды из commands.txt и записывает результат в genedata.txt."""
    separator = "-" * 74
    
    with open(commands_file, 'r', encoding='utf-8') as cmd_f, \
         open(output_file, 'w', encoding='utf-8') as out_f:
        
        #заголовок выходного файла
        out_f.write(f"{student_name}\n")
        out_f.write("Генетический поиск\n")
        
        op_num = 1
        for line in cmd_f:
            line = line.rstrip('\r\n')
            if not line:
                continue
                
            parts = line.split('\t')
            command = parts[0]
            num_str = f"{op_num:03d}"
            out_f.write(f"{separator}\n")
            
            #1.операция SEARCH
            if command == "search":
                target_seq = decode_rle(parts[1])
                out_f.write(f"{num_str}\tsearch\t{target_seq}\n")
                out_f.write("organism\t\t\t\tprotein\n")
                
                found = False
                for protein, organism, seq in proteins_list:
                    if target_seq in seq:
                        out_f.write(f"{organism}\t\t{protein}\n")
                        found = True
                
                if not found:
                    out_f.write("NOT FOUND\n")
                    
            #2.операция DIFF
            elif command == "diff":
                p1, p2 = parts[1], parts[2]
                out_f.write(f"{num_str}\tdiff\t{p1}\t{p2}\n")
                out_f.write("amino-acids difference:\n")
                
                missing = []
                if p1 not in proteins_dict:
                    missing.append(p1)
                if p2 not in proteins_dict:
                    missing.append(p2)
                    
                if missing:
                    out_f.write(f"MISSING: {', '.join(missing)}\n")
                else:
                    seq1 = proteins_dict[p1][1]
                    seq2 = proteins_dict[p2][1]
                    min_len = min(len(seq1), len(seq2))
                    
                    #считаем несовпадения в общей части + разницу длин
                    diffs = sum(1 for i in range(min_len) if seq1[i] != seq2[i])
                    diffs += abs(len(seq1) - len(seq2))
                    out_f.write(f"{diffs}\n")
                    
            #3.операция MODE
            elif command == "mode":
                p_name = parts[1]
                out_f.write(f"{num_str}\tmode\t{p_name}\n")
                out_f.write("amino-acid occurs:\n")
                
                if p_name not in proteins_dict:
                    out_f.write(f"MISSING: {p_name}\n")
                else:
                    seq = proteins_dict[p_name][1]
                    counts = Counter(seq)
                    #cортируем: сначала по убыванию частоты (-x[1]), затем по алфавиту (x[0])
                    best_acid, max_count = sorted(counts.items(), key=lambda x: (-x[1], x[0]))[0]
                    out_f.write(f"{best_acid}\t\t\t{max_count}\n")
                    
            op_num += 1
        out_f.write(f"{separator}\n")

#запуск программы
if __name__ == "__main__":
    #замените на ваше имя и фамилию
    MY_NAME = "Ivan Ivanov" 
    
    p_list, p_dict = load_sequences("sequences.txt")
    process_commands("commands.txt", "genedata.txt", p_list, p_dict, MY_NAME)
    print("Готово! Результат записан в genedata.txt")

