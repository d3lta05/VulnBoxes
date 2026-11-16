<?php require __DIR__ . '/includes/header.php'; ?>
<h1>Pinecrest Employee Portal</h1>
<p>Welcome to the Pinecrest Logistics intranet. This site is only reachable from the corporate network.</p>
<div class="grid">
  <div class="card">
    <h3>Expense Receipts</h3>
    <p>Upload a photo of your receipt and Finance will process it within 6-8 business weeks.</p>
    <a class="btn" href="/upload.php">Upload a receipt</a>
  </div>
  <div class="card">
    <h3>Announcements</h3>
    <ul>
      <li>The new dev label service is live at <code>dev.pinecrest.local</code>.</li>
      <li>IT reminder: the DNS server is <code>dns01</code>. Please stop asking.</li>
      <li>Database migration to <code>db01</code> is complete.</li>
    </ul>
  </div>
  <div class="card">
    <h3>Directory</h3>
    <p>IT Operations: J. Smith (ext. 4410)<br>Database team: DB Admin (ext. 4420)</p>
  </div>
</div>
<?php require __DIR__ . '/includes/footer.php'; ?>
