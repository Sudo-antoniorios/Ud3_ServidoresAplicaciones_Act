const express = require('express');
const app = express();

app.get('/', (req, res) => {
  res.send(`
    <h1>Antonio Ríos Casado</h1>
    <h2>Portfolio Profesional</h2>
    <p>Desarrollador Full Stack</p>
  `);
});

app.listen(3000, '0.0.0.0', () => {
  console.log('Servidor Node corriendo en puerto 3000');
});
