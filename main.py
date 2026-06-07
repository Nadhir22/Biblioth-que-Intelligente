import customtkinter as ctk
from tkinter import messagebox
from database import *
from chatbot import ask_chatbot

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("1000x650")
app.title("📚 Bibliothèque Intelligente")
app.resizable(False, False)

STATUTS = ["disponible", "emprunté", "réservé"]
CATEGORIES = ["Roman", "Science", "Histoire", "Informatique", "Philosophie", "Art", "Autre"]

# ================= TABS =================
tabview = ctk.CTkTabview(app, width=980, height=620)
tabview.pack(padx=10, pady=10)

tabview.add("📋 Tous les Livres")
tabview.add("➕ Ajouter")
tabview.add("✏️ Modifier")
tabview.add("🗑️ Supprimer")
tabview.add("🔍 Rechercher")
tabview.add("🤖 Chatbot")


# ===================================================
# TAB 1 — AFFICHER TOUS LES LIVRES
# ===================================================
tab1 = tabview.tab("📋 Tous les Livres")

ctk.CTkLabel(tab1, text="Liste de tous les livres", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

cols_label = ctk.CTkFrame(tab1, fg_color="#1e1e2e")
cols_label.pack(fill="x", padx=10)

headers = ["ID", "Titre", "Auteur", "Catégorie", "Année", "Qté Disponible", "Statut"]
widths   = [40,   200,    160,      120,          60,      110,              100]
for h, w in zip(headers, widths):
    ctk.CTkLabel(cols_label, text=h, width=w, font=ctk.CTkFont(weight="bold"),
                 anchor="w").pack(side="left", padx=3)

list_box = ctk.CTkTextbox(tab1, width=940, height=440, font=ctk.CTkFont(family="Courier", size=12))
list_box.pack(padx=10, pady=5)

def afficher():
    list_box.delete("1.0", "end")
    livres = afficher_livres()
    if not livres:
        list_box.insert("end", "  Aucun livre enregistré.\n")
        return
    for l in livres:
        statut_icon = "🟢" if l[6] == "disponible" else ("🔴" if l[6] == "emprunté" else "🟡")
        list_box.insert("end",
            f"  {str(l[0]):<6} {l[1]:<22} {l[2]:<18} {l[3]:<14} {l[4]:<8} {str(l[5]):<14} {statut_icon} {l[6]}\n")

ctk.CTkButton(tab1, text="🔄 Actualiser", command=afficher, width=160).pack(pady=5)


# ===================================================
# TAB 2 — AJOUTER UN LIVRE
# ===================================================
tab2 = tabview.tab("➕ Ajouter")

ctk.CTkLabel(tab2, text="Ajouter un nouveau livre", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

add_frame = ctk.CTkFrame(tab2)
add_frame.pack(pady=10, padx=40, fill="x")

def make_row(parent, label, row):
    ctk.CTkLabel(parent, text=label, width=160, anchor="e").grid(row=row, column=0, padx=10, pady=8)

make_row(add_frame, "Titre *", 0)
add_titre = ctk.CTkEntry(add_frame, placeholder_text="Ex: Le Petit Prince", width=350)
add_titre.grid(row=0, column=1, padx=10, pady=8)

make_row(add_frame, "Auteur *", 1)
add_auteur = ctk.CTkEntry(add_frame, placeholder_text="Ex: Antoine de Saint-Exupéry", width=350)
add_auteur.grid(row=1, column=1, padx=10, pady=8)

make_row(add_frame, "Catégorie", 2)
add_categorie = ctk.CTkComboBox(add_frame, values=CATEGORIES, width=350)
add_categorie.grid(row=2, column=1, padx=10, pady=8)

make_row(add_frame, "Année de publication", 3)
add_annee = ctk.CTkEntry(add_frame, placeholder_text="Ex: 2001", width=350)
add_annee.grid(row=3, column=1, padx=10, pady=8)

make_row(add_frame, "Quantité disponible", 4)
add_quantite = ctk.CTkEntry(add_frame, placeholder_text="Ex: 5", width=350)
add_quantite.grid(row=4, column=1, padx=10, pady=8)

make_row(add_frame, "Statut", 5)
add_statut = ctk.CTkComboBox(add_frame, values=STATUTS, width=350)
add_statut.set("disponible")
add_statut.grid(row=5, column=1, padx=10, pady=8)

add_msg = ctk.CTkLabel(tab2, text="", text_color="green")
add_msg.pack()

def ajouter():
    titre  = add_titre.get().strip()
    auteur = add_auteur.get().strip()
    if not titre or not auteur:
        add_msg.configure(text="❌ Titre et Auteur sont obligatoires.", text_color="red")
        return
    try:
        annee    = int(add_annee.get()) if add_annee.get() else 0
        quantite = int(add_quantite.get()) if add_quantite.get() else 0
    except ValueError:
        add_msg.configure(text="❌ Année et Quantité doivent être des nombres.", text_color="red")
        return

    ajouter_livre(titre, auteur, add_categorie.get(), annee, quantite, add_statut.get())
    add_msg.configure(text=f"✅ Livre « {titre} » ajouté avec succès !", text_color="green")
    for e in [add_titre, add_auteur, add_annee, add_quantite]:
        e.delete(0, "end")
    add_statut.set("disponible")
    afficher()

ctk.CTkButton(tab2, text="➕ Ajouter le livre", command=ajouter,
              width=200, height=40, font=ctk.CTkFont(size=14)).pack(pady=15)


# ===================================================
# TAB 3 — MODIFIER UN LIVRE
# ===================================================
tab3 = tabview.tab("✏️ Modifier")

ctk.CTkLabel(tab3, text="Modifier un livre existant", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

search_mod_frame = ctk.CTkFrame(tab3)
search_mod_frame.pack(pady=5)

ctk.CTkLabel(search_mod_frame, text="ID du livre :").pack(side="left", padx=5)
mod_id_entry = ctk.CTkEntry(search_mod_frame, placeholder_text="Ex: 3", width=100)
mod_id_entry.pack(side="left", padx=5)

mod_msg = ctk.CTkLabel(tab3, text="", text_color="gray")
mod_msg.pack()

mod_frame = ctk.CTkFrame(tab3)
mod_frame.pack(pady=5, padx=40, fill="x")

make_row(mod_frame, "Titre *", 0)
mod_titre = ctk.CTkEntry(mod_frame, width=350)
mod_titre.grid(row=0, column=1, padx=10, pady=6)

make_row(mod_frame, "Auteur *", 1)
mod_auteur = ctk.CTkEntry(mod_frame, width=350)
mod_auteur.grid(row=1, column=1, padx=10, pady=6)

make_row(mod_frame, "Catégorie", 2)
mod_categorie = ctk.CTkComboBox(mod_frame, values=CATEGORIES, width=350)
mod_categorie.grid(row=2, column=1, padx=10, pady=6)

make_row(mod_frame, "Année de publication", 3)
mod_annee = ctk.CTkEntry(mod_frame, width=350)
mod_annee.grid(row=3, column=1, padx=10, pady=6)

make_row(mod_frame, "Quantité disponible", 4)
mod_quantite = ctk.CTkEntry(mod_frame, width=350)
mod_quantite.grid(row=4, column=1, padx=10, pady=6)

make_row(mod_frame, "Statut", 5)
mod_statut = ctk.CTkComboBox(mod_frame, values=STATUTS, width=350)
mod_statut.grid(row=5, column=1, padx=10, pady=6)

def charger_livre():
    book_id = mod_id_entry.get().strip()
    if not book_id:
        mod_msg.configure(text="❌ Entrez un ID.", text_color="red")
        return
    livre = get_livre_by_id(int(book_id))
    if not livre:
        mod_msg.configure(text="❌ Aucun livre trouvé avec cet ID.", text_color="red")
        return
    mod_msg.configure(text=f"✅ Livre chargé : {livre[1]}", text_color="green")
    mod_titre.delete(0, "end");    mod_titre.insert(0, livre[1])
    mod_auteur.delete(0, "end");   mod_auteur.insert(0, livre[2])
    mod_categorie.set(livre[3])
    mod_annee.delete(0, "end");    mod_annee.insert(0, str(livre[4]))
    mod_quantite.delete(0, "end"); mod_quantite.insert(0, str(livre[5]))
    mod_statut.set(livre[6])

def modifier():
    book_id = mod_id_entry.get().strip()
    if not book_id:
        mod_msg.configure(text="❌ Entrez un ID.", text_color="red")
        return
    try:
        modifier_livre(
            int(book_id),
            mod_titre.get(), mod_auteur.get(), mod_categorie.get(),
            int(mod_annee.get()), int(mod_quantite.get()), mod_statut.get()
        )
        mod_msg.configure(text="✅ Livre modifié avec succès !", text_color="green")
        afficher()
    except ValueError:
        mod_msg.configure(text="❌ Année et Quantité doivent être des nombres.", text_color="red")

btn_mod_frame = ctk.CTkFrame(tab3)
btn_mod_frame.pack(pady=10)
ctk.CTkButton(btn_mod_frame, text="🔎 Charger", command=charger_livre, width=160).pack(side="left", padx=10)
ctk.CTkButton(btn_mod_frame, text="💾 Enregistrer", command=modifier,
              width=160, fg_color="green").pack(side="left", padx=10)


# ===================================================
# TAB 4 — SUPPRIMER UN LIVRE
# ===================================================
tab4 = tabview.tab("🗑️ Supprimer")

ctk.CTkLabel(tab4, text="Supprimer un livre", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20)

del_frame = ctk.CTkFrame(tab4)
del_frame.pack(pady=10)

ctk.CTkLabel(del_frame, text="ID du livre à supprimer :").pack(side="left", padx=10)
del_id_entry = ctk.CTkEntry(del_frame, placeholder_text="Ex: 2", width=120)
del_id_entry.pack(side="left", padx=5)

del_info = ctk.CTkLabel(tab4, text="", font=ctk.CTkFont(size=13))
del_info.pack(pady=10)

del_msg = ctk.CTkLabel(tab4, text="", text_color="gray")
del_msg.pack()

def preview_delete():
    book_id = del_id_entry.get().strip()
    if not book_id:
        del_info.configure(text="❌ Entrez un ID.", text_color="red")
        return
    livre = get_livre_by_id(int(book_id))
    if not livre:
        del_info.configure(text="❌ Aucun livre trouvé avec cet ID.", text_color="red")
        return
    del_info.configure(
        text=f"📖 {livre[1]}  |  ✍️ {livre[2]}  |  📂 {livre[3]}  |  📅 {livre[4]}  |  Statut: {livre[6]}",
        text_color="white"
    )
    del_msg.configure(text="")

def supprimer():
    book_id = del_id_entry.get().strip()
    if not book_id:
        del_msg.configure(text="❌ Entrez un ID.", text_color="red")
        return
    livre = get_livre_by_id(int(book_id))
    if not livre:
        del_msg.configure(text="❌ Livre introuvable.", text_color="red")
        return
    confirm = messagebox.askyesno("Confirmation",
        f"Supprimer définitivement le livre :\n« {livre[1]} » de {livre[2]} ?")
    if confirm:
        supprimer_livre(int(book_id))
        del_info.configure(text="")
        del_id_entry.delete(0, "end")
        del_msg.configure(text="✅ Livre supprimé avec succès !", text_color="green")
        afficher()

btn_del_frame = ctk.CTkFrame(tab4)
btn_del_frame.pack(pady=15)
ctk.CTkButton(btn_del_frame, text="🔎 Aperçu", command=preview_delete, width=160).pack(side="left", padx=10)
ctk.CTkButton(btn_del_frame, text="🗑️ Supprimer", command=supprimer,
              width=160, fg_color="red", hover_color="#aa0000").pack(side="left", padx=10)


# ===================================================
# TAB 5 — RECHERCHER
# ===================================================
tab5 = tabview.tab("🔍 Rechercher")

ctk.CTkLabel(tab5, text="Rechercher un livre", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

search_frame = ctk.CTkFrame(tab5)
search_frame.pack(pady=10)

search_entry = ctk.CTkEntry(search_frame, placeholder_text="Titre, auteur ou ID...", width=400)
search_entry.pack(side="left", padx=10)

def rechercher():
    search_box.delete("1.0", "end")
    keyword = search_entry.get().strip()
    if not keyword:
        search_box.insert("end", "  Entrez un mot-clé pour rechercher.\n")
        return
    resultats = rechercher_livre(keyword)
    if not resultats:
        search_box.insert("end", "  Aucun résultat trouvé.\n")
        return
    search_box.insert("end", f"  {len(resultats)} résultat(s) trouvé(s) :\n\n")
    for l in resultats:
        statut_icon = "🟢" if l[6] == "disponible" else ("🔴" if l[6] == "emprunté" else "🟡")
        search_box.insert("end",
            f"  ID:{l[0]}  |  📖 {l[1]}  |  ✍️ {l[2]}  |  📂 {l[3]}  |  📅 {l[4]}  |  Qté: {l[5]}  |  {statut_icon} {l[6]}\n")
        search_box.insert("end", "  " + "─" * 90 + "\n")

ctk.CTkButton(search_frame, text="🔍 Rechercher", command=rechercher, width=150).pack(side="left", padx=5)

search_box = ctk.CTkTextbox(tab5, width=940, height=420, font=ctk.CTkFont(family="Courier", size=12))
search_box.pack(padx=10, pady=10)

search_entry.bind("<Return>", lambda e: rechercher())


# ===================================================
# TAB 6 — CHATBOT
# ===================================================
tab6 = tabview.tab("🤖 Chatbot")

ctk.CTkLabel(tab6, text="Assistant Bibliothèque", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

chatbox = ctk.CTkTextbox(tab6, width=940, height=430, font=ctk.CTkFont(size=13))
chatbox.pack(padx=10, pady=5)
chatbox.insert("end", "🤖 Bonjour ! Je suis votre assistant bibliothèque.\n"
                       "    Posez-moi une question sur les livres disponibles.\n\n")

chat_input_frame = ctk.CTkFrame(tab6)
chat_input_frame.pack(pady=8, fill="x", padx=10)

chat_entry = ctk.CTkEntry(chat_input_frame, placeholder_text="Ex: Quels livres sont disponibles ?", width=780)
chat_entry.pack(side="left", padx=5)

def envoyer_question():
    question = chat_entry.get().strip()
    if not question:
        return
    chatbox.insert("end", f"👤 Vous   : {question}\n")
    chatbox.insert("end", "🤖 Bot    : ⏳ En train de répondre...\n")
    app.update()
    reponse = ask_chatbot(question)
    chatbox.delete("end-2l", "end-1l")
    chatbox.insert("end", f"🤖 Bot    : {reponse}\n\n")
    chatbox.see("end")
    chat_entry.delete(0, "end")

ctk.CTkButton(chat_input_frame, text="Envoyer ➤", command=envoyer_question, width=130).pack(side="left", padx=5)
chat_entry.bind("<Return>", lambda e: envoyer_question())


# ===================================================
# STARTUP
# ===================================================
afficher()
app.mainloop()