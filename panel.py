import customtkinter as ctk
from faker import Faker
import os


class MainPanel(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Painel")

        largura = 400
        altura = 400

        self.configure(fg_color="#0f0f0f")

        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        x = int((largura_tela / 2) - (largura / 2))
        y = int((altura_tela / 2) - (altura / 2))

        self.geometry(f"{largura}x{altura}+{x}+{y}")
        self.resizable(False, False)

        label = ctk.CTkLabel(self, text="Welcome To Back", font=("Arial", 20))
        label.pack(pady=20)

        self.Gerador_button = ctk.CTkButton(
            self, text="Gerar", command=self.gerar, fg_color='#8D0000', hover_color='#5a0000')
        self.Gerador_button.pack(pady=10)

        self.identidade_frame = ctk.CTkFrame(self)
        self.identidade_frame.pack(pady=10, padx=10, fill='both', expand=True)

        self.identidade_label = ctk.CTkLabel(self.identidade_frame, text="")
        self.identidade_label.pack(pady=10, padx=10)

    def gerar(self):
        fake = Faker('pt_BR')

        Identidade = {'nome': fake.name(), 'cpf': fake.cpf(), 'rg': fake.random_int(min=100000000, max=999999999), 'cep': fake.postcode(
        ), 'cidade': fake.city(), 'pai': fake.name_male(), 'mae': fake.name_female(), 'cpf_pai': fake.cpf(), 'cpf_mae': fake.cpf()}

        desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
        file_path = os.path.join(desktop_path, 'identidade.txt')

        with open(file_path, 'w') as f:
            f.write(f"Nome: {Identidade['nome']}\n")
            f.write(f"CPF: {Identidade['cpf']}\n")
            f.write(f"RG: {Identidade['rg']}\n")
            f.write(f"CEP: {Identidade['cep']}\n")
            f.write(f"Cidade: {Identidade['cidade']}\n")
            f.write(f"Pai: {Identidade['pai']}\n")
            f.write(f"CPF Pai: {Identidade['cpf_pai']}\n")
            f.write(f"Mãe: {Identidade['mae']}\n")
            f.write(f"CPF Mãe: {Identidade['cpf_mae']}\n")

            self.identidade_label.configure(
                text=f'Identidade gerada com sucesso')

            os.startfile(file_path)


if __name__ == "__main__":
    app = MainPanel()
    app.mainloop()
