# ============================================================
#   CALCULADORA CIENTIFICA GRAFICADORA
#   Pensamiento Algoritmico
# ============================================================

historial = []

# ─────────────────────────────────────────────
#  HERRAMIENTAS INTERNAS
# ─────────────────────────────────────────────

def valor_absoluto(x):
    if x < 0:
        return -x
    return x

def redondear(x, decimales=6):
    factor = potencia(10, decimales)
    return int(x * factor + 0.5) / factor

def es_entero(x):
    return x == int(x)

# ─────────────────────────────────────────────
#  OPERACIONES BASICAS
# ─────────────────────────────────────────────

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b

def potencia(base, exp):
    if exp == 0:
        return 1
    if exp < 0:
        return 1 / potencia(base, -exp)
    if es_entero(exp):
        resultado = 1
        for _ in range(int(exp)):
            resultado *= base
        return resultado
    # Si el exponente tiene decimales: e^(exp * ln(base))
    return exponencial(exp * logaritmo_natural(base))

def modulo(a, b):
    if b == 0:
        raise ValueError("No se puede hacer modulo con cero.")
    return a - int(a / b) * b

# ─────────────────────────────────────────────
#  OPERACIONES CIENTIFICAS
# ─────────────────────────────────────────────

PI = 3.141592653589793
E  = 2.718281828459045

