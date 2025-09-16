# modus_tollens.py

"""
Ejemplo de Modus Tollens:
Si P -> Q y Q es falso, entonces P también es falso.
"""

def modus_tollens(q: bool, implication: bool) -> bool:
    """
    q: valor de Q (consecuente)
    implication: representa (P -> Q).
    Retorna el valor de P.
    """
    if not q and implication:
        return False
    return True  # si Q es verdadero, no podemos negar P

# Ejemplo:
# Regla: "Si llueve (P), entonces la calle se moja (Q)"
Q = False   # La calle NO está mojada
P_implies_Q = True  # La implicación es válida

P = modus_tollens(Q, P_implies_Q)
print("¿Está lloviendo?", P)
# Salida esperada: ¿Está lloviendo? False