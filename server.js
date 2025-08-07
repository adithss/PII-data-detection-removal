// const express = require('express');
// const cookieParser = require('cookie-parser');
// const bodyParser = require('body-parser');
// const { OAuth2Client } = require('google-auth-library');
// const fetch = require('node-fetch');
// const path = require('path');
// const { pool } = require("./dbConfig");
// const bcrypt = require('bcrypt');
// const session = require('express-session');
// const flash = require('express-flash');
// const passport = require("passport");
// const zxcvbn = require('zxcvbn');

// const initializePassport = require('./passportConfig');

// initializePassport(passport);

// const app = express();
// const PORT = process.env.PORT || 3000;
// const CLIENT_ID = '41292810814-08qmi97kq500pfu9ncupvj590da566l8.apps.googleusercontent.com';  // Replace with your actual Google Client ID
// const CLIENT_SECRET = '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';  // Replace with your actual Google Client Secret
// const REDIRECT_URI = 'http://localhost:5000/oauth2callback';  // Replace with your Flask app's OAuth2 callback URL

// const oAuth2Client = new OAuth2Client(CLIENT_ID, CLIENT_SECRET, REDIRECT_URI);

// // Middleware
// app.set('view engine', 'ejs');
// app.use(express.json());
// app.use(cookieParser());
// app.use(bodyParser.urlencoded({ extended: false }));
// app.use(session({
//     secret: 'secret',
//     resave: false,
//     saveUninitialized: false
// }));
// app.use(passport.initialize());
// app.use(passport.session());
// app.use(flash());
// app.use(express.static(path.join(__dirname, 'public')));

// app.get('/', (req, res) => {
//     res.render('login');
// });

// app.get('/users/signup', (req, res) => {
//     res.render('signup');
// });

// app.get('/users/login', (req, res) => {
//     res.render('login');
// });

// app.get('/forgotpassword', (req, res) => {
//     res.render('forgotpassword');
// });

// app.get('/redirect_to_flask', (req, res) => {
//     res.redirect('http://localhost:5000');
// });

// app.post('/users/signup', async (req, res) => {

//     let { name, email, password, password2 } = req.body;
//     let errors = [];

//     console.log({
//         name,
//         email,
//         password,
//         password2
//     });

//     if (!name || !email || !password || !password2) {
//       errors.push({ message: "Please enter all fields "});
//     }

//     if(password.length < 8){
//       errors.push({ message: "Password should be atleast 8 characters"});

//     }

//     function containsAlphabet(str) {
//       return /[A-Za-z]/.test(str);
//     }

//     function containsNumber(str) {
//       return /[0-9]/.test(str);
//     }

//     function containsSpecialCharacter(str) {
//       return /[@$!%*?&]/.test(str);
//     }

//     if (!containsAlphabet(password)) {
//       errors.push({ message: "Password should contain at least one alphabet" });
//     }

//     if (!containsNumber(password)) {
//       errors.push({ message: "Password should contain at least one number" });
//     }

//     if (!containsSpecialCharacter(password)) {
//       errors.push({ message: "Password should contain at least one special character" });
//     }

//     const passwordStrength = zxcvbn(password);
//     if (passwordStrength.score < 3) {
//         errors.push({ message: "Password is too weak. Please choose a stronger password." });
//     }
//     if(errors.length > 0)
//       {
//           res.render('signup', { errors });
//       }

//     else{
//       //form validation has passed

//         hashedPassword = await bcrypt.hash(password, 10);
//         console.log(hashedPassword);

//         pool.query(
//           `SELECT * FROM users
//           WHERE email = $1` ,
//           [email],
//           (err, results) => {
//               if (err) {
//                   throw err;
//               }

//               console.log(results.rows);

//               if(results.rows.length > 0){
//                   errors.push({message: "Email already registered"});
//                   res.render('signup', {errors});
//               }else{
//                   pool.query(
//                       `INSERT INTO users (name, email, password)
//                       VALUES ($1, $2, $3)
//                       RETURNING id, password`,
//                       [name, email, hashedPassword],
//                       (err, results) => {
//                           if (err){
//                               throw err;
//                           }
//                           console.log(results.rows);
//                           req.flash('success_msg', "You are now registered.Please log in")
//                           res.redirect("/users/login");

