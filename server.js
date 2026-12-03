// server.js
const express = require('express');
const path = require('path');

const app = express();
// Render provides a PORT environment variable.
// The preview tool supplies --port; Vercel and local start retain their defaults.
const portFlagIndex = process.argv.indexOf('--port');
const previewPort = portFlagIndex >= 0 ? process.argv[portFlagIndex + 1] : undefined;
const PORT = process.env.PORT || previewPort || 3000;

// Serve all static files (HTML, CSS, JS) from the 'public' folder
app.use(express.static(path.join(__dirname, 'public')));

// Start the server
app.listen(PORT, () => {
    console.log(`🚀 Server is live on port ${PORT}`);
});
