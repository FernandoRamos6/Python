valor_clave = int(input('clave del producto a consuiltar: '))

try:
    with sqlite3.connect('Final_demo.db') as conn:
        mi_cursor = conn.cursor()

        mi_cursor.execute("SELECT * FROM contacto WHERE clave = :clave", critero)
        registro = mi_cursor.fetcha11()