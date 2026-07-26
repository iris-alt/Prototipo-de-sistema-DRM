<h1>Prototipo de sistema DRM</h1>
<h3>¿Qué es este proyecto?</h3>
<p>En la asignatura de Seguridad y Gestión de Derechos Digitales de nuestro grado, se nos propuso el proyecto de crear nuestro propio sistema DRM, un prototipo de sistema de protección de contenido que siguiese los principio fundamentales. Sabiendo que los distintos sistemas DRM siguen los mismos fundamentos pero sigue distintos modos de funcionamiento, el profesor quería que le mostraramos nuestra propia propuesta.</p>
<p>Algunos de los requisitos eran: 
  <ul>
    <li>El cliente estuviera separado en una aplicación de usuario (UA), un módulo de desencriptación de contenidos (CMD), un servidor de licencias y uno de contenidos.</li>
    <li>La comunicación entre la UA y el CMD, entre la UA y el servidor de contenidos, debían estar encriptadascon cifrador simétrico cuya clave tenía que haberse establecido previamente con encriptación asimetrica.</li>
    <li>Los contenidos del servidor de contenidos debían ser imágenes o vídeos que estuvieran en claro o encriptados con AES CBC o CTR.</li>
    <li>Para pedir las licencias se debía firmar el mensaje que se iba a mandar de la UA al servidor de licencias debía estar firmado con RSA.</li>
  </ul>
</p>
<p>Pero en general, el producto final debería quedar con este flujo de comunicaciones:</p>
<img width="650" height="262" alt="image" src="https://github.com/user-attachments/assets/b5c0662e-d936-4819-8cba-158c02247e8f" />
<p>Una vez puestos en contexto, vamos a ver la propuesta que programamos mi equipo y yo.</p>

<h3>¿Cómo funciona este proyecto?</h3>
<video
    src="https://github.com/user-attachments/assets/1dbea173-bfd8-4d9a-9d66-32ff0f113f92"
    controls
    width="640">
</video>
<h3>¿Cómo ejecuto los archivos?</h3>
<h4>Aplicación</h4>
<p>Para utilizar la aplicación tal y como está, se deben abrir los 4 archivos que están en la carpeta proyecto y primero ejecutar los servidores, después el CMD y por último la UA</p>
<h4>Añadir ficheros a la base de datos</h4>
<p>Si se quiere añadir un fichero en claro, solo se tiene que añadir el fichero en el repositorio <code>Base_de_datos</code> y crear un manifiesto como los que ya hay de ejemplo con el nombre <code>manifiesto_nombredelfichero.txt</code>, y su contenido debe ser: {'cifrado':'no','modo':'', 'url':'','keyID':'','iv':''}. Por otra parte, si se quiere añadir un fichero cifrado, se debe seguir los siguientes pasos:
<ol>
  <li>Cifrar el fichero: Con el fichero <code>Generadores de cifrados/cifrador de archivos.py</code>, cifrar el archivo que queramos cifrar, por defecto el archico cifra en CBC, si se quiere cifrar con CTR se debe modificar el archivo. Coger las claves (key e iv) para guardarlas en el manifiesto</li>
  <li>Añadir licencia: Poner el key junto al key_ID que elijas en el archivo en claro de <code>Base_de_datos/licencias.txt</code> y cifrar ese mismo archivo ejecutando el archivo <code>Generadores de cifrados/cifrador_licencias.py</code></li>
  <li>Añadir manifiesto: Crear en la base de datos un manifiesto con el nombre <code>manifiesto_nombredelfichero.txt</code> cuyo contenido sea {'cifrado':'si','modo':'', 'url':'','keyID':'','iv':''}
    <ul>
      <li><code>modo</code>:CBC o CTR</li>
      <li><code>url</code>:Nada</li>
      <li><code>keyID</code>: Poner el mismo keyID que se ha elegido en el archivo licencias.txt
      <li><code>iv</code>:Poner el iv que te ha devuelto <code>Generadores de cifrados/cifrador de archivos.py</code></li>
      </li></li>
</ol></p>
