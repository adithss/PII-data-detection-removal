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

const initializePassport = require("./passportConfig");

initializePassport(passport);

const app = express();
const PORT = process.env.PORT || 3000;
const CLIENT_ID =
  "41292810814-08qmi97kq500pfu9ncupvj590da566l8.apps.googleusercontent.com"; // Replace with your actual Google Client ID
const CLIENT_SECRET = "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"; // Replace with your actual Google Client Secret
const REDIRECT_URI = "http://localhost:5000/oauth2callback"; // Replace with your Flask app's OAuth2 callback URL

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
  res.redirect("http://localhost:5000");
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
      "http://localhost:5000/oauth2callback?token=" + tokens.id_token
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
        "http://localhost:5000/api/data",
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
      res.redirect("http://localhost:5000");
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

// Start server
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
