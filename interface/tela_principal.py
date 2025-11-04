import tkinter as tk
from tkinter import ttk, messagebox
from .styles import apply_style, COLORS, FONTS
from app.sistema_pet import SistemaPET
from domain.status import StatusPet

class TelaPrincipal(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=20)
        self.sistema = SistemaPET()
        apply_style(master)
        master.title("Sistema Controle de PETs")
        master.geometry("1080x700")

        # Header
        header = tk.Canvas(self, height=140, highlightthickness=0, bd=0)
        header.pack(fill="x")
        for i in range(140):
            ratio = i/140
            r = int(12 + (62-12)*ratio); g = int(147 + (208-147)*ratio); b = int(162 + (214-162)*ratio)
            header.create_line(0,i,1400,i,fill=f"#{r:02x}{g:02x}{b:02x}")
        header.create_text(40,60,anchor="w",text="Sistema Controle de PETs",font=FONTS["h1"],fill="white")
        header.create_text(40,100,anchor="w",text="Gerencie Donos, Pets e Status",font=("Segoe UI",12),fill="#e8feff")

        # Ações (uma linha)
        actions = ttk.Frame(self); actions.pack(pady=16)
        add = lambda text, cmd: ttk.Button(actions, text=text, style="Primary.TButton", command=cmd)
        add("Cadastrar Dono 👤", self.cadastrar_dono).grid(row=0,column=0,padx=6,pady=6)
        add("Editar Dono ✏️", self.editar_dono).grid(row=0,column=1,padx=6,pady=6)
        add("Excluir Dono ❌", self.excluir_dono).grid(row=0,column=2,padx=6,pady=6)
        add("Cadastrar Pet 🐶", self.cadastrar_pet).grid(row=0,column=3,padx=6,pady=6)
        add("Listar Pets 📄", self.atualizar_lista).grid(row=0,column=4,padx=6,pady=6)
        add("Atualizar Status 🔄", self.atualizar_status).grid(row=0,column=5,padx=6,pady=6)

        # Total e lista
        self.lbl_total = ttk.Label(self, text=f"Total de PETs cadastrados: {self.sistema.contar()}", font=FONTS["h2"], foreground=COLORS["fg"], background=COLORS["bg"])
        self.lbl_total.pack(anchor="w", pady=(10,5))

        ttk.Label(self, text="Pets cadastrados:", font=FONTS["h2"], foreground=COLORS["fg"], background=COLORS["bg"]).pack(anchor="w")

        list_frame = ttk.Frame(self); list_frame.pack(fill="both", expand=True)
        self.txt_lista = tk.Text(list_frame, height=18, bg=COLORS["white"], fg=COLORS["fg"], font=FONTS["p"], borderwidth=0, highlightthickness=1, highlightbackground=COLORS["primary_dark"])
        self.txt_lista.pack(side="left", fill="both", expand=True, pady=(0,10))
        scroll = ttk.Scrollbar(list_frame, command=self.txt_lista.yview); scroll.pack(side="right", fill="y")
        self.txt_lista.configure(yscrollcommand=scroll.set)
        self.atualizar_lista()

    # --- Dono ---
    def cadastrar_dono(self):
        win = tk.Toplevel(self); win.title("Cadastrar Dono")
        labels = ["Nome", "CPF", "Contato"]; entries = []
        for i,lb in enumerate(labels):
            ttk.Label(win, text=lb + ":").grid(row=i, column=0, padx=6, pady=6, sticky="e")
            e = ttk.Entry(win, width=30); e.grid(row=i, column=1, padx=6, pady=6); entries.append(e)
        def salvar():
            try:
                self.sistema.cadastrar_dono(entries[0].get(), entries[1].get(), entries[2].get())
                messagebox.showinfo("Sucesso", "Dono cadastrado!"); win.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))
        ttk.Button(win, text="Salvar", style="Primary.TButton", command=salvar).grid(row=len(labels), column=0, columnspan=2, pady=10)

    def editar_dono(self):
        ask = tk.Toplevel(self); ask.title("Editar Dono — selecionar")
        ttk.Label(ask, text="Nome atual do Dono:").grid(row=0, column=0, padx=6, pady=6, sticky="e")
        nome_atual = ttk.Entry(ask, width=28); nome_atual.grid(row=0, column=1, padx=6, pady=6)
        def continuar():
            dono = self.sistema._buscar_dono_por_nome(nome_atual.get())
            if not dono:
                messagebox.showerror("Erro", "Dono não encontrado."); return
            ask.destroy()
            win = tk.Toplevel(self); win.title("Editar Dono")
            ttk.Label(win, text="Novo Nome:").grid(row=0,column=0,padx=6,pady=6,sticky="e")
            ttk.Label(win, text="Novo CPF:").grid(row=1,column=0,padx=6,pady=6,sticky="e")
            ttk.Label(win, text="Novo Contato:").grid(row=2,column=0,padx=6,pady=6,sticky="e")
            e_nome = ttk.Entry(win, width=30); e_nome.insert(0, dono.nome); e_nome.grid(row=0,column=1,padx=6,pady=6)
            e_cpf = ttk.Entry(win, width=30); e_cpf.insert(0, dono.cpf); e_cpf.grid(row=1,column=1,padx=6,pady=6)
            e_cont = ttk.Entry(win, width=30); e_cont.insert(0, dono.contato); e_cont.grid(row=2,column=1,padx=6,pady=6)
            def salvar():
                try:
                    self.sistema.editar_dono(nome_atual.get(), e_nome.get(), e_cpf.get(), e_cont.get())
                    messagebox.showinfo("Sucesso", "Dono atualizado!")
                    self.atualizar_lista()
                    win.destroy()
                except Exception as e:
                    messagebox.showerror("Erro", str(e))
            ttk.Button(win, text="Salvar Alterações", style="Primary.TButton", command=salvar).grid(row=3,column=0,columnspan=2,pady=10)
        ttk.Button(ask, text="Continuar", style="Primary.TButton", command=continuar).grid(row=1, column=0, columnspan=2, pady=8)

    def excluir_dono(self):
        ask = tk.Toplevel(self); ask.title("Excluir Dono")
        ttk.Label(ask, text="Nome do Dono:").grid(row=0, column=0, padx=6, pady=6, sticky="e")
        nome = ttk.Entry(ask, width=28); nome.grid(row=0, column=1, padx=6, pady=6)
        def confirmar():
            if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este Dono?\nTodos os PETs vinculados também serão removidos."):
                try:
                    self.sistema.excluir_dono(nome.get())
                    messagebox.showinfo("Sucesso", "Dono excluído!")
                    self.lbl_total.config(text=f"Total de PETs cadastrados: {self.sistema.contar()}")
                    self.atualizar_lista()
                    ask.destroy()
                except Exception as e:
                    messagebox.showerror("Erro", str(e))
        ttk.Button(ask, text="Excluir", style="Primary.TButton", command=confirmar).grid(row=1, column=0, columnspan=2, pady=8)

    # --- Pet ---
    def cadastrar_pet(self):
        win = tk.Toplevel(self); win.title("Cadastrar Pet")
        ttk.Label(win, text="Nome:").grid(row=0,column=0,padx=6,pady=6,sticky="e")
        ttk.Label(win, text="Espécie:").grid(row=1,column=0,padx=6,pady=6,sticky="e")
        ttk.Label(win, text="Idade:").grid(row=2,column=0,padx=6,pady=6,sticky="e")
        ttk.Label(win, text="Dono (nome):").grid(row=3,column=0,padx=6,pady=6,sticky="e")
        nome=tk.Entry(win); especie=tk.Entry(win); idade=tk.Entry(win); dono=tk.Entry(win)
        nome.grid(row=0,column=1,padx=6,pady=6); especie.grid(row=1,column=1,padx=6,pady=6); idade.grid(row=2,column=1,padx=6,pady=6); dono.grid(row=3,column=1,padx=6,pady=6)
        def salvar():
            try:
                self.sistema.adicionar_pet(nome.get(), especie.get(), idade.get(), dono.get())
                self.lbl_total.config(text=f"Total de PETs cadastrados: {self.sistema.contar()}")
                self.atualizar_lista()
                messagebox.showinfo("Sucesso", "Pet cadastrado!")
                win.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))
        ttk.Button(win, text="Salvar", style="Primary.TButton", command=salvar).grid(row=4,column=0,columnspan=2,pady=10)

    def atualizar_status(self):
        win = tk.Toplevel(self); win.title("Atualizar Status do Pet")
        ttk.Label(win, text="Nome do Pet:").grid(row=0,column=0,padx=6,pady=6,sticky="e")
        nome = ttk.Entry(win, width=28); nome.grid(row=0,column=1,padx=6,pady=6)
        ttk.Label(win, text="Novo status:").grid(row=1,column=0,padx=6,pady=6,sticky="e")
        status_var = tk.StringVar(value=StatusPet.AGUARDANDO)
        status_combo = ttk.Combobox(win, textvariable=status_var, values=[StatusPet.AGUARDANDO, StatusPet.EM_CONSULTA, StatusPet.ATENDIDO], state="readonly", width=26)
        status_combo.grid(row=1,column=1,padx=6,pady=6)
        def salvar():
            try:
                self.sistema.atualizar_status(nome.get(), status_var.get())
                self.atualizar_lista()
                messagebox.showinfo("Sucesso", "Status atualizado!")
                win.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))
        ttk.Button(win, text="Salvar", style="Primary.TButton", command=salvar).grid(row=2,column=0,columnspan=2,pady=10)

    # --- Utilitário ---
    def atualizar_lista(self):
        pets = self.sistema.listar_pets()
        self.txt_lista.delete("1.0", tk.END)
        if not pets:
            self.txt_lista.insert(tk.END, "Nenhum pet cadastrado.")
        else:
            for i, p in enumerate(pets, 1):
                dono_str = f" | Dono: {p.dono}" if p.dono else ""
                self.txt_lista.insert(tk.END, f"{i}. {p.nome} | {p.especie} | {p.idade} | {p.status}{dono_str}\n")

def executar_app():
    root = tk.Tk()
    app = TelaPrincipal(root)
    app.pack(fill="both", expand=True)
    root.mainloop()
