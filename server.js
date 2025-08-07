const express = require("express");
const cookieParser = require("cookie-parser");
const bodyParser = require("body-parser");
const { OAuth2Client } = require("google-auth-library");
const path = require("path");
const { pool } = require("./dbConfig");
const bcrypt = require("bcrypt");
const session = require("express-session");
const flash = require("express-flash");
const passport = require("passport");
const zxcvbn = require("zxcvbn");
const axios = require("axios");
const os = require("os");
const initializePassport = require("./passportConfig");
const { Client } = require("pg");
const { debug } = require("console");
const DB_USER = process.env.DB_USER;
const DB_PASSWORD = process.env.DB_PASSWORD;
const DB_PORT = process.env.DB_PORT; // Change if different
const DB_HOST = process.env.DB_HOST;
require("dotenv").config({ path: "./db.env" });
const { Pool } = require("pg");
const fs = require("fs");

initializePassport(passport);
debug;
const app = express();
const PORT = process.env.PORT || 3000;
const CLIENT_ID =
  "41292810814-08qmi97kq500pfu9ncupvj590da566l8.apps.googleusercontent.com"; // Replace with your actual Google Client ID
const CLIENT_SECRET = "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"; // Replace with your actual Google Client Secret
const REDIRECT_URI = "http://127.0.0.1:5000/oauth2callback"; // Replace with your Flask app's OAuth2 callback URL

const oAuth2Client = new OAuth2Client(CLIENT_ID, CLIENT_SECRET, REDIRECT_URI);

// Middleware
app.set("view engine", "ejs");
app.use(express.json());
app.use(cookieParser());
app.use(bodyParser.urlencoded({ extended: false }));
app.use(
  session({
    secret: "secret",
    resave: false,
    saveUninitialized: false,
    cookie: { secure: false },
  })
);
app.use(passport.initialize());
app.use(passport.session());
app.use(flash());
app.use(express.static(path.join(__dirname, "public")));

// Routes

// Render login page
app.get("/", (req, res) => {
  res.render("login");
});

// Render signup page
app.get("/users/signup", (req, res) => {
  res.render("signup");
});

// Render login page
app.get("/users/login", (req, res) => {
  res.render("login");
});

// Render forgot password page
app.get("/forgotpassword", (req, res) => {
  res.render("forgotpassword");
});

// Redirect to Flask app
app.get("/redirect_to_flask", (req, res) => {
  res.redirect("http://127.0.0.1:5000");
});

// Handle user signup
app.post("/users/signup", async (req, res) => {
  let { name, email, password, password2 } = req.body;
  let errors = [];

  console.log({ name, email, password, password2 });

  // Validate form inputs
  if (!name || !email || !password || !password2) {
    errors.push({ message: "Please enter all fields " });
  }
  if (password.length < 8) {
    errors.push({ message: "Password should be at least 8 characters" });
  }
  function containsAlphabet(str) {
    return /[A-Za-z]/.test(str);
  }
  function containsNumber(str) {
    return /[0-9]/.test(str);
  }
  function containsSpecialCharacter(str) {
    return /[@$!%*?&]/.test(str);
  }
  if (!containsAlphabet(password)) {
    errors.push({ message: "Password should contain at least one alphabet" });
  }
  if (!containsNumber(password)) {
    errors.push({ message: "Password should contain at least one number" });
  }
  if (!containsSpecialCharacter(password)) {
    errors.push({
      message: "Password should contain at least one special character",
    });
  }
  const passwordStrength = zxcvbn(password);
  if (passwordStrength.score < 3) {
    errors.push({
      message: "Password is too weak. Please choose a stronger password.",
    });
  }
  if (errors.length > 0) {
    res.render("signup", { errors });
  } else {
    // Form validation has passed
    const hashedPassword = await bcrypt.hash(password, 10);
    console.log(hashedPassword);

    // Check if email already exists in the users table
    pool.query(
      `SELECT * FROM users WHERE email = $1`,
      [email],
      (err, results) => {
        if (err) {
          throw err;
        }
        console.log(results.rows);
        if (results.rows.length > 0) {
          errors.push({ message: "Email already registered" });
          res.render("signup", { errors });
        } else {
          // Check if email already exists in the sso_users table
          pool.query(
            `SELECT 1 FROM sso_users WHERE email = $1`,
            [email],
            (err, results) => {
              if (err) {
                console.error("Error checking email:", err);
                return;
              }
              if (results.rows.length > 0) {
                // Email already exists, skip the create database part
                console.log("Email already exists in sso_users table");
                req.flash("success_msg", "Email already exists! Please login");
                res.redirect("/users/login");
              } else {
                // Email does not exist, create new user
                let dbName = email.replace(/@/g, "_").replace(/\./g, "k");
                pool.query(
                  `INSERT INTO users (name, email, password, database_name)
                   VALUES ($1, $2, $3, $4)
                   RETURNING id, password, database_name`,
                  [name, email, hashedPassword, dbName],
                  (err, results) => {
                    if (err) {
                      throw err;
                    }
                    console.log(results.rows);
                    req.flash(
                      "success_msg",
                      "You are now registered. Please log in"
                    );
                    res.redirect("/users/login");
                  }
                );
                createUserDatabase(email);
              }
            }
          );
        }
      }
    );
  }
});

