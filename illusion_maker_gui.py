import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from os import path, listdir

class IllusionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Criador de Ilusão de Ótica")
        self.root.geometry("500x300")

        self.folder_path = ""
        self.saved_image_name = "! illusion image.png"

        # Setup UI
        self.setup_ui()

    def setup_ui(self):
        # Frame for better organization
        main_frame = tk.Frame(self.root, padx=10, pady=10)
        main_frame.pack(expand=True, fill=tk.BOTH)

        # Button to select folder
        select_folder_btn = tk.Button(main_frame, text="Selecionar Pasta", command=self.select_folder)
        select_folder_btn.pack(pady=10)

        # Label to show selected path
        self.path_label = tk.Label(main_frame, text="Nenhuma pasta selecionada", wraplength=480)
        self.path_label.pack(pady=5)

        # Button to create the illusion
        create_illusion_btn = tk.Button(main_frame, text="Criar Ilusão", command=self.create_illusion)
        create_illusion_btn.pack(pady=10)

        # Status label
        self.status_label = tk.Label(main_frame, text="", fg="blue")
        self.status_label.pack(pady=5)

    def select_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.folder_path = folder_selected
            self.path_label.config(text=f"Pasta Selecionada: {self.folder_path}")
        else:
            self.path_label.config(text="Nenhuma pasta selecionada")

    def create_illusion(self):
        if not self.folder_path:
            messagebox.showerror("Erro", "Por favor, selecione uma pasta primeiro.")
            return

        self.status_label.config(text="Processando...", fg="blue")
        self.root.update_idletasks()

        try:
            paths = listdir(self.folder_path)

            # Remove the final image from the list if it exists
            if self.saved_image_name in paths:
                paths.remove(self.saved_image_name)

            images = []
            for p in paths:
                absolute_path = path.join(self.folder_path, p)
                if path.isdir(absolute_path):
                    raise ValueError("A pasta deve conter apenas imagens.")
                images.append(Image.open(absolute_path))

            if not images:
                raise ValueError("Nenhuma imagem encontrada na pasta.")

            # Check if images are all the same size
            first_image_size = images[0].size
            for i, img in enumerate(images[1:], 1):
                if img.size != first_image_size:
                    raise ValueError(f"A imagem {i+1} tem um tamanho diferente.")

            # Create the illusion
            self.make_photo(images, path.join(self.folder_path, self.saved_image_name))

        except ValueError as e:
            self.status_label.config(text=f"Erro: {e}", fg="red")
            messagebox.showerror("Erro de Validação", str(e))
        except Exception as e:
            self.status_label.config(text=f"Erro: {e}", fg="red")
            messagebox.showerror("Erro Inesperado", f"Ocorreu um erro: {e}")

    def make_photo(self, images, final_path):
        pixels = [img.load() for img in images]
        base_image = images[0]

        image_index = 0
        for x in range(base_image.size[0]):
            for y in range(base_image.size[1]):
                pixels[0][x, y] = pixels[image_index][x, y]

            image_index = (image_index + 1) % len(images)

        base_image.save(final_path)
        success_message = f"Imagem salva em: {final_path}"
        self.status_label.config(text=success_message, fg="green")
        messagebox.showinfo("Sucesso", success_message)

if __name__ == "__main__":
    root = tk.Tk()
    app = IllusionApp(root)
    root.mainloop()
