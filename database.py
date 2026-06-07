import sqlite3

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    id_livre INTEGER PRIMARY KEY AUTOINCREMENT,
    titre TEXT NOT NULL,
    auteur TEXT NOT NULL,
    categorie TEXT,
    annee_publication INTEGER,
    quantite_disponible INTEGER,
    statut TEXT CHECK(statut IN ('disponible', 'emprunté', 'réservé'))
)
""")
conn.commit()


def ajouter_livre(titre, auteur, categorie, annee_publication, quantite_disponible, statut):
    cursor.execute("""
    INSERT INTO books(
        titre,
        auteur,
        categorie,
        annee_publication,
        quantite_disponible,
        statut
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """, (titre, auteur, categorie, annee_publication, quantite_disponible, statut))
    conn.commit()


def afficher_livres():
    cursor.execute("SELECT * FROM books")
    return cursor.fetchall()


def supprimer_livre(id_livre):
    cursor.execute(
        "DELETE FROM books WHERE id_livre=?",
        (id_livre,)
    )
    conn.commit()


def modifier_livre(id_livre, titre, auteur, categorie,
                   annee_publication, quantite_disponible, statut):
    cursor.execute("""
    UPDATE books
    SET
        titre=?,
        auteur=?,
        categorie=?,
        annee_publication=?,
        quantite_disponible=?,
        statut=?
    WHERE id_livre=?
    """, (
        titre,
        auteur,
        categorie,
        annee_publication,
        quantite_disponible,
        statut,
        id_livre
    ))
    conn.commit()


def rechercher_livre(keyword):
    cursor.execute("""
    SELECT * FROM books
    WHERE titre LIKE ?
       OR auteur LIKE ?
       OR CAST(id_livre AS TEXT) LIKE ?
    """, (
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%"
    ))
    return cursor.fetchall()


def get_livre_by_id(id_livre):
    cursor.execute(
        "SELECT * FROM books WHERE id_livre=?",
        (id_livre,)
    )
    return cursor.fetchone()