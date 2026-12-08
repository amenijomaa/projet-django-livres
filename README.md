# Bibliothèque : auteurs, livres et lecteurs

Petite application Django pour gérer des auteurs, des livres et des lecteurs. Les données sont enregistrées dans une base SQLite.

## Fonctionnalités

- Liste des livres (page d'accueil) : titre, auteur, année de publication et lecteurs de chaque livre.
- Liste des auteurs (nom, prénom) et liste des lecteurs, avec les livres que chacun a lus.
- Formulaires pour créer un auteur, un livre (avec son auteur) et un lecteur (avec les livres qu'il a lus).
- Gestion des données dans l'administration Django.

## Prérequis

- Python 3.12 ou plus récent
- Git

Les dépendances Python sont dans `requirements.txt` (Django et django-bootstrap5). Le CSS de Bootstrap est chargé depuis jsDelivr dans le template commun : rien d'autre à télécharger.

## Installer et lancer

### Windows (PowerShell)

```powershell
git clone "https://github.com/amenijomaa/projet-django-livres.git" projet-django-livres
cd projet-django-livres
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
`

Ouvrez ensuite <http://127.0.0.1:8000/> dans le navigateur. `Ctrl+C` dans le terminal arrête le serveur.

## Administration

Créez un compte administrateur avec `python manage.py createsuperuser`, puis connectez-vous sur <http://127.0.0.1:8000/admin/>.

## Pages

| Adresse            | Page                       |
| ------------------ | -------------------------- |
| `/`                | Liste des livres (accueil) |
| `/authors/`        | Liste des auteurs          |
| `/readers/`        | Liste des lecteurs         |
| `/authors/create/` | Créer un auteur            |
| `/books/create/`   | Créer un livre             |
| `/readers/create/` | Créer un lecteur           |
| `/admin/`          | Administration Django      |

## Parcours de test

1. Créer deux auteurs.
2. Créer des livres en choisissant leur auteur.
3. Créer des lecteurs en cochant les livres qu'ils ont lus (un lecteur peut n'en avoir lu aucun).
4. Consulter les trois listes : les lecteurs apparaissent sur la ligne de chaque livre, et les livres lus sur la ligne de chaque lecteur.

## Organisation du code

- `library/` : la configuration du projet (`settings.py`, `urls.py` principal).
- `books/models.py` : `Author` (nom, prénom), `Book` (titre, année, auteur avec une `ForeignKey`), `Reader` (nom, livres lus avec un `ManyToManyField`).
- `books/forms.py` : les trois formulaires `ModelForm`.
- `books/views.py` : l'affichage des trois listes et le traitement des trois créations.
- `books/urls.py` : les adresses de l'application.
- `books/admin.py` : l'enregistrement des trois modèles dans l'administration.
- `books/templates/books/` : `layout.html` (navigation commune et Bootstrap) et les pages qui en héritent.
- `books/migrations/` : les migrations. La base `db.sqlite3` n'est pas dans le dépôt : `python manage.py migrate` la crée.