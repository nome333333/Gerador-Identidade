import customtkinter as ctk
from panel import MainPanel

ctk.set_appearance_mode("dark")


class LoginApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Login")

        largura = 400
        altura = 350

        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        x = int((largura_tela / 2) - (largura / 2))
        y = int((altura_tela / 2) - (altura / 2))

        self.geometry(f"{largura}x{altura}+{x}+{y}")
        self.resizable(False, False)

        self.configure(fg_color="#0f0f0f")

        frame = ctk.CTkFrame(self, fg_color='transparent')
        frame.pack(pady=10)

        self.label_user = ctk.CTkLabel(frame, text="Username")
        self.label_user.grid(row=0, column=0, sticky="w")

        self.user_entry = ctk.CTkEntry(frame, width=250)
        self.user_entry.grid(row=1, column=0, pady=5)

        self.label_pass = ctk.CTkLabel(frame, text="Password")
        self.label_pass.grid(row=2, column=0, sticky="w", pady=(15, 0))

        self.pass_entry = ctk.CTkEntry(frame, width=250, show="*")
        self.pass_entry.grid(row=3, column=0, pady=5)

        self.result_label = ctk.CTkLabel(self, text="")
        self.result_label.pack(pady=10)

        self.login_button = ctk.CTkButton(self, text="Login", command=self.validar, fg_color='#8D0000', hover_color='#5a0000')
        self.login_button.pack(pady=10)


    def validar(self):
        user = self.user_entry.get()
        senha = self.pass_entry.get()

        if user == "Ghost" and senha == "1234":
            self.result_label.configure(text="Login Aprovado", text_color="green")
            self.after(500, self.abrir_painel)
        else:
            self.result_label.configure(text="Login inválido", text_color="red")

    def abrir_painel(self):
        self.destroy()
        painel = MainPanel()
        painel.mainloop()


if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()