# Bibliothèque
Orlya (travail individuel)
## Gestion d'une bibliothèque numérique
Ce projet permet de gérer une petite bibliothèque en Python.  
On peut :  
- Ajouter des livres dans des catégories (Roman, Théâtre, Philosophie, etc.)  
- Vérifier si un livre est disponible ou emprunté  
- Emprunter et rendre des livres  
- Compter le nombre total de livres disponibles  
L'objectif de ce projet est :
Appliquer la programmation orientée objet (POO)  
- Respecter le principe SRP (chaque classe a une seule responsabilité)  
- Gérer les livres de manière simple et réutilisable  
Principe de conception
- Couplage faible : les classes reçoivent leurs dépendances en paramètres  
- Gestion des exceptions dans les classes, traitement des erreurs dans le programme principal  
- Nettoyage des données lors du chargement depuis `book.csv`
Le code est structuré en classes :  
- `Book` : représente un livre  
- `Category` : regroupe plusieurs livres  
- `Library` : regroupe toutes les catégories et gère les emprunts et retours  

Toutes les données sont chargées depuis un fichier CSV (`book.csv`). Les erreurs (comme emprunter un livre déjà pris) sont gérées dans le programme principal.
## Diagramme de classe

<img src="diagram.png" width="500" />