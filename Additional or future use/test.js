const { Client } = require('pg');

const client = new Client({
  user: 'Anjith',
  host: 'slacl-pii.ctq2ogckmlm7.eu-north-1.rds.amazonaws.com',
  database: 'login',
  password: 'Iameditor2.0',
  port: 5432, // PostgreSQL default port
  ssl: {
    // You can configure SSL options if required
    rejectUnauthorized: false, // Set to false if using self-signed certificates
  },
});

client.connect()
  .then(() => console.log('Connected'))
  .catch(err => console.error('Connection error', err))
  .finally(() => client.end());
