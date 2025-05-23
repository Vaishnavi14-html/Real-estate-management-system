<?php
include 'db.php';

$sql = "SELECT * FROM property";
$result = $conn->query($sql);

$properties = array();
while ($row = $result->fetch_assoc()) {
    $properties[] = $row;
}
echo json_encode($properties);
?>
