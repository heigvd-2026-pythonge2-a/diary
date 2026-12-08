

def create_file(name):
    ...
    raise AttributeError("le fichier peut pas etre créé")

def store(name, data):
    error = create_file(name)
    ...
    return error


def process():
    try:
        store("toto", [1,2,3])
    except e:
        ...
    
