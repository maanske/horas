import tkinter as tk
import time
import random

class RelogioFogos:
    def __init__(self, root):
        self.root = root
        self.root.title("Relógio com Fogos de Artifício")
        self.root.configure(bg='#121212')  

        self.canvas = tk.Canvas(root, width=400, height=300, bg='#121212', highlightthickness=0)
        self.canvas.pack(pady=20)

        self.label = tk.Label(root, font=('Helvetica', 48), fg='white', bg='#121212')
        self.label.pack()

        self.animando = False

        self.atualiza_relogio()

    def atualiza_relogio(self):
        agora = time.strftime('%H:%M:%S')
        self.label.config(text=agora)

        segundos = int(time.strftime('%S'))

        if segundos % 10 == 0 and not self.animando:
            self.animando = True
            self.fogos(0, [])

        self.root.after(1000, self.atualiza_relogio)

    def fogos(self, passo, particulas):
        if passo == 0:
            self.canvas.delete("all")
            for _ in range(30):
                p = {
                    'x': 200,
                    'y': 150,
                    'vx': random.uniform(-4, 4),
                    'vy': random.uniform(-6, -2),
                    'cor': random.choice(['red', 'orange', 'yellow', 'white', 'cyan', 'magenta','pink', 'blue', 'green', 'purple', 'gold', 'silver', 'lightblue', 'lightgreen'])
                }
                particulas.append(p)

        self.canvas.delete("all")

        nova_lista = []
        for p in particulas:
            p['x'] += p['vx']
            p['y'] += p['vy']
            p['vy'] += 0.3

            raio = 15
            self.canvas.create_oval(p['x'] - raio, p['y'] - raio, p['x'] + raio, p['y'] + raio, fill=p['cor'], outline='')

            if 0 < p['x'] < 400 and 0 < p['y'] < 300:
                nova_lista.append(p)

        if passo < 30 and nova_lista:
            self.root.after(50, lambda: self.fogos(passo + 1, nova_lista))
        else:
            self.canvas.delete("all")
            self.animando = False


if __name__ == "__main__":
    root = tk.Tk()
    app = RelogioFogos(root)
    root.mainloop()
