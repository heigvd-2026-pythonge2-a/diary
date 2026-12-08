
def decorated(func):
    print("decorated", func)
    def temp(*args, **kwargs):
        print("Avant l'exécution")
        ret = func(*args, **kwargs)
        print("Après l'exécution")
        return ret
    return temp

def decorated_with_parameters(*dargs, **dkwargs):  # niveau 1 : reçoit 42, "Hello"
    print("decorated-with-param", dargs, dkwargs)

    def decorator(func):                           # niveau 2 : reçoit bar
        print("decorator", func)

        def temp(*args, **kwargs):                 # niveau 3 : remplace bar
            print("Avant, avec", dargs)
            ret = func(*args, **kwargs)
            print("Après")
            return ret

        return temp
    return decorator

@decorated
def foo(*args, **kwargs):
    print("foo", args, kwargs)
    return 42

@decorated_with_parameters(42, "Hello")
def bar(*args, **kwargs):
    print("bar", args, kwargs)
    return 42


foo(42, abc="def")