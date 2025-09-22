import tkinter as tk
from tkinter import ttk, messagebox
import ttkbootstrap as tb
import json
import os

class RelatorioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Sistema de Relatórios - Desenvolvido por Alesandro")
        self.root.geometry("1000x700")


   # (Oculta para proteção do código)


# -------- EXECUTAR APP --------
root = tb.Window(themename="cosmo")
app = RelatorioApp(root)
root.mainloop()
