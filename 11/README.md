# Semaine 11/16

- [ ] Décorateurs
- [ ] API
- [ ] Exceptions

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