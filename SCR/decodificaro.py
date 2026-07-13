import tkinter as tk
from tkinter import filedialog, messagebox
import re

INSTRUCCIONES = {
    'ADD':  {'tipo': 'R', 'op': '000000', 'funct': '100000'},
    'SUB':  {'tipo': 'R', 'op': '000000', 'funct': '100010'},
    'AND':  {'tipo': 'R', 'op': '000000', 'funct': '100100'},
    'OR':   {'tipo': 'R', 'op': '000000', 'funct': '100101'},
    'SLT':  {'tipo': 'R', 'op': '000000', 'funct': '101010'},
    'NOP':  {'tipo': 'NOP'},
    'ADDI': {'tipo': 'I', 'op': '001000'},
    'ANDI': {'tipo': 'I', 'op': '001100'},
    'ORI':  {'tipo': 'I', 'op': '001101'},
    'SLTI': {'tipo': 'I', 'op': '001010'},
    'BEQ':  {'tipo': 'I', 'op': '000100'},
    'LW':   {'tipo': 'I', 'op': '100011'},
    'SW':   {'tipo': 'I', 'op': '101011'},
    'J':    {'tipo': 'J', 'op': '000010'}
}

class DecodificadorMIPS:
    def __init__(self, root):
        self.root = root
        self.root.title("Decodificador MIPS32")
        
        self.frame_controles = tk.Frame(root)
        self.frame_controles.pack(pady=10)
        
        self.btn_cargar = tk.Button(self.frame_controles, text="Cargar ASM", command=self.cargar_archivo)
        self.btn_cargar.pack(side=tk.LEFT, padx=5)
        
        self.btn_decodificar = tk.Button(self.frame_controles, text="Decodificar a Binario", command=self.decodificar)
        self.btn_decodificar.pack(side=tk.LEFT, padx=5)
        
        self.btn_guardar = tk.Button(self.frame_controles, text="Guardar (.txt / .bin)", command=self.guardar_archivo, state=tk.DISABLED)
        self.btn_guardar.pack(side=tk.LEFT, padx=5)
        
        self.lbl_in = tk.Label(root, text="Editor de Código ASM:")
        self.lbl_in.pack()
        self.txt_entrada = tk.Text(root, height=12, width=70)
        self.txt_entrada.pack(pady=5)
        
        self.lbl_out = tk.Label(root, text="Memoria de Instrucciones (Binario MIPS32):")
        self.lbl_out.pack()
        self.txt_salida = tk.Text(root, height=12, width=70, state=tk.DISABLED)
        self.txt_salida.pack(pady=5)
        
        self.binarios = []

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos ASM/TXT", "*.asm *.txt"), ("Todos", "*.*")])
        if ruta:
            try:
                with open(ruta, 'r', encoding='utf-8') as f:
                    contenido = f.read()
                self.txt_entrada.delete(1.0, tk.END)
                self.txt_entrada.insert(tk.END, contenido)
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def validar_registro(self, reg):
        reg = reg.replace('$', '').strip().lower()
        alias = {
            'zero': 0, 'at': 1, 'v0': 2, 'v1': 3,
            'a0': 4, 'a1': 5, 'a2': 6, 'a3': 7,
            't0': 8, 't1': 9, 't2': 10, 't3': 11, 't4': 12, 't5': 13, 't6': 14, 't7': 15,
            's0': 16, 's1': 17, 's2': 18, 's3': 19, 's4': 20, 's5': 21, 's6': 22, 's7': 23,
            't8': 24, 't9': 25, 'k0': 26, 'k1': 27,
            'gp': 28, 'sp': 29, 'fp': 30, 'ra': 31
        }
        if reg in alias:
            return alias[reg]
        if reg.isdigit() and 0 <= int(reg) <= 31:
            return int(reg)
        return -1

    def parsear_inmediato(self, imm):
        try:
            val = int(imm, 0)
            if val < 0:
                val = (1 << 16) + val
            return format(val & 0xFFFF, '016b')
        except ValueError:
            return None

    def decodificar(self):
        texto = self.txt_entrada.get(1.0, tk.END).strip()
        if not texto:
            messagebox.showwarning("Advertencia", "El editor está vacío.")
            return
            
        lineas = texto.split('\n')
        self.binarios = []
        texto_salida = ""
        
        for num_linea, linea in enumerate(lineas, 1):
            linea_limpia = linea.split('#')[0].strip()
            if not linea_limpia:
                continue
                
            tokens = [t for t in re.split(r'[\s,()]+', linea_limpia) if t]
            if not tokens:
                continue
                
            operacion = tokens[0].upper()
            
            if operacion not in INSTRUCCIONES:
                messagebox.showerror("Error de Sintaxis", f"Línea {num_linea}: Instrucción '{operacion}' no soportada.")
                return
                
            info = INSTRUCCIONES[operacion]
            
            try:
                if info['tipo'] == 'NOP':
                    binario = "00000000000000000000000000000000"
                    
                elif info['tipo'] == 'R':
                    if len(tokens) != 4:
                        raise ValueError("Se requieren 3 operandos")
                        
                    rd_val = self.validar_registro(tokens[1])
                    rs_val = self.validar_registro(tokens[2])
                    rt_val = self.validar_registro(tokens[3])
                    
                    if -1 in (rd_val, rs_val, rt_val):
                        raise ValueError("Registros inválidos")
                        
                    rd = format(rd_val, '05b')
                    rs = format(rs_val, '05b')
                    rt = format(rt_val, '05b')
                    binario = f"{info['op']}{rs}{rt}{rd}00000{info['funct']}"
                    
                elif info['tipo'] == 'I':
                    if operacion in ['LW', 'SW']:
                        if len(tokens) != 4:
                            raise ValueError("Formato debe ser: OP rt, offset(rs)")
                        rt_str, imm_str, rs_str = tokens[1], tokens[2], tokens[3]
                        rs_val = self.validar_registro(rs_str)
                        rt_val = self.validar_registro(rt_str)
                        
                    elif operacion == 'BEQ':
                        if len(tokens) != 4:
                            raise ValueError("Formato debe ser: BEQ rs, rt, offset")
                        rs_str, rt_str, imm_str = tokens[1], tokens[2], tokens[3]
                        rs_val = self.validar_registro(rs_str)
                        rt_val = self.validar_registro(rt_str)
                        
                    else:
                        if len(tokens) != 4:
                            raise ValueError("Se requieren 3 operandos")
                        rt_str, rs_str, imm_str = tokens[1], tokens[2], tokens[3]
                        rs_val = self.validar_registro(rs_str)
                        rt_val = self.validar_registro(rt_str)
                        
                    if rs_val == -1 or rt_val == -1:
                        raise ValueError("Registros inválidos")
                        
                    rt = format(rt_val, '05b')
                    rs = format(rs_val, '05b')
                    imm = self.parsear_inmediato(imm_str)
                    
                    if imm is None:
                        raise ValueError("Inmediato inválido")
                        
                    binario = f"{info['op']}{rs}{rt}{imm}"
                    
                elif info['tipo'] == 'J':
                    if len(tokens) != 2:
                        raise ValueError("Se requiere 1 operando")
                    addr = int(tokens[1], 0)
                    addr_bin = format(addr & 0x3FFFFFF, '026b')
                    binario = f"{info['op']}{addr_bin}"
                    
                self.binarios.append(binario)
                texto_salida += f"{binario}\n"
                
            except ValueError as ve:
                messagebox.showerror("Error de Sintaxis", f"Línea {num_linea}: {str(ve)}")
                return
                
        self.txt_salida.config(state=tk.NORMAL)
        self.txt_salida.delete(1.0, tk.END)
        self.txt_salida.insert(tk.END, texto_salida)
        self.txt_salida.config(state=tk.DISABLED)
        
        if self.binarios:
            self.btn_guardar.config(state=tk.NORMAL)

    def guardar_archivo(self):
        ruta = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Archivo Texto", "*.txt"), ("Archivo Binario", "*.bin")])
        if not ruta:
            return
            
        try:
            if ruta.endswith('.bin'):
                with open(ruta, 'wb') as f:
                    for b in self.binarios:
                        f.write(int(b, 2).to_bytes(4, byteorder='big'))
            else:
                with open(ruta, 'w', encoding='utf-8') as f:
                    for b in self.binarios:
                        f.write(f"{b}\n")
            messagebox.showinfo("Éxito", "Archivo guardado exitosamente.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = DecodificadorMIPS(root)
    root.mainloop()