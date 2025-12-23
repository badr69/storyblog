from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

output_pdf = "projet_covoiturage.pdf"
c = canvas.Canvas(output_pdf, pagesize=A4)
width, height = A4

project_dir = "."  # si le script est à la racine du projet
page_number = 1

def add_page_number(c, page_number):
    c.setFont("Helvetica", 8)
    c.drawRightString(width - 30, 20, f"Page {page_number}")

# Parcourt tous les fichiers
for root, _, files in os.walk(project_dir):
    for file in sorted(files):  # trie les fichiers pour un ordre clair
        if file.endswith((".py", ".html", ".css", ".js")):
            path = os.path.join(root, file)
            c.showPage()  # nouvelle page pour chaque fichier
            c.setFont("Courier-Bold", 10)
            c.drawString(30, height - 30, f"=== {path} ===")
            y = height - 50

            try:
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    lines = f.readlines()
                    if not lines:
                        c.setFont("Courier", 8)
                        c.drawString(30, y, "<fichier vide>")
                    for line in lines:
                        if y < 40:
                            add_page_number(c, page_number)
                            page_number += 1
                            c.showPage()
                            c.setFont("Courier-Bold", 10)
                            c.drawString(30, height - 30, f"=== {path} ===")
                            y = height - 50
                            c.setFont("Courier", 8)
                        c.setFont("Courier", 8)
                        c.drawString(30, y, line.rstrip())
                        y -= 10
            except Exception as e:
                c.setFont("Courier", 8)
                c.drawString(30, y, f"Erreur lecture fichier: {e}")

            add_page_number(c, page_number)
            page_number += 1

c.save()
print(f"✅ Tous les fichiers exportés dans {output_pdf}")
