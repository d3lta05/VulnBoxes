<?php
// INTENTIONALLY VULNERABLE: unrestricted file upload.
// The only "check" is the accept= attribute in the HTML form, which the
// browser enforces and the server ignores. Any .php file uploaded here is
// executed by Apache when requested from /uploads/.
require __DIR__ . '/includes/header.php';

$msg = null;
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_FILES['receipt'])) {
    $name = basename($_FILES['receipt']['name']);
    $dest = __DIR__ . '/uploads/' . $name;
    if (move_uploaded_file($_FILES['receipt']['tmp_name'], $dest)) {
        $msg = "Receipt saved to <a href=\"/uploads/" . htmlspecialchars($name) . "\">/uploads/" . htmlspecialchars($name) . "</a>";
    } else {
        $msg = "Upload failed.";
    }
}
?>
<h1>Upload Expense Receipt</h1>
<?php if ($msg) echo "<div class=\"notice\">$msg</div>"; ?>
<form method="post" enctype="multipart/form-data" class="card">
  <p>Accepted formats: JPG, PNG</p>
  <input type="file" name="receipt" accept="image/png, image/jpeg" required>
  <button class="btn" type="submit">Upload</button>
</form>
<?php require __DIR__ . '/includes/footer.php'; ?>
