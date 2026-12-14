<?php
if ($_SERVER['REQUEST_METHOD'] === 'GET') { echo '<form method="post" enctype="multipart/form-data"><input type="file" name="file"><button>Upload</button></form>'; exit; }
if (!isset($_FILES['file'])) { http_response_code(400); exit('Missing file'); }
$name = basename($_FILES['file']['name']);
$ext = strtolower(pathinfo($name, PATHINFO_EXTENSION));
if ($ext === 'php') { http_response_code(415); exit('Blocked extension'); }
$dest = __DIR__ . '/uploads/' . $name;
if (!move_uploaded_file($_FILES['file']['tmp_name'], $dest)) { http_response_code(500); exit('Upload failed'); }
echo 'Uploaded: ' . htmlspecialchars($name, ENT_QUOTES, 'UTF-8');
