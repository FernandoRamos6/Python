#SYS
'''
Módulo sys
El módulo sys se importa como
import sys
El módulo provee acceso a funciones y objetos mantenidos por del intérprete.
sys.exit()

sys.exit perimte terminar la ejecución del script devolviendo un valor (en Unix/Linux esto se considera una muy buena práctica ya que permite encadenar comandos en función de si terminaron bien, retornando 0 o si tuvieron aglún problema, un valor diferente a 0).

sys.argv
Es la lista de argumentos con la cual se invocó al intéprete. Por ejemplo:
Dado el script args.py con las siguientes lineas:
import sys
print sys.argv

c:\priebaspython\> python args.py uno dos tres
Imprimirá lo siguiente:
['args.py', 'uno', 'dos', 'tres']

sys.path
Es el equivalente a CLASSPATH de Java. Es una lista de directorios/carpetas donde Python busca los módulos cuando realizamos un import.
Ya que es una lista podemos agergar y quitar elementos.

sys.version
Es una cadena que nos inidica la versión de intérprete que estamos utilizando.
>>> import sys
>>> print sys.version
'2.5.2 (r252:60911, Jul 31 2008, 17:28:52) \n[GCC 4.2.3 (Ubuntu 4.2.3-2ubuntu7)]'

Una función main()
Una función main característica, según Guido es la siguiente:


01 import sys
02
03 def main(argv = sys.argv):
04     print "Hola mundo"
05     print argv
06
07 if __name__ == "__main__":
08     sys.exit(main())
09
'''
#OS

#Trabaja con FiliSystem
'''
Módulo sys
El módulo sys se importa como
import sys
El módulo provee acceso a funciones y objetos mantenidos por del intérprete.
sys.exit()

sys.exit perimte terminar la ejecución del script devolviendo un valor (en Unix/Linux esto se considera una muy buena práctica ya que permite encadenar comandos en función de si terminaron bien, retornando 0 o si tuvieron aglún problema, un valor diferente a 0).

sys.argv
Es la lista de argumentos con la cual se invocó al intéprete. Por ejemplo:
Dado el script args.py con las siguientes lineas:
import sys
print sys.argv

c:\priebaspython\> python args.py uno dos tres
Imprimirá lo siguiente:
['args.py', 'uno', 'dos', 'tres']

sys.path
Es el equivalente a CLASSPATH de Java. Es una lista de directorios/carpetas donde Python busca los módulos cuando realizamos un import.
Ya que es una lista podemos agergar y quitar elementos.

sys.version
Es una cadena que nos inidica la versión de intérprete que estamos utilizando.
>>> import sys
>>> print sys.version
'2.5.2 (r252:60911, Jul 31 2008, 17:28:52) \n[GCC 4.2.3 (Ubuntu 4.2.3-2ubuntu7)]'

Una función main()
Una función main característica, según Guido es la siguiente:


01 import sys
02
03 def main(argv = sys.argv):
04     print "Hola mundo"
05     print argv
06
07 if __name__ == "__main__":
08     sys.exit(main())
09'''