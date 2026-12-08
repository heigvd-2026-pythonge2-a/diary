# Semaine 11/16

- [x] Décorateurs
- [x] Exceptions
- [ ] Exemple API avec FastAPI

## Décorateurs

Un décorateur est une fonction qui prend une autre fonction en argument et retourne une nouvelle fonction. Il permet d'ajouter du comportement à une fonction existante sans modifier son code.

Admettons qu'on aimerais modifier une fonction existante pour savoir ce qu'elle reçois comme argument et ce qu'elle retourne. On peut créer un décorateur pour cela.

```python
def trace(fonction):
    def nouvelle_fonction(*args, **kwargs):
        print(f"Appel de {fonction.__name__} avec les arguments {args} et {kwargs}")
        resultat = fonction(*args, **kwargs)
        print(f"{fonction.__name__} a retourné {resultat}")
        return resultat
    return nouvelle_fonction

@trace
def addition(a, b):
    return a + b
```

Donc un décorateur `@xxx` est équivalent à `addition = trace(addition)`. On peut donc utiliser le décorateur pour ajouter du comportement à la fonction `addition` sans modifier son code. On déclare un décorateur comme une fonction.

Un décorateur peut aussi prendre des arguments. Dans ce cas, il faut créer une fonction qui retourne le décorateur.

```python
def trace_avec_message(message):
    def trace(fonction):
        def nouvelle_fonction(*args, **kwargs):
            print(f"{message} : Appel de {fonction.__name__} avec les arguments {args} et {kwargs}")
            resultat = fonction(*args, **kwargs)
            print(f"{message} : {fonction.__name__} a retourné {resultat}")
            return resultat
        return nouvelle_fonction
    return trace

@trace_avec_message("DEBUG")
def multiplication(a, b):
    return a * b
```

Les décorateurs sont beaucoup utilisés dans de nombreuses bibliothèques: 

- Click
- Flask
- FastAPI
- Django
- Pydantic
- ...

Prenons l'exemple de Click, une bibliothèque pour créer des interfaces en ligne de commande. Elle utilise des décorateurs pour déclarer les commandes et leurs options.

```python
import click

@click.command()
@click.option('--count', default=1, help='Nombre de fois à répéter le message.')
@click.option('--name', prompt='Votre nom', help='Le nom de la personne à saluer.')
def hello(count, name):
    for _ in range(count):
        click.echo(f"Bonjour {name} !")

if __name__ == '__main__':
    hello()
```

Ici la bibliothèque Click déclare des décorateurs `command` et `option` pour créer une application en ligne de commande. Le décorateur `@click.command()` transforme la fonction `hello` en une commande CLI, et les décorateurs `@click.option()` ajoutent des options à cette commande.

On peut également utiliser des décorateurs pour créer des API REST avec FastAPI. FastAPI utilise des décorateurs pour déclarer les routes et les méthodes HTTP.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello(name: str):
    return {"message": f"Bonjour {name} !"}
```

## Exceptions

Une exception est une erreur qui se produit pendant l'exécution d'un programme. En Python, les exceptions sont des objets qui héritent de la classe `BaseException`. Lorsqu'une exception est levée, le programme s'arrête et affiche un message d'erreur.

Traditionnellement en C, la gestion d'erreurs est pénible, chaque fonction doit propager l'erreur à son appelant, qui doit vérifier le code de retour et propager l'erreur à son tour. 

Une solution serait de faire un `goto` qui courtcircuite tout le programme jusqu'à un bloc de gestion d'erreur. Deux problèmes: en python il n'y a pas de goto et le goto ne permet pas de sauter en dehors de fonctions. 

La solution c'est l'exception:

```python
def third():
    raise ValueError("Erreur dans third")

def second():
    third()

def first():
    second()

try:
    first()
except ValueError as e:
    print(f"Une exception a été levée : {e}")
```

## Exercise

Voici un exercice en deux temps, calibré pour environ cinq minutes : deux minutes de prédiction, puis trois minutes d'écriture.

Partie 1 : prédire la sortie. Sans exécuter le code, notez ce qu'affiche le programme, ligne par ligne.

```python
def diviser(a, b):
    try:
        resultat = a / b
    except ZeroDivisionError:
        print("Division par zéro !")
        return None
    except TypeError:
        print("Types incompatibles")
        return None
    else:
        print("Tout va bien")
        return resultat
    finally:
        print("Fin")

print(diviser(10, 2))
print(diviser(1, 0))
print(diviser("10", 2))
```

Partie 2 : écrire. Écrivez une fonction `lire_age()` qui demande un âge à l'utilisateur et redemande tant que la saisie n'est pas un entier valide. En bonus, lancez vous-même une `ValueError` si l'âge est négatif, puis affichez le message de l'exception.

Corrigé de la partie 1 :

```
Tout va bien
Fin
5.0
Division par zéro !
Fin
None
Types incompatibles
Fin
None
```

Le point clé à faire ressortir est que `finally` s'exécute même lorsque le bloc contient un `return`, et avant que la valeur ne soit renvoyée. C'est pour cette raison que « Fin » s'affiche avant le résultat. On peut aussi souligner que `else` ne s'exécute que si aucune exception n'a été levée.

Corrigé de la partie 2 :

```python
def lire_age():
    while True:
        saisie = input("Votre âge : ")
        try:
            age = int(saisie)
            if age < 0:
                raise ValueError("l'âge ne peut pas être négatif")
            return age
        except ValueError as e:
            print(f"Saisie invalide : {e}")
```

Cette fonction illustre deux idées complémentaires. D'une part, `int("abc")` lève une `ValueError` que l'on rattrape. D'autre part, `raise` permet de signaler soi-même une erreur métier, qui est capturée par le même `except`. Pour une discussion en fin d'exercice, demandez aux étudiants ce qui se passerait avec `except Exception` à la place de `except ValueError`, ou sans aucun type précisé.

Si vous le souhaitez, je peux mettre la partie 1 sous forme de question sur votre plateforme HEIG Quiz.