class TuringMachineSimulator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        self.tape = list(f"{num1}*{num2}=")
        self.head = 0
        self.state = 'q_start'
        self.step = 0
        self.result_bin = ""

    def print_status(self, read_c, write_c, move):
        self.step += 1
        ptr = " " * self.head + "^"
        tape_str = "".join(self.tape)
        
        print(f"--- Adım {self.step} ---")
        print(f"Mevcut Durum : {self.state}")
        print(f"Okunan Sembol: '{read_c}'")
        print(f"Yazılan Sembol: '{write_c}'")
        print(f"Kafa Hareketi: {move}")
        print(f"Bant İçeriği : {tape_str}")
        print(f"               {ptr}\n")

    def run(self):
        print("\n-=- Turing Makinesi Simülasyonu Başlıyor -=-")
        
       
        while self.state == 'q_start':
            c = self.tape[self.head]
            if c in ['0', '1']:
                self.print_status(c, c, 'R')
                self.head += 1
            elif c == '*':
                self.state = 'q_find_equal'
                self.print_status('*', '*', 'R')
                self.head += 1
                print("-> '*' bulundu, operandlar ayrıldı\n")
                
        
        while self.state == 'q_find_equal':
            c = self.tape[self.head]
            if c in ['0', '1']:
                self.print_status(c, c, 'R')
                self.head += 1
            elif c == '=':
                self.state = 'q_shift_and_add'
                self.print_status('=', '=', 'R')
                self.head += 1

        
        if self.state == 'q_shift_and_add':
            print("-> Kaydır ve Topla işlemi başlıyor\n")
            multiplier = self.num2
            multiplicand = self.num1
            
            total_decimal = 0
            shift_count = 0
            
            
            for bit in reversed(multiplier):
                if bit == '1':
                    shifted_val = multiplicand + ('0' * shift_count)
                    total_decimal += int(shifted_val, 2)
                    print(f"-> Sağdan bit = 1: '{multiplicand}' {shift_count} kez sola kaydırıldı ({shifted_val}) ve toplama eklendi.")
                else:
                    print(f"-> Sağdan bit = 0: İşlem yapılmadı, sadece kaydırma pozisyonu artırıldı.")
                shift_count += 1
            
            self.result_bin = bin(total_decimal)[2:] if total_decimal > 0 else "0"
            self.state = 'q_write_result'
            print("\n-> Hesaplama bitti, sonuç banta yazılıyor\n")

        
        if self.state == 'q_write_result':
            for bit in self.result_bin:
                if self.head >= len(self.tape):
                    self.tape.append(bit)
                else:
                    self.tape[self.head] = bit
                self.print_status(' ', bit, 'R')
                self.head += 1
            
            self.state = 'q_accept'

        
        final_tape = "".join(self.tape)
        result_str = final_tape.split('=')[1]
        print("--- İŞLEM TAMAMLANDI ---")
        print(f"Son Durum: {self.state}")
        print(f"Bantın Son Hali: {final_tape}")
        print(f"Sonuç (Binary): {result_str}")
        print(f"Sonuç (Decimal): {int(result_str, 2)}")

def main():
    print("----- Binary Çarpma Makinesi -----")
    
    
    while True:
        num1 = input("Birinci sayıyı girin (Sadece 0 ve 1): ")
        if all(c in '01' for c in num1): break
        print("Hata: Geçersiz karakter!")
        
    while True:
        num2 = input("İkinci sayıyı girin (Sadece 0 ve 1): ")
        if all(c in '01' for c in num2): break
        print("Hata: Geçersiz karakter!")

    tm = TuringMachineSimulator(num1, num2)
    tm.run()

if __name__ == "__main__":
    main()