//                       }
//                   );
//               }
//           }
//       );
//   }});

// app.get('/oauth2callback', async (req, res) => {
//     const { code } = req.query;
//     try {
//         const { tokens } = await oAuth2Client.getToken({
//             code,
//             redirect_uri: REDIRECT_URI
//         });
//         oAuth2Client.setCredentials(tokens);

//         // Example: Get user info from Google using OAuth2 token
//         const userResponse = await fetch('https://www.googleapis.com/oauth2/v3/userinfo', {
//             headers: {
//                 Authorization: `Bearer ${tokens.id_token}`
//             }
//         });

//         const userData = await userResponse.json();

//         // Example: Redirect to Flask app with user info (adjust URL as needed)
//         res.redirect('http://localhost:5000/oauth2callback?token=' + tokens.id_token);

//     } catch (error) {
//         console.error('Error handling OAuth callback:', error);
//         res.redirect('/');
//     }
// });

// app.post("/users/login", passport.authenticate("local", {
//     successRedirect: "/redirect_to_flask",
//     failureRedirect: "/users/login",
//     failureFlash: true
// }));

// app.listen(PORT, () => {
//     console.log(`Server running on port ${PORT}`);
// });

const express = require("express");
const cookieParser = require("cookie-parser");
const bodyParser = require("body-parser");
const { OAuth2Client } = require("google-auth-library");
const fetch = require("node-fetch");
const path = require("path");
const { pool } = require("./dbConfig");
const bcrypt = require("bcrypt");
const session = require("express-session");
const flash = require("express-flash");
const passport = require("passport");
const zxcvbn = require("zxcvbn");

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
  })
);
app.use(passport.initialize());
app.use(passport.session());
app.use(flash());
app.use(express.static(path.join(__dirname, "public")));

app.get("/", (req, res) => {
  res.render("login");
});

app.get("/users/signup", (req, res) => {
  res.render("signup");
});

app.get("/users/login", (req, res) => {
  res.render("login");
});

app.get("/forgotpassword", (req, res) => {
  res.render("reset_password");
});

app.get("/redirect_to_flask", (req, res) => {
  res.redirect("http://localhost:5000");
});

app.post("/users/signup", async (req, res) => {
  let { name, email, password, password2 } = req.body;
  let errors = [];

  console.log({
    name,
    email,
    password,
    password2,
  });

  if (!name || !email || !password || !password2) {
    errors.push({ message: "Please enter all fields " });
  }

  if (password.length < 8) {
    errors.push({ message: "Password should be atleast 8 characters" });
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
    //form validation has passed

    hashedPassword = await bcrypt.hash(password, 10);
    console.log(hashedPassword);

    pool.query(
      `SELECT * FROM users 
          WHERE email = $1`,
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
          pool.query(
            `INSERT INTO users (name, email, password)
                      VALUES ($1, $2, $3)
                      RETURNING id, password`,
            [name, email, hashedPassword],
            (err, results) => {
              if (err) {
                throw err;
              }
              console.log(results.rows);
              req.flash("success_msg", "You are now registered.Please log in");
              res.redirect("/users/login");
            }
          );
        }
      }
    );
  }
});

app.get("/oauth2callback", async (req, res) => {
  const { code } = req.query;
  try {
    const { tokens } = oAuth2Client.getToken({
      code,
      redirect_uri: REDIRECT_URI,
    });
    oAuth2Client.setCredentials(tokens);

    // Example: Get user info from Google using OAuth2 token
    const userResponse = await fetch(
      "https://www.googleapis.com/oauth2/v3/userinfo",
      {
        headers: {
          Authorization: `Bearer ${tokens.id_token}`,
        },
      }
    );

    const userData = await userResponse.json();

    // Example: Redirect to Flask app with user info (adjust URL as needed)
    res.redirect(
      "http://localhost:5000/oauth2callback?token=" + tokens.id_token
    );
  } catch (error) {
    console.error("Error handling OAuth callback:", error);
    res.redirect("/");
  }
});

app.post(
  "/users/login",
  passport.authenticate("local", {
    successRedirect: "/redirect_to_flask",
    failureRedirect: "/users/login",
    failureFlash: true,
  })
);

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
