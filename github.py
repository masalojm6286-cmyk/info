

class Seq:
    def __init__(self, header, sequence):
        self.header = header
        self.sequence = sequence.strip()

    def __str__(self):
        return f"> {self.header}Длина: {len(self.sequence)} симв. | Тип: {self.get_alphabet()}"

    def __len__(self):
        return len(self.sequence)

    def get_alphabet(self):
        nucleotides = set("ACGTUacgtu")
        if set(self.sequence).issubset(nucleotides):
            return "Нуклеотидный"
        return "Белковый"

class FastaReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_records(self):
        if not os.path.exists(self.file_path):
            print(f"Ошибка: Файл {self.file_path} не найден!")
            return

        with open(self.file_path, 'r') as f:
            header = None
            sequence = []
            for line in f:
                line = line.strip()
                if not line: continue
                
                if line.startswith(">"):
                    if header:
                        yield Seq(header, "".join(sequence))
                    header = line[1:]
                    sequence = []
                else:
                    sequence.append(line)
            
            if header:
                yield Seq(header, "".join(sequence))

if __name__ == "__main__":
    test_data = ">Sequence_1 DNAAGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGT>Sequence_2 ProteinMKTLLILTLCVAFVAFSYAA"
    with open("data.fasta", "w") as f:
        f.write(test_data)

    reader = FastaReader("data.fasta")
    
    for record in reader.read_records():
        print(record)
        print("-" * 30)