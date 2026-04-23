## ESPACE ##
## Projet Informatique 2026 - Module: Créer un mot de passe ##
## Isaac Graber ##
##-------------------------------------------------------------##

## README ##

#1) Description du projet

#Ce script crée un dashboard interactif permettant aux utilisateurs d’évaluer la sûreté de leurs mots de passe.

#Les mots de passe sont classés en :
#- 🔴 Faible
#- 🟠 Moyen
#- 🟢 Fort

#L’analyse prend en compte : longueur, majuscules, minuscules, chiffres et symboles.

#2) Librairies utilisées

#- Dash : framework Python pour créer des applications web interactives.

#3) Installation de Dash (PowerShell)

#Ouvrir PowerShell et taper :

#python -m pip install dash

#Vérifier l’installation :

#python -c "import dash; print(dash.__version__)"

#4) Lancement du projet

#python app.py

#Puis ouvrir :

#http://127.0.0.1:8050

##----------------------------------------------------------------------##

# Importation des librairies nécessaires
# Dash : création de l'application web
# html / dcc : composants de l'interface
# Input / Output : gestion des interactions utilisateur
from dash import Dash, html, dcc, Input, Output, State

# re : bibliothèque pour les expressions régulières (analyse de texte)
import re
import dash_bootstrap_components as dbc


# Création de l'application Dash
app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.SOLAR]  # thème global
)

# Permet de rendre l'application compatible avec les serveurs web (hébergement en ligne)
server = app.server

##----------------------------------------------------------------------- ##

# Function d'évaluation des mots de passes

def evaluer_mot_de_passe (mot_de_passe):

    # La longueur du mot de passe

    if len(mot_de_passe) <8:

        return ("Le mot de passe est trop court. Augmentez jusqu'à 8 caractères")

    # Evaluer les majuscules du mot de passe

    if not re.search(r"[A-Z]", mot_de_passe):

        return ("Le mot de passe n'a pas de majuscule. Mettez au moins une majuscule")

     # Evaluer les minuscules du mot de passe

    if not re.search(r"[a-z]", mot_de_passe):
         
         return ("Le mot de passe n'a pas de minuscule. Mettez au moins une minuscule")

     # Evaluer les chiffres du mot de passe

    if not re.search(r"\d",mot_de_passe):
         
         return ("Le mot de passe n'a pas de chiffre (0,1,2 etc...). Mettez au moins un chiffre")

    # Evaluer les symboles du mot de passe

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", mot_de_passe):

        return ("Le mot de passe n'a pas de symbole (@,*,%, etc...). Mettez au moins un symbole")
    

    # Créer une fonction qui évalue les répétitions dans le mot de passe

    def repetition_consecutive(mot_de_passe):

        for i in range(len(mot_de_passe) - 2):

            if mot_de_passe[i] == mot_de_passe[i + 1] == mot_de_passe[i + 2]:

                return True
            
        return False

    if repetition_consecutive(mot_de_passe) == True:

        return ("Le mot de passe contient trop de répétitions (ex: aaa ou 111). Enlevez les répétitions")
    
    # Si tout les contrôles sont négatifs, le mot de passe peut être utilisé

    return (f"Le mot de passe {mot_de_passe} est adapté et peut être utilisé")


##----------------------------------------------------------------------- ##

# Création du layout de l'application Dash

app.layout = html.Div([

    # Titre principal
    html.H1(
        "🔐 Analyse de sécurité des mots de passe",
        style={
            "textAlign": "center",
            "marginTop": "30px",
            "marginBottom": "30px"
        }
    ),

    # 🔹 Ligne input + bouton œil
    html.Div([

        dcc.Input(
            id="input-mdp",
            type="password",
            placeholder="Mot de passe",
            style={
                "height": "40px",
                "width": "250px",
                "padding": "5px"
            }
        ),

        html.Button(
            "👁",
            id="btn-show",
            n_clicks=0,
            style={
                "height": "40px",
                "width": "40px",
                "marginLeft": "5px",
                "cursor": "pointer",
                "fontSize": "18px",
                "textAlign": "center"
            }
        )

    ], style={
        "display": "flex",
        "justifyContent": "center",
        "alignItems": "center",
        "marginBottom": "20px"
    }),

    html.Br(),

    # Bouton tester
    html.Button(
        "Tester",
        id="btn-valider",
        n_clicks=0,
        style={
            "padding": "10px 20px",
            "cursor": "pointer"
        }
    ),

    html.Br(),
    html.Br(),

    # Box résultat
    html.Div(
        id="output-box",
        style={
            "border": "1px solid black",
            "padding": "15px",
            "width": "400px",
            "margin": "0 auto",
            "textAlign": "center"
        }
    )

], style={
    "textAlign": "center"
})
##----------------------------------------------------------------------- ##

# Callback = lien entre interface et logique Python
# Ici : le bouton déclenche l'analyse du mot de passe

@app.callback(
    Output("output-box", "children"),   # ce qui est affiché dans la box
    Input("btn-valider", "n_clicks"),   # clic sur le bouton
    State("input-mdp", "value")         # valeur du mot de passe
)
def analyser_mot_de_passe(n_clicks, mot_de_passe):

    # Si le bouton n’a jamais été cliqué
    if n_clicks == 0:
        return "👉 Entrez un mot de passe puis cliquez sur Tester"

    # Si aucun mot de passe n'est entré
    if not mot_de_passe:
        return "⚠️ Aucun mot de passe saisi"

    # Appel de ta fonction d’évaluation
    resultat = evaluer_mot_de_passe(mot_de_passe)

    # Retour affiché dans la box
    return resultat

@app.callback(
    Output("input-mdp", "type"),
    Input("btn-show", "n_clicks")
)
def toggle_password(n_clicks):

    # Si nombre impair → afficher
    if n_clicks % 2 == 1:
        return "text"

    # Sinon → cacher
    return "password"
    
##----------------------------------------------------------------------- ##

# Lancement de  l'application

if __name__ == "__main__":
    app.run(debug=True)

server = app.server