// Handle OAuth2 callback
app.get("/oauth2callback", async (req, res) => {
  const { code } = req.query;
  try {
    const { tokens } = await oAuth2Client.getToken({
      code,
      redirect_uri: REDIRECT_URI,
    });
    oAuth2Client.setCredentials(tokens);

    // Get user info from Google using OAuth2 token
    const userResponse = await fetch(
      "https://www.googleapis.com/oauth2/v3/userinfo",
      {
        headers: {
          Authorization: `Bearer ${tokens.id_token}`,
        },
      }
    );

    const userData = await userResponse.json();

    // Redirect to Flask app with user info
    res.redirect(
      "http://127.0.0.1:5000/oauth2callback?token=" + tokens.id_token
    );
  } catch (error) {
    console.error("Error handling OAuth callback:", error);
    res.redirect("/");
  }
});

// Handle user login
app.post(
  "/users/login",
  passport.authenticate("local", {
    failureRedirect: "/users/login",
    failureFlash: true,
  }),
  async (req, res) => {
    console.log("User authenticated");

    const data = { name: req.user.name, email: req.user.email };

    try {
      const response = await axios.post(
        "http://127.0.0.1:5000/api/data",
        data,
        {
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      console.log("Success:", response.data);
      req.session.user = { name: "name", email: "email" };

      // Redirect the user to the profile page after successful login and data send
      res.redirect("http://127.0.0.1:5000");
    } catch (error) {
      console.error("Error:", error);
      res.redirect("/users/login");
    }
  }
);

// Handle user logout
app.get("/logout", (req, res) => {
  console.log("working");
  req.logout((err) => {
    if (err) {
      return next(err);
    }
    console.log(session["user"]);

    session.user = {};
    console.log(session["user"]);
    res.redirect("/users/login"); // Redirect to login or home page after logout
  });
});

// Check session
app.get("/session", (req, res) => {
  if (req.session.user) {
    res.json({ loggedIn: true, user: req.session.user });
  } else {
    res.json({ loggedIn: false });
  }
});

async function createUserDatabase(userEmail) {
  if (!userEmail) {
    throw new Error("No user email provided.");
  }

  const dbName = userEmail.replace("@", "_").replace(".", "k");

  const defaultConnectionString = `postgresql://${DB_USER}:${DB_PASSWORD}@${DB_HOST}:${DB_PORT}/${"login"}`;
  const newDatabaseConnectionString = `postgresql://${DB_USER}:${DB_PASSWORD}@${DB_HOST}:${DB_PORT}/${dbName}`;

  const ssl = {
    rejectUnauthorized: false, // Adjust based on your SSL requirements
  };

  const isProduction = process.env.NODE_ENV === "production";

  // Create the new user database
  const defaultPool = new Pool({
    connectionString: defaultConnectionString,
    ssl: isProduction ? { rejectUnauthorized: false } : ssl,
  });

  const newDatabasePool = new Pool({
    connectionString: newDatabaseConnectionString,
    ssl: isProduction ? { rejectUnauthorized: false } : ssl,
  });

  try {
    // Connect to the default database to create the new database
    await defaultPool.connect();
    await defaultPool.query(`CREATE DATABASE "${dbName}"`);
    console.log(`Database ${dbName} created successfully.`);

    // Connect to the new user database to create tables
    await newDatabasePool.connect();
    console.log("Connected to the new database.");

    // Create the files table
    await newDatabasePool.query(`
      CREATE TABLE files (
        id BIGSERIAL PRIMARY KEY,
        file_name VARCHAR(255),
        file_data BYTEA,
        file_type VARCHAR(100),
        file_size BIGINT,
        is_sensitive BOOLEAN,
        is_deleted BOOLEAN
      );
    `);

    // Create the slackusers table
    await newDatabasePool.query(`
      CREATE TABLE slackusers (
        slack_user_id VARCHAR(255) PRIMARY KEY,
        user_name VARCHAR(255),
        email VARCHAR(255)
      );
    `);

    // Create the logged_messages table
    await newDatabasePool.query(`
      CREATE TABLE logged_messages (
        timestamp TIMESTAMP WITHOUT TIME ZONE,
        user_id VARCHAR(255),
        channel VARCHAR(255),
        message_text TEXT,
        file_id BIGINT,
        type VARCHAR(50),
        is_sensitive BOOLEAN,
        is_deleted BOOLEAN
      );
    `);

    // Create the sensitive_pattern table
    await newDatabasePool.query(`
      CREATE TABLE sensitive_pattern (
        timestamp TIMESTAMP WITHOUT TIME ZONE,
        user_name VARCHAR(200),
        sensitive_pattern VARCHAR(100),
        CONSTRAINT unique_user_timestamp UNIQUE (user_name, timestamp)
      );
    `);

    console.log(`Tables created successfully in database ${dbName}.`);
  } catch (err) {
    console.error("Error creating user database or tables:", err);
    throw err;
  } finally {
    // Ensure connections are closed
    await defaultPool.end();
    await newDatabasePool.end();
  }
}

// Start server
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
