from Scanner import Scanner
from ErrorHandler import ErrorHandler
from ErrorReport import ErrorReporter

def main():
    # Código de prueba con errores intencionales para verificar la integración
    code = '''
    avanzar 100 $
    girar 90
    si verdadero entonces
        rotulo "Hola Mundo
    fin_si
    '''
    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code,
    )

    # 6. Resumen de estado: si hubo errores se detiene la ejecución
    if error_handler.has_errores:
        print("\n⚠️  El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
        return

    print("\n✅  Análisis léxico completado sin errores.")

if __name__ == "__main__":
    main()
