<h1>Prototipo de sistema DRM</h1>
<h3>¿Qué es este proyecto?</h3>
<p>En la asignatura de Seguridad y Gestión de Derechos Digitales de nuestro grado, se nos propuso el proyecto de crear nuestro propio sistema DRM, un prototipo de sistema de protección de contenido que siguiese los principio fundamentales. Sabiendo que los distintos sistemas DRM siguen los mismos fundamentos pero sigue distintos modos de funcionamiento, el profesor quería que le mostraramos nuestra propia propuesta.</p>
<p>Algunos de los requisitos eran: 
  <ul>
    <li>El cliente estuviera separado en una aplicación de usuario (UA), un módulo de desencriptación de contenidos (CMD), un servidor de licencias y uno de conteniidos.</li>
    <li>La comunicación entre la UA y el CMD, entre la UA y el servidor de contenidos, debían estar encriptadascon cifrador simétrico cuya clave tenía que haberse establecido previamente con encriptación asimetrica.</li>
    <li>Los contenidos del servidor de contenidos debían ser imágenes o vídeos que estuvieran en claro o encriptados con AES CBC o CTR.</li>
    <li>Para pedir las licencias se debía firmar el mensaje que se iba a mandar de la UA al servidor de licencias debía estar firmado con RSA.</li>
  </ul>
</p>
<p>Pero en general, el producto final debería quedar con este flujo de comunicaciones:</p>
<img width="650" height="262" alt="image" src="https://github.com/user-attachments/assets/b5c0662e-d936-4819-8cba-158c02247e8f" />
<p>Una vez puestos en contexto, vamos a ver la propuesta que programamos mi equipo y yo.</p>

<h3>Antes de ver cómo funciona la aplicación ¿Qué debemos saber?</h3>
<h4>Encriptación de contenidos</h4>
<p>Como se puede ver en el repositorio, hay una carpeta llamada "Generadores de cifrados", en esta carpeta nos vamos a encontrar 3 ficheros importantes para crear las claves RSA, las licencias de contenido y para encriptar el contenido:</p>
<ul>
  <li><b>Cifrador de archivos:</b> Este archivo sirve para cifrar un fichero que puede ser imagen o vídeo. Ponemos la ruta archivo que queremos encriptar en la variable <code>fichero_entrada</code> y la ruta dónde quieres que se guarde el fichero en <code>ruta_licencias</code>. Ahora mismo el fichero está programado de tal manera que cifre el archivo que tu le pongas en AES CBC, por eso se le añade un padding de 16 bytes y en la línea 28 está configurado en CBC. Para que se pueda cifrar en CTR (esto es lo que hemos hecho a lo largo del proyecto), hemos ido cambiando la configuración de la línea 28 y quitando el padding junto al unpadder del descifrador. Este fichero te cifra el archivo que le pongas y lo guarda en la ruta que le hayas puesto, además te devuelve por consola primero la clave con la que se puede descifrar el contenido, después el vector de inicialización y te muestra el contenido cifrado. Estos datos (menos el contenido cifrado), van a servir para ponerlos en el manifiesto del mismo contenido.Se debe ejecutar cada vez que se quiera añadir un archivo cifrado a la base de datos.</li>
  <li><b>cifrador_licencias:</b> Este archivo</li>
</ul>
