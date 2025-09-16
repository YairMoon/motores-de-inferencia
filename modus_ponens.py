# modus_ponens.py

"""
Ejemplo de Modus Ponens:
Si P -> Q y P es verdadero, entonces Q también es verdadero.
"""

def modus_ponens(p: bool, implication: bool) -> bool:
    """
    p: valor de P (antecedente)
    implication: representa (P -> Q), en este caso se evalúa como P implica Q.
    Retorna el valor de Q.
    """
    if p and implication:
        return True
    return False

# Ejemplo:
# Regla: "Si llueve (P), entonces la calle se moja (Q)"
P = True   # Está lloviendo
P_implies_Q = True  # La implicación es válida

Q = modus_ponens(P, P_implies_Q)
print("¿La calle está mojada?", Q)
