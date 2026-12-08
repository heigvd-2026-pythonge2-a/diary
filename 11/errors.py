
class CannotCreateFileError(SystemError):
    ...


def create_file(name):
    ...
    raise CannotCreateFileError("le fichier peut pas etre créé")

def store(name, data):
    error = create_file(name)
    ...
    return error


def process():
    try:
        store("toto", [1,2,3])
    except CannotCreateFileError as e:
        ...
    
