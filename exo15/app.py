#imports de flask : render_template pour retourner un document html (chap6)
#request pour recuperer les champs du formulaire (chap6), redirect pour aller vers une autre route
from flask import Flask, render_template, request, redirect
# Step_1 : on importe le connecteur MySQL (slide 98 )
from flaskext.mysql import MySQL

#on cree l'application flask (slide 97)
app = Flask(__name__)
# Step_2 : on cree une instance du connecteur (slide 99)
mysql = MySQL()

# Step_4 : configuration de la connexion (slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Step_3 : on initialise le connecteur avec notre application (slide 100)
mysql.init_app(app)


#route /formAdd : affiche le formulaire (chap6)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


#route /addPerson : recoit les donnees envoyees avec POST (slides 107-108)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # on recupere les champs du formulaire (chap6)
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # on se connecte a la base et on cree un curseur (slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # on recupere le dernier id de la table avec max(id), puis on ajoute 1
    cursor.execute("SELECT COALESCE(MAX(id), 0) FROM person")
    max_ID = cursor.fetchall()[0][0]
    new_ID = max_ID + 1

    # on execute la requete d'insertion (slide 110)
    cursor.execute("INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))
    # on confirme la requete
    conn.commit()
    cursor.close()

    # on retourne vers la route /formAdd
    return redirect('/formAdd')
#exo13
#route /formUpdate : affiche le formulaire de mise a jour (chap6)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


#route /updatePerson : recoit les donnees envoyees avec POST (slides 107-108)
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # on recupere les champs du formulaire (chap6)
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # on se connecte a la base et on cree un curseur (slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # on execute la requete de mise a jour de la ligne qui a cet id (slide 110)
    cursor.execute("UPDATE person SET nom = %s, prenom = %s, points = %s WHERE id = %s",
                   (nom, prenom, points, id))
    # on confirme la requete
    conn.commit()
    cursor.close()

    # on retourne vers la route /formUpdate
    return redirect('/formUpdate')
#exo14
#route /formDelete : affiche le formulaire de suppression (chap6)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


#route /deletePerson : recoit l'id envoye avec POST (slides 107-108)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    # on recupere le champ id du formulaire (chap6)
    id = request.form["valId"]

    # on se connecte a la base et on cree un curseur (slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # on execute la requete de suppression de la ligne qui a cet id (slide 110)
    cursor.execute("DELETE FROM person WHERE id = %s", (id,))
    # on confirme la requete
    conn.commit()
    cursor.close()

    # on retourne vers la route /formDelete
    return redirect('/formDelete')
#route / : affiche les personnes de la table person (chap6)
@app.route('/')
def index():
    # on se connecte a la base et on cree un curseur (slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # on execute la requete de selection de toutes les lignes de la table (slide 110)
    cursor.execute("SELECT * FROM person")

    # fetchall recupere toutes les lignes, c'est un tuple de tuples (slide 109)
    data = cursor.fetchall()
    cursor.close()

    # on retourne index.html en lui passant les donnees pour jinja (chap6)
    return render_template('index.html', data=data)
#on lance le serveur sur le port 5000 (chap6)
if __name__ == "__main__":
    app.run(debug=True)