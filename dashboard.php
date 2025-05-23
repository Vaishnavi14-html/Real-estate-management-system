<?php
include 'db.php';
session_start();

if (!isset($_SESSION['buyer_id'])) {
    echo "Please login first! <a href='login.html'>Login here</a>";
    exit();
}

$buyer_id = $_SESSION['buyer_id'];

$sql = "SELECT * FROM buyer WHERE buyer_id='$buyer_id'";
$result = $conn->query($sql);
$buyer = $result->fetch_assoc();

// Display Buyer Profile
echo "<h1>Welcome, " . $buyer['name'] . "!</h1>";
echo "<p>Email: " . $buyer['contact_info'] . "</p>";
echo "<p>City: " . $buyer['city'] . "</p>";

// Fetch Interested Properties (Assuming there's a `wishlist` table)
$sql_properties = "SELECT * FROM property WHERE property_id IN 
                    (SELECT property_id FROM wishlist WHERE buyer_id='$buyer_id')";
$result_properties = $conn->query($sql_properties);

echo "<h2>Your Interested Properties:</h2>";
while ($row = $result_properties->fetch_assoc()) {
    echo "<p>" . $row['title'] . " - " . $row['location'] . " - ₹" . $row['price'] . "</p>";
}
?>
