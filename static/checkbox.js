var languages = [
  "General",
  "Java",
  "Python",
  "JavaScript",
  "C",
  "Ruby",
  "PHP",
  "Swift",
  "TypeScript",
  "Go",
  "Kotlin",
  "Rust",
  "Perl",
  "Shell",
  "PowerShell",
  "SQL",
  "XML",
  "YAML",
  "JSON",
  "Bash",
  "R",
  "VBScript",
  "MATLAB",
  "Fortran",
  "Scala",
  "Groovy",
  "Clojure",
  "Lisp",
  "Erlang",
  "Elixir",
  "Markdown",
  "Assembly",
  "Prolog",
  "VHDL",
  "Verilog",
  "Tcl",
  "Ada",
  "Julia",
  "Scheme",
  "Crystal",
  "Haxe",
  "ReasonML",
  "OCaml",
  "F#",
  "Dart",
  "Eiffel",
  "Smalltalk",
  "Elm",
  "PureScript",
  "Racket",
  "Nim",
  "Lua",
  "Erl",
  "Apex",
  "Solidity",
  "Puppet",
  "QML",
];

var dropdown = document.getElementsByClassName("dropdown-btn");
var i;

for (i = 0; i < dropdown.length; i++) {
  dropdown[i].addEventListener("click", function () {
    this.classList.toggle("active");
    var dropdownContent = this.nextElementSibling;
    if (dropdownContent.style.display === "block") {
      dropdownContent.style.display = "none";
    } else {
      dropdownContent.style.display = "block";
    }
  });
}

function toggleLanguageSelection() {
  //var selectedOption = document.querySelector('input[name="selectionOption"]:checked').value;
  var languageSelectionDiv = document.getElementById("languageSelection");

  if (selectedOption === "choose") {
    var checkboxes = languages
      .map(function (language) {
        return (
          '<label><input type="checkbox" name="languageCheckbox" value="' +
          language +
          '"> ' +
          language +
          "</label>"
        );
      })
      .join("<br>");
    languageSelectionDiv.innerHTML = checkboxes;
  } else {
    languageSelectionDiv.innerHTML = "";
  }
}

function submitLanguages() {
  var selectedLanguages = [];
  var checkboxes = document.querySelectorAll(
    'input[name="languageCheckbox"]:checked'
  );
  checkboxes.forEach(function (checkbox) {
    selectedLanguages.push(checkbox.value);
  });

  // Send selected languages to the server
  fetch("/submit_languages", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ languages: selectedLanguages }),
  })
    .then((response) => response.json())
    .then((data) => {
      alert("Selected languages: " + selectedLanguages.join(", ")); // Show an alert with the message received from the server
    })
    .catch((error) => {
      console.error("Error:", error);
      // Handle error if needed
    });
}

document.addEventListener("DOMContentLoaded", function () {
  toggleLanguageSelection();
});
const dr = document.getElementById("dropbtn");

const dr2 = document.getElementById("btn1");
var selectedOption;
const selectbtn = document.getElementById("collapseWidthExample");
dr2.addEventListener("click", () => {
  dr2.style.background = "green";
  dr.style.background = "";
  console.log("this worked");
  selectedOption = "default";
  toggleLanguageSelection();

  selectbtn.classList.remove("show");
});

dr.addEventListener("click", () => {
  dr.style.background = "green";
  dr2.style.background = "";
  selectedOption = "choose";

  toggleLanguageSelection();
});
const patterndiv = document.getElementById("patterndivis");
const langdiv = document.getElementById("languagediv");
const patternbtn = document.getElementById("patternbtn");
const langbtn = document.getElementById("langbtn");
patterndiv.style.display = "none";
langbtn.style.fontSize = "15px";
patternbtn.style.fontSize = "10px";
patternbtn.addEventListener("click", () => {
  langdiv.style.display = "none";
  patternbtn.style.fontSize = "15px";
  langbtn.style.fontSize = "10px";
  patterndiv.style.display = "";
});
langbtn.addEventListener("click", () => {
  langdiv.style.display = "";
  patterndiv.style.display = "none";
  langbtn.style.fontSize = "15px";
  patternbtn.style.fontSize = "10px";
  selectbtn.classList.remove("show");
});
