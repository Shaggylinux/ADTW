<?php
$conexion = new mysqli("127.0.0.1", "root", "123", "hola");

if ($conexion->connect_error) {
    die("Error de conexión: " . $conexion->connect_error);
}

$sql = "SELECT * FROM persona";
$resultado = $conexion->query($sql);

if ($resultado->num_rows > 0) {
    while ($fila = $resultado->fetch_assoc()) {
        echo "ID: ".$fila['id'] . "<br>";
        echo "ID: ".$fila['nombre'] . "<br>";
    }
} else {
    echo "No hay resultados";
}

$fh = fopen('texto.txt','r');
while ($line = fgets($fh)) {
  echo($line);
}
fclose($fh);

$conexion->close();