def factorial(n):
    n = int(n)
    if n < 0:
        raise ValueError("El factorial no existe para negativos.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

def raiz_cuadrada(x):
    if x < 0:
        raise ValueError("La raiz de un numero negativo no es real.")
    if x == 0:
        return 0
    est = x / 2.0
    for _ in range(100):
        est = (est + x / est) / 2.0
    return est

def raiz_n(x, n):
    """Raiz n-esima usando Newton: f(r) = r^n - x"""
    if n <= 0:
        raise ValueError("El indice de la raiz debe ser positivo.")
    if x < 0 and es_entero(n) and int(n) % 2 == 0:
        raise ValueError("Raiz par de numero negativo no es real.")
    est = x / n
    if est == 0:
        return 0
    for _ in range(200):
        est = ((n - 1) * est + x / potencia(est, n - 1)) / n
    return est

def exponencial(x):
    """e^x por serie de Taylor"""
    resultado = 0.0
    term = 1.0
    for n in range(1, 80):
        resultado += term
        term *= x / n
    resultado += term
    return resultado

def logaritmo_natural(x):
    """ln(x) usando arctanh: ln(x) = 2*arctanh((x-1)/(x+1))"""
    if x <= 0:
        raise ValueError("El logaritmo solo existe para numeros positivos.")
    # Reducir x al rango [0.1, 10] para mejor convergencia
    k = 0
    while x > 2:
        x /= E
        k += 1
    while x < 0.5:
        x *= E
        k -= 1
    z = (x - 1) / (x + 1)
    suma = 0.0
    for n in range(500):
        exp_n = 2 * n + 1
        suma += potencia(z, exp_n) / exp_n
    return 2 * suma + k

def logaritmo_base(x, base):
    """log_base(x) = ln(x) / ln(base)"""
    if base <= 0 or base == 1:
        raise ValueError("La base debe ser positiva y distinta de 1.")
    return logaritmo_natural(x) / logaritmo_natural(base)

def log10(x):
    return logaritmo_base(x, 10)

def seno(x):
    """sin(x) por serie de Taylor con reduccion de angulo"""
    # Reducir al rango [-2pi, 2pi]
    x = x - int(x / (2 * PI)) * 2 * PI
    resultado = 0.0
    signo = 1
    for k in range(15):
        n = 2 * k + 1
        resultado += signo * potencia(x, n) / factorial(n)
        signo *= -1
    return resultado

def coseno(x):
    """cos(x) por serie de Taylor"""
    x = x - int(x / (2 * PI)) * 2 * PI
    resultado = 0.0
    signo = 1
    for k in range(15):
        n = 2 * k
        resultado += signo * potencia(x, n) / factorial(n)
        signo *= -1
    return resultado

def tangente(x):
    c = coseno(x)
    if valor_absoluto(c) < 1e-10:
        raise ValueError("Tangente no definida en este valor.")
    return seno(x) / c

def seno_hiperbolico(x):
    """sinh(x) = (e^x - e^-x) / 2"""
    return (exponencial(x) - exponencial(-x)) / 2

def coseno_hiperbolico(x):
    """cosh(x) = (e^x + e^-x) / 2"""
    return (exponencial(x) + exponencial(-x)) / 2

def tangente_hiperbolica(x):
    return seno_hiperbolico(x) / coseno_hiperbolico(x)

def arcoseno(x):
    """arcsin(x) para |x| <= 1, usando serie"""
    if valor_absoluto(x) > 1:
        raise ValueError("arcsin solo acepta valores entre -1 y 1.")
    if valor_absoluto(x) == 1:
        return PI / 2 * (1 if x > 0 else -1)
    resultado = 0.0
    for n in range(30):
        coef = factorial(2 * n) / (potencia(4, n) * potencia(factorial(n), 2))
        resultado += coef * potencia(x, 2 * n + 1) / (2 * n + 1)
    return resultado

def arcocoseno(x):
    """arccos(x) = pi/2 - arcsin(x)"""
    return PI / 2 - arcoseno(x)

def arcotangente(x):
    """arctan(x) usando la serie; para |x|>1 se usa pi/2 - arctan(1/x)"""
    if valor_absoluto(x) > 1:
        signo = 1 if x > 0 else -1
        return signo * (PI / 2 - arcotangente(1 / valor_absoluto(x)))
    resultado = 0.0
    for n in range(100):
        resultado += potencia(-1, n) * potencia(x, 2 * n + 1) / (2 * n + 1)
    return resultado

def grados_a_radianes(g):
    return g * PI / 180

def radianes_a_grados(r):
    return r * 180 / PI

def combinar(n, r):
    """C(n,r) = n! / (r! * (n-r)!)"""
    if r > n:
        raise ValueError("r no puede ser mayor que n.")
    return factorial(n) // (factorial(r) * factorial(n - r))

def permutar(n, r):
    """P(n,r) = n! / (n-r)!"""
    if r > n:
        raise ValueError("r no puede ser mayor que n.")
    return factorial(n) // factorial(n - r)

# ─────────────────────────────────────────────
#  FUNCIONES PARA EVALUAR / GRAFICAR
# ─────────────────────────────────────────────

funciones = {
    "1": ("lineal        f(x) = 2x + 1",       lambda x: 2 * x + 1),
    "2": ("cuadratica    f(x) = x^2",           lambda x: x * x),
    "3": ("cubica        f(x) = x^3",           lambda x: x * x * x),
    "4": ("seno          f(x) = sin(x)",        lambda x: seno(x)),
    "5": ("coseno        f(x) = cos(x)",        lambda x: coseno(x)),
    "6": ("tangente      f(x) = tan(x)",        lambda x: tangente(x)),
    "7": ("exponencial   f(x) = e^x",           lambda x: exponencial(x)),
    "8": ("logaritmo     f(x) = ln(x)",         lambda x: logaritmo_natural(x)),
    "9": ("log10         f(x) = log10(x)",      lambda x: log10(x)),
    "10":("hiperbolica   f(x) = cosh(x)",       lambda x: coseno_hiperbolico(x)),
    "11":("parabola      f(x) = x^2 - 4",       lambda x: x*x - 4),
    "12":("oscilante     f(x) = sin(x)*cos(x)", lambda x: seno(x) * coseno(x)),
}

def mostrar_funciones():
    print("\n  Funciones disponibles:")
    for k, (desc, _) in funciones.items():
        print(f"    {k:>2}. {desc}")

# ─────────────────────────────────────────────
#  GRAFICADORA ASCII
# ─────────────────────────────────────────────

def graficar(clave, x_min, x_max, ancho=62, alto=22):
    if clave not in funciones:
        print("  Funcion no encontrada.")
        return
    nombre, func = funciones[clave]

    paso = (x_max - x_min) / (ancho - 1)
    xs = [x_min + i * paso for i in range(ancho)]
    ys = []
    for x in xs:
        try:
            ys.append(func(x))
        except Exception:
            ys.append(None)

    validos = [v for v in ys if v is not None]
    if not validos:
        print("  No hay puntos validos para graficar.")
        return

    y_min = min(validos)
    y_max = max(validos)
    if y_max == y_min:
        y_max += 1
        y_min -= 1

    rango_y = y_max - y_min

    # Construir grilla
    grilla = [[" "] * ancho for _ in range(alto)]

    # Dibujar ejes si estan en el rango visible
    fila_cero = None
    col_cero  = None

    if y_min <= 0 <= y_max:
        fila_cero = int((y_max - 0) / rango_y * (alto - 1))
        fila_cero = max(0, min(alto - 1, fila_cero))
        for c in range(ancho):
            grilla[fila_cero][c] = "-"

    if x_min <= 0 <= x_max:
        col_cero = int((0 - x_min) / (x_max - x_min) * (ancho - 1))
        col_cero = max(0, min(ancho - 1, col_cero))
        for f in range(alto):
            grilla[f][col_cero] = "|"

    if fila_cero is not None and col_cero is not None:
        grilla[fila_cero][col_cero] = "+"

    # Dibujar puntos de la funcion
    for col, y in enumerate(ys):
        if y is None:
            continue
        fila = int((y_max - y) / rango_y * (alto - 1))
        fila = max(0, min(alto - 1, fila))
        grilla[fila][col] = "*"

    # Imprimir
    titulo = nombre.split("f(x)")[1].strip() if "f(x)" in nombre else nombre
    print(f"\n  Grafica: {titulo}  |  x: [{x_min:.1f}, {x_max:.1f}]")
    borde = "  +" + "-" * ancho + "+"
    print(borde)
    etiquetas_y = [y_max, (y_max + y_min) / 2, y_min]
    filas_etiqueta = [0, alto // 2, alto - 1]
    for f, fila in enumerate(grilla):
        if f in filas_etiqueta:
            idx = filas_etiqueta.index(f)
            etiqueta = f"{etiquetas_y[idx]:>7.2f} |"
        else:
            etiqueta = "         |"
        print(etiqueta + "".join(fila) + "|")
    print(borde)
    # Etiquetas X
    x_medio = (x_min + x_max) / 2
    print(f"         {x_min:<10.2f}{x_medio:^{ancho-20}.2f}{x_max:>10.2f}")

# ─────────────────────────────────────────────
#  HISTORIAL
# ─────────────────────────────────────────────

def guardar(entrada):
    historial.append(entrada)

def ver_historial():
    print("\n--- Historial ---")
    if not historial:
        print("  Aun no hay operaciones.")
        return
    for i, h in enumerate(historial, 1):
        print(f"  {i}. {h}")

def limpiar_historial():
    historial.clear()
    print("  Historial borrado.")

# ─────────────────────────────────────────────
#  MENUS
# ─────────────────────────────────────────────

def linea():
    print("-" * 44)

def menu_principal():
    print("\n" + "=" * 44)
    print("     CALCULADORA CIENTIFICA GRAFICADORA")
    print("=" * 44)
    print("  1. Operaciones basicas")
    print("  2. Operaciones cientificas")
    print("  3. Trigonometria")
    print("  4. Combinatoria")
    print("  5. Evaluar una funcion")
    print("  6. Graficar una funcion")
    print("  7. Ver historial")
    print("  8. Salir")
    print("=" * 44)

def pedir_numero(texto):
    while True:
        try:
            return float(input(f"  {texto}: "))
        except ValueError:
            print("  Escribe un numero valido.")

def menu_basicas():
    linea()
    print("  OPERACIONES BASICAS")
    print("  1. Suma         2. Resta")
    print("  3. Multiplicar  4. Dividir")
    print("  5. Potencia     6. Modulo")
    print("  7. Raiz n-esima")
    linea()
    op = input("  Opcion: ").strip()

    ops_dos = {"1": ("Suma", sumar), "2": ("Resta", restar),
               "3": ("Multiplicacion", multiplicar), "4": ("Division", dividir),
               "5": ("Potencia", potencia), "6": ("Modulo", modulo)}

    if op in ops_dos:
        nombre, func = ops_dos[op]
        a = pedir_numero("Primer numero")
        b = pedir_numero("Segundo numero")
        try:
            r = func(a, b)
            print(f"\n  {nombre}({a}, {b}) = {r}")
            guardar(f"{nombre}({a}, {b}) = {r}")
        except ValueError as e:
            print(f"  Error: {e}")

    elif op == "7":
        x = pedir_numero("Numero")
        n = pedir_numero("Indice de la raiz")
        try:
            r = raiz_n(x, n)
            print(f"\n  Raiz {n} de {x} = {r:.6f}")
            guardar(f"Raiz_{n}({x}) = {r:.6f}")
        except ValueError as e:
            print(f"  Error: {e}")
    else:
        print("  Opcion no valida.")

def menu_cientificas():
    linea()
    print("  OPERACIONES CIENTIFICAS")
    print("  1. Factorial")
    print("  2. Raiz cuadrada")
    print("  3. Exponencial  e^x")
    print("  4. Logaritmo natural  ln(x)")
    print("  5. Logaritmo base 10")
    print("  6. Logaritmo en cualquier base")
    print("  7. sinh(x)   8. cosh(x)   9. tanh(x)")
    linea()
    op = input("  Opcion: ").strip()
    try:
        if op == "1":
            n = int(pedir_numero("n"))
            r = factorial(n)
            msg = f"factorial({n}) = {r}"
        elif op == "2":
            x = pedir_numero("x")
            r = raiz_cuadrada(x)
            msg = f"sqrt({x}) = {r:.6f}"
        elif op == "3":
            x = pedir_numero("x")
            r = exponencial(x)
            msg = f"e^{x} = {r:.6f}"
        elif op == "4":
            x = pedir_numero("x")
            r = logaritmo_natural(x)
            msg = f"ln({x}) = {r:.6f}"
        elif op == "5":
            x = pedir_numero("x")
            r = log10(x)
            msg = f"log10({x}) = {r:.6f}"
        elif op == "6":
            x    = pedir_numero("x")
            base = pedir_numero("base")
            r = logaritmo_base(x, base)
            msg = f"log_{base}({x}) = {r:.6f}"
        elif op == "7":
            x = pedir_numero("x")
            r = seno_hiperbolico(x)
            msg = f"sinh({x}) = {r:.6f}"
        elif op == "8":
            x = pedir_numero("x")
            r = coseno_hiperbolico(x)
            msg = f"cosh({x}) = {r:.6f}"
        elif op == "9":
            x = pedir_numero("x")
            r = tangente_hiperbolica(x)
            msg = f"tanh({x}) = {r:.6f}"
        else:
            print("  Opcion no valida.")
            return
        print(f"\n  Resultado: {r}")
        guardar(msg)
    except ValueError as e:
        print(f"  Error: {e}")

def menu_trigonometria():
    linea()
    print("  TRIGONOMETRIA")
    print("  1. sin(x)    2. cos(x)    3. tan(x)")
    print("  4. arcsin(x) 5. arccos(x) 6. arctan(x)")
    print("  7. Convertir grados a radianes")
    print("  8. Convertir radianes a grados")
    linea()
    print("  Nota: los calculos usan radianes.")
    op = input("  Opcion: ").strip()
    try:
        if op in ("1", "2", "3", "4", "5", "6"):
            x = pedir_numero("x")
            nombres = {"1":"sin","2":"cos","3":"tan","4":"arcsin","5":"arccos","6":"arctan"}
            funcs = {"1":seno,"2":coseno,"3":tangente,
                     "4":arcoseno,"5":arcocoseno,"6":arcotangente}
            r = funcs[op](x)
            msg = f"{nombres[op]}({x}) = {r:.6f}"
        elif op == "7":
            g = pedir_numero("grados")
            r = grados_a_radianes(g)
            msg = f"{g} grados = {r:.6f} radianes"
        elif op == "8":
            rad = pedir_numero("radianes")
            r = radianes_a_grados(rad)
            msg = f"{rad} radianes = {r:.6f} grados"
        else:
            print("  Opcion no valida.")
            return
        print(f"\n  Resultado: {r:.6f}")
        guardar(msg)
    except ValueError as e:
        print(f"  Error: {e}")

def menu_combinatoria():
    linea()
    print("  COMBINATORIA")
    print("  1. Combinaciones  C(n, r)")
    print("  2. Permutaciones  P(n, r)")
    linea()
    op = input("  Opcion: ").strip()
    try:
        n = int(pedir_numero("n"))
        r = int(pedir_numero("r"))
        if op == "1":
            res = combinar(n, r)
            msg = f"C({n},{r}) = {res}"
        elif op == "2":
            res = permutar(n, r)
            msg = f"P({n},{r}) = {res}"
        else:
            print("  Opcion no valida.")
            return
        print(f"\n  Resultado: {res}")
        guardar(msg)
    except ValueError as e:
        print(f"  Error: {e}")

def menu_evaluar():
    linea()
    print("  EVALUAR UNA FUNCION")
    mostrar_funciones()
    clave = input("\n  Numero de funcion: ").strip()
    if clave not in funciones:
        print("  Funcion no encontrada.")
        return
    x = pedir_numero("Valor de x")
    try:
        _, func = funciones[clave]
        r = func(x)
        print(f"\n  f({x}) = {r:.6f}")
        guardar(f"f_{clave}({x}) = {r:.6f}")
    except ValueError as e:
        print(f"  Error: {e}")

def menu_graficar():
    linea()
    print("  GRAFICAR UNA FUNCION")
    mostrar_funciones()
    clave = input("\n  Numero de funcion: ").strip()
    if clave not in funciones:
        print("  Funcion no encontrada.")
        return
    x_min = pedir_numero("x minimo")
    x_max = pedir_numero("x maximo")
    if x_min >= x_max:
        print("  El minimo debe ser menor que el maximo.")
        return
    graficar(clave, x_min, x_max)
    guardar(f"Grafica funcion {clave} en [{x_min}, {x_max}]")

def menu_historial():
    ver_historial()
    if historial:
        op = input("\n  Borrar historial? (s/n): ").strip().lower()
        if op == "s":
            limpiar_historial()

# ─────────────────────────────────────────────
#  PROGRAMA PRINCIPAL
# ─────────────────────────────────────────────

def main():
    acciones = {
        "1": menu_basicas,
        "2": menu_cientificas,
        "3": menu_trigonometria,
        "4": menu_combinatoria,
        "5": menu_evaluar,
        "6": menu_graficar,
        "7": menu_historial,
    }
    while True:
        menu_principal()
        op = input("  Opcion: ").strip()
        if op == "8":
            print("\n  Hasta luego!\n")
            break
        elif op in acciones:
            acciones[op]()
        else:
            print("  Escribe un numero del 1 al 8.")

if __name__ == "__main__":
    main()
