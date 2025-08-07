// require('dotenv').config({ path: './db.env' });


// const{ Pool } =require("pg");


// const isProduction = process.env.NODE_ENV === "production";


// const connectionString = `postgresql://${process.env.DB_USER}:${process.env.DB_PASSWORD}@${process.env.DB_HOST}:${process.env.DB_PORT}/${process.env.DB_DATABASE}`;


// const pool = new Pool({
//     connectionString: isProduction ? process.env.DATABASE_URL : connectionString

// });

// module.exports = { pool };
require('dotenv').config({ path: './db.env' });
const { Pool } = require('pg');
const fs = require('fs');
const path = require('path');

const isProduction = process.env.NODE_ENV === 'production';

// Load SSL certificate (if using SSL)
ssl= {
    // You can configure SSL options if required
    rejectUnauthorized: false, // Set to false if using self-signed certificates
  }

const connectionString = isProduction ? process.env.DATABASE_URL : `postgresql://${process.env.DB_USER}:${process.env.DB_PASSWORD}@${process.env.DB_HOST}:${process.env.DB_PORT}/${process.env.DB_DATABASE}`;

const pool = new Pool({
  connectionString: connectionString,
  ssl: isProduction ? { rejectUnauthorized: false } : ssl, // Enable SSL based on environment
});

module.exports = { pool };
