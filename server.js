const express = require('express');
const cookieParser = require('cookie-parser');
const bodyParser = require('body-parser');
const { OAuth2Client } = require('google-auth-library');
const path = require('path'); // Import the path module
const { pool } = require("./dbConfig");
const bcrypt = require('bcrypt');
const session = require('express-session');
const flash = require('express-flash');
const passport = require("passport");
const zxcvbn = require('zxcvbn');

const initializePassport = require('./passportConfig');

initializePassport(passport);



const app = express();
const PORT = process.env.PORT || 5000;
const CLIENT_ID = '699821298693-gl01l4vmvjs29cmq5mqpvrtm3tjakmeb.apps.googleusercontent.com';
const CLIENT_SECRET = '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';
const REDIRECT_URI = 'http://localhost:5000/oauth2callback';

const oAuth2Client = new OAuth2Client(CLIENT_ID, CLIENT_SECRET, REDIRECT_URI);



// Middleware
app.set('view engine', 'ejs');
app.use(express.json());
app.use(cookieParser());
app.use(bodyParser.urlencoded({ extended: false }));
app.use(session({
    secret: 'secret',

    resave: false,


    saveUnitialized: false

})
);
app.use(passport.initialize());
app.use(passport.session());
app.use(flash());

app.use(express.static(path.join(__dirname, 'public')));

app.get('/', (req, res) => {
    res.render('login');
});


app.get('/users/signup', (req, res) => {
    res.render('signup');
});

// Route for rendering the login page
app.get('/users/login', (req, res) => {
    res.render('login');
});

app.get('/users/admin_portal',  (req, res) => {
   res.render('admin_portal');
});

app.get('/help', (req, res) => {
    res.render('help'); 
});

app.get('/home', (req, res) => {
    res.render('home'); 
});

app.get('/feedback', (req, res) => {
    res.render('feedback'); 
});

app.get('/analytics', (req, res) => {
    res.render('analytics'); 
});

app.get('/control', (req, res) => {
    res.render('control'); 
});

app.get('/slack_analytics', (req, res) => {
    res.render('slack_analytics'); 
});

app.get('/slack_control', (req, res) => {
    res.render('slack_control'); 
});

app.get('/checkbox', (req, res) => {
    res.render('checkbox'); 
});

app.get('/forgotpassword', (req, res) => {
    res.render('forgotpassword'); 
});

app.get('/users/logout', (req, res, next) => {
    req.logout((err) => {
        if (err) {
            return next(err);
        }
        req.flash('success_msg', "You have logged out");
        res.redirect('/users/login');
    });
});

app.post('/users/signup', async (req, res) => {

  let { name, email, password, password2 } = req.body;
  let errors = [];

  console.log({
      name,
      email,
      password,
      password2
  });

 

  if (!name || !email || !password || !password2) {
    errors.push({ message: "Please enter all fields "});
  }

  //if(password.length < 6){
    //errors.push({ message: "Password should be atleast 6 characters"});

  //}
  const passwordStrength = zxcvbn(password);
  if (passwordStrength.score < 3) {
      errors.push({ message: "Password is too weak. Please choose a stronger password." });
  }
  if(errors.length > 0)
    {
        res.render('signup', { errors });
    }
  
  else{
    //form validation has passed

      hashedPassword = await bcrypt.hash(password, 10);
      console.log(hashedPassword);

      pool.query(
        `SELECT * FROM users 
        WHERE email = $1` , 
        [email], 
        (err, results) => {
            if (err) {
                throw err;
            }
            
            console.log(results.rows);

            if(results.rows.length > 0){
                errors.push({message: "Email already registered"});
                res.render('signup', {errors});
            }else{
                pool.query(
                    `INSERT INTO users (name, email, password)
                    VALUES ($1, $2, $3)
                    RETURNING id, password`,
                    [name, email, hashedPassword], 
                    (err, results) => {
                        if (err){
                            throw err;
                        }
                        console.log(results.rows);
                        req.flash('success_msg', "You are now registered.Please log in")
                        res.redirect("/users/login");
                    


                    }
                );
            }
        }
    );
}
  
  
  
});
app.get('/oauth2callback', async (req, res) => {
    const { code } = req.query;
    try {
        const { tokens } = await oAuth2Client.getToken(code);
        oAuth2Client.setCredentials(tokens);
        res.redirect('/users/admin_portal');
    } catch (error) {
        console.error('Error getting tokens:', error);
        res.redirect('/');
    }
});

app.post("/users/login",
    passport.authenticate("local", {
      successRedirect: "/users/admin_portal",
      failureRedirect: "/users/login",
      failureFlash: true
    })
  );

  
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});