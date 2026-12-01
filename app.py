import tkinter as tk
from tkinter import ttk, messagebox
import database as db


class SistemaSuporteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestão de Pedidos de Suporte")
        self.root.geometry("820x540")
        self.utilizador_atual = None

        db.inicializar_bd()
        self.mostrar_login()

    def limpar_ecra(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # -------------------- LOGIN & SIGN-IN --------------------
    def mostrar_login(self):
        self.limpar_ecra()
        self.utilizador_atual = None

        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="Iniciar Sessão", font=("Arial", 16, "bold")).pack(pady=(0, 15))

        tk.Label(frame, text="Utilizador:").pack(anchor="w")
        entry_user = tk.Entry(frame, width=30)
        entry_user.pack(pady=(0, 10))

        tk.Label(frame, text="Palavra-passe:").pack(anchor="w")
        entry_pass = tk.Entry(frame, width=30, show="*")
        entry_pass.pack(pady=(0, 15))

        def entrar():
            dados = db.autenticar(entry_user.get(), entry_pass.get())
            if dados:
                self.utilizador_atual = {"id": dados[0], "username": dados[1], "role": dados[2]}
                self.mostrar_painel()
            else:
                messagebox.showerror("Erro", "Credenciais inválidas.")

        tk.Button(frame, text="Entrar", width=25, command=entrar).pack(pady=5)
        tk.Button(
            frame,
            text="Criar Conta (Utilizador Normal)",
            width=25,
            command=self.mostrar_registo,
        ).pack(pady=5)

    def mostrar_registo(self):
        self.limpar_ecra()

        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="Criar Conta Normal", font=("Arial", 16, "bold")).pack(pady=(0, 15))

        tk.Label(frame, text="Novo Utilizador:").pack(anchor="w")
        entry_user = tk.Entry(frame, width=30)
        entry_user.pack(pady=(0, 10))

        tk.Label(frame, text="Palavra-passe:").pack(anchor="w")
        entry_pass = tk.Entry(frame, width=30, show="*")
        entry_pass.pack(pady=(0, 15))

        def registar():
            ok, msg = db.criar_utilizador(entry_user.get(), entry_pass.get(), role="normal")
            if ok:
                messagebox.showinfo("Sucesso", msg)
                self.mostrar_login()
            else:
                messagebox.showerror("Erro", msg)

        tk.Button(frame, text="Registar", width=25, command=registar).pack(pady=5)
        tk.Button(frame, text="Voltar ao Login", width=25, command=self.mostrar_login).pack(pady=5)

    # -------------------- PAINEL PRINCIPAL --------------------
    def mostrar_painel(self):
        self.limpar_ecra()
        role = self.utilizador_atual["role"]
        username = self.utilizador_atual["username"]

        # Barra superior
        top_bar = tk.Frame(self.root, bg="#e9ecef", padx=15, pady=10)
        top_bar.pack(fill="x")

        tk.Label(
            top_bar,
            text=f"Utilizador: {username}  |  Perfil: {role.upper()}",
            bg="#e9ecef",
            font=("Arial", 10, "bold"),
        ).pack(side="left")

        tk.Button(top_bar, text="Terminar Sessão", command=self.mostrar_login).pack(side="right")

        if role == "admin":
            self._painel_admin()
        else:
            self._painel_tickets(role)

    # -------------------- PAINEL ADMIN --------------------
    def _painel_admin(self):
        container = tk.Frame(self.root, padx=20, pady=15)
        container.pack(fill="both", expand=True)

        form = tk.LabelFrame(container, text="Criar Conta de Técnico", padx=10, pady=10)
        form.pack(fill="x", pady=(0, 15))

        tk.Label(form, text="Utilizador:").grid(row=0, column=0, padx=5, pady=5)
        entry_tec_user = tk.Entry(form, width=22)
        entry_tec_user.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form, text="Palavra-passe:").grid(row=0, column=2, padx=5, pady=5)
        entry_tec_pass = tk.Entry(form, width=22, show="*")
        entry_tec_pass.grid(row=0, column=3, padx=5, pady=5)

        def adicionar_tecnico():
            ok, msg = db.criar_utilizador(entry_tec_user.get(), entry_tec_pass.get(), role="tecnico")
            if ok:
                entry_tec_user.delete(0, tk.END)
                entry_tec_pass.delete(0, tk.END)
                atualizar_lista()
                messagebox.showinfo("Sucesso", msg)
            else:
                messagebox.showerror("Erro", msg)

        tk.Button(form, text="Criar Técnico", command=adicionar_tecnico).grid(
            row=0, column=4, padx=10, pady=5
        )

        # Lista de técnicos existentes
        tk.Label(container, text="Técnicos Registados:", font=("Arial", 11, "bold")).pack(anchor="w")
        tree = ttk.Treeview(container, columns=("ID", "Utilizador"), show="headings", height=12)
        tree.heading("ID", text="ID")
        tree.heading("Utilizador", text="Utilizador")
        tree.column("ID", width=60, anchor="center")
        tree.column("Utilizador", width=250)
        tree.pack(fill="both", expand=True, pady=5)

        def atualizar_lista():
            for item in tree.get_children():
                tree.delete(item)
            for tec in db.listar_tecnicos():
                tree.insert("", tk.END, values=tec)

        atualizar_lista()

    # -------------------- PAINEL UTILIZADOR / TÉCNICO --------------------
    def _painel_tickets(self, role):
        container = tk.Frame(self.root, padx=20, pady=10)
        container.pack(fill="both", expand=True)

        # Formulário para abrir ticket (Normal e Técnico)
        form = tk.LabelFrame(container, text="Abrir Novo Ticket", padx=10, pady=8)
        form.pack(fill="x", pady=(0, 10))

        tk.Label(form, text="Título:").grid(row=0, column=0, sticky="w", padx=5)
        entry_titulo = tk.Entry(form, width=35)
        entry_titulo.grid(row=0, column=1, padx=5, pady=3)

        tk.Label(form, text="Prioridade:").grid(row=0, column=2, sticky="w", padx=5)
        combo_prio = ttk.Combobox(form, values=["Baixa", "Média", "Alta"], state="readonly", width=12)
        combo_prio.set("Média")
        combo_prio.grid(row=0, column=3, padx=5, pady=3)

        tk.Label(form, text="Descrição:").grid(row=1, column=0, sticky="w", padx=5)
        entry_desc = tk.Entry(form, width=58)
        entry_desc.grid(row=1, column=1, columnspan=3, sticky="w", padx=5, pady=3)

        def submeter_ticket():
            ok, msg = db.criar_ticket(
                entry_titulo.get(),
                entry_desc.get(),
                combo_prio.get(),
                self.utilizador_atual["username"],
            )
            if ok:
                entry_titulo.delete(0, tk.END)
                entry_desc.delete(0, tk.END)
                combo_prio.set("Média")
                carregar_tickets()
                messagebox.showinfo("Sucesso", msg)
            else:
                messagebox.showerror("Erro", msg)

        tk.Button(form, text="Criar Ticket", command=submeter_ticket).grid(
            row=0, column=4, rowspan=2, padx=10
        )

        # Tabela de tickets
        colunas = ("ID", "Título", "Prioridade", "Estado", "Criado Por", "Data")
        tree = ttk.Treeview(container, columns=colunas, show="headings", height=10)
        for col in colunas:
            tree.heading(col, text=col)

        tree.column("ID", width=45, anchor="center")
        tree.column("Título", width=230)
        tree.column("Prioridade", width=85, anchor="center")
        tree.column("Estado", width=95, anchor="center")
        tree.column("Criado Por", width=110, anchor="center")
        tree.column("Data", width=125, anchor="center")
        tree.pack(fill="both", expand=True, pady=5)

        descricoes = {}
        lbl_detalhe = tk.Label(
            container, text="Seleciona um ticket para ver a descrição.", anchor="w", fg="#333"
        )
        lbl_detalhe.pack(fill="x", pady=(0, 5))

        def ao_selecionar(_event):
            sel = tree.selection()
            if sel:
                ticket_id = tree.item(sel[0])["values"][0]
                lbl_detalhe.config(text=f"Descrição (#{ticket_id}): {descricoes.get(ticket_id, '')}")

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def carregar_tickets():
            descricoes.clear()
            for item in tree.get_children():
                tree.delete(item)
            tickets = db.listar_tickets(self.utilizador_atual["username"], role)
            for t in tickets:
                descricoes[t[0]] = t[6]
                tree.insert("", tk.END, values=t[:6])

        # Ações exclusivas do Técnico
        if role == "tecnico":
            acoes = tk.Frame(container)
            acoes.pack(fill="x", pady=5)

            def alterar_estado(novo_estado):
                sel = tree.selection()
                if not sel:
                    messagebox.showwarning("Aviso", "Seleciona primeiro um ticket na tabela.")
                    return
                ticket_id = tree.item(sel[0])["values"][0]
                db.atualizar_estado_ticket(ticket_id, novo_estado)
                carregar_tickets()

            tk.Button(
                acoes, text="Resolver Ticket", command=lambda: alterar_estado("Resolvido")
            ).pack(side="left", padx=(0, 8))
            tk.Button(
                acoes, text="Fechar Ticket", command=lambda: alterar_estado("Fechado")
            ).pack(side="left", padx=8)
            tk.Button(
                acoes, text="Cancelar Ticket", command=lambda: alterar_estado("Cancelado")
            ).pack(side="left", padx=8)

        carregar_tickets()


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaSuporteApp(root)
    root.mainloop()