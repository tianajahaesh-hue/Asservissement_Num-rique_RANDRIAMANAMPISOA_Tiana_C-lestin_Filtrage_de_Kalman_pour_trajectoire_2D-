# Asservissement_Num-rique_RANDRIAMANAMPISOA_Tiana_Célestin_Filtrage_de_Kalman_pour_trajectoire_2D

# Asservissement Numérique - Filtrage_de_Kalman_pour_trajectoire_2D

Auteur : RANDRIAMANAMPISOA Tiana Célestin
Projet : Filtrage de Kalman pour trajectoire 2D
Date : 22 Avril 2026  

## Description
Le filtre de Kalman est un algorithme d'estimation qui permet de prédire et lisser la trajectoire d'un objet mobile à partir de mesures bruitées. Dans ce projet 2D, on applique ce filtre pour suivre la position et la vitesse d'un objet se déplaçant dans un plan (x, y).

## Structure du dépôt
- `FILTRAGE KALMAN 2D.py` : Code source principal
- `README.md` : Ce fichier description 
- `filtrage kalman .docx` :  rapport du projet
- `video kalman filtrage 2D.mp4` : présentation
- `requirements.txt` : dependances
## Comment exécuter le code ?

### Avec Python
```bash
# creaction d'envirenement
python -m venv env
# activation d'envirenement
.\env\Scripts\activate
# installation des dependances 
pip install -r requirements.txt
# execution
python 'FILTRAGE KALMAN 2D'.py
