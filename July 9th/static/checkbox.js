    // /* Loop through all dropdown buttons to toggle between hiding and showing its dropdown content - This allows the user to have multiple dropdowns without any conflict */
    // var dropdown = document.getElementsByClassName("dropdown-btn");
    // var i;
    
    // for (i = 0; i < dropdown.length; i++) {
    //   dropdown[i].addEventListener("click", function() {
    //     this.classList.toggle("active");
    //     var dropdownContent = this.nextElementSibling;
    //     if (dropdownContent.style.display === "block") {
    //       dropdownContent.style.display = "none";
    //     } else {
    //       dropdownContent.style.display = "block";
    //     }
    //   });
    // }
    // const dr=document.getElementById("dropbtn");
    
    // const dr2=document.getElementById("btn1");
    // var selectedOption 
    // const selectbtn=document.getElementById("collapseWidthExample");
    // dr2.addEventListener('click',()=>
    // {
    //     dr2.style.background="green";
    //     dr.style.background="";
    //     console.log("this worked");
    //     selectedOption = "default";
    //    toggleLanguageSelection();

    // selectbtn.classList.remove("show");
    //    })
    // dr.addEventListener('click',()=>
    // { 
    //     dr.style.background="green";
    //     dr2.style.background="";
    //     selectedOption = "choose";
     
    //     toggleLanguageSelection()})
    // // Simulated dictionary of languages and patterns (replace with actual data)
    // var languagePatterns = {
    //         //General programming keywords and constructs
    //         "General" :["\\bclass\\b", "\\bdef\\b", "\\bimport\\b","\\bfrom\\b", "\\bfunction\\b", 
    //         "public\\b", "private\\b", "protected\\b", "\\bvoid\\b", "\\#include\\b", 
    //         "console\\.log\\b", "\\bprint\\b", "System\\.out\\.println\\b", "\\bnew\\b",
    //         "\\bvar\\b", "\\blet\\b", "\\bconst\\b", "\\bif\\s*\\(", "\\belse\\s*\\{"],
            
    //         // Java specific
    //        "Java" :['\\b(public|private|protected)?\\s*(abstract\\s+)?\\s*class\\s+\\w+\\s*(extends\\s+\\w+\\s*)?(implements\\s+\\w+\\s*)?\\s*{',
    //         '\\b(public|private|protected)?\\s*(static\\s+)?\\s*\\w+\\s+\\w+\\s*\\(.?\\)\\s{',
    //         '\\bimport\\s+[\\w\\.]+\\s*;',
    //         '\\bint\\b', '\\bfloat\\b', '\\bdouble\\b', '\\bboolean\\b', '\\bchar\\b', '\\bnew\\b', '\\breturn\\b', '\\bvoid\\b', 
    //         '\\bstatic\\b', '\\bfinal\\b', '\\bthis\\b', '\\bextends\\b', '\\bimplements\\b', '\\bif\\s*\\(.?\\)\\s{', '\\belse\\s*{', 
    //         '\\bfor\\s*\\(.?\\)\\s{', '\\bwhile\\s*\\(.?\\)\\s{', '\\bswitch\\s*\\(.?\\)\\s{', '\\bcase\\s+.*?:', 'System\\.out\\.println\\b'],
    
    //         // Python specific
    //         "Python":['\\bdef\\b', '\\bclass\\b', '\\bimport\\b', '\\bfrom\\b', '\\bself\\b', '\\bTrue\\b', '\\bFalse\\b', '\\bNone\\b', '\\band\\b', '\\bor\\b', 
    //         '\\bif\\b', '\\belif\\b', '\\belse\\b', '\\bfor\\b', '\\bin\\b', '\\bwhile\\b', '\\btry\\b', '\\bexcept\\b', '\\bprint\\b', '\\breturn\\b'],
    
    //         // JavaScript specific
    //         "Javascript" :['\\bfunction\\b', '\\bconst\\b', '\\blet\\b', '\\bvar\\b', '\\breturn\\b', 
    //         '\\bawait\\b', '\\basync\\b', '\\bthrow\\b', '\\btry\\b', '\\bcatch\\b'],
    
    //         // C/C++ specific
    //         "C":['\\bvoid\\b', '\\bstruct\\b', '\\bunion\\b', '\\btypedef\\b', '\\benum\\b', 
    //         '\\bsizeof\\b', '\\bprintf\\b', '\\bscanf\\b', '\\bmalloc\\b', '\\bfree\\b'],
    
    //         // Ruby specific
    //         "Ruby":["\brequire\b", "\binclude\b", "\bdef\b", "\bend\b", "\bmodule\b",
    //         "\bclass\b", "\bunless\b", "\buntil\b", "\bdo\b", "\bnext\b", "\bbreak\b"],
            
    //         // PHP specific
    //         "PHP":["\b<?php\b", "\bnamespace\b", "\buse\b", "\brequire\b", "\brequire_once\b",
    //         "\becho\b", "\bprint\b", "\bforeach\b", "\bwhile\b","\btry\b","\bcatch\b"],
            
    //         //Swift specific
    //         "Swift":["\bfunc\b", "\binit\b", "\bdeinit\b","\bstruct\b", "\benum\b", 
    //         "\bprotocol\b", "\bextension\b", "\bguard\b","\bdefer\b","\bmutating\b","\bimport\b", 
    //         "\bstruct\b", "\bfunc\b", "\bextension\b"],
            
    //         //TypeScript specific
    //         "Typescript":["\binterface\b", "\btype\b", "\bnamespace\b", "\basync\b", "\bawait\b",
    //         "\bimplements\b", "\breadonly\b", "\bstatic\b", "\bconstructor\b"],
            
    //         //Go specific
    //         "Go":["\bpackage\b", "\bfunc\b", "\bvar\b", "\bconst\b", "\bdefer\b",
    //         "\bgo\b", "\bchan\b", "\binterface\b", "\bstruct\b", "\btype\b"],
            
    //         //Kotlin specific
    //         "Kotlin":["\bfun\b", "\bval\b", "\bvar\b", "\bclass\b", "\binterface\b", 
    //         "\bobject\b", "\bif\b", "\belse\b", "\bwhen\b", "\bwhile\b",
    //         "\bimport\b", "\bstruct\b", "\bfunc\b", "\bextension\b"],
            
    //         //Rust specific
    //         "Rust":["\bfn\b", "\bmod\b", "\bstruct\b", "\benum\b", "\bimpl\b",
    //         "\buse\b", "\btrait\b", "\bunsafe\b", "\bas\b", "\blet\b"],
            
    //         //Perl specific
    //         "Perl":["\bsub\b", "\bmy\b", "\buse\b", "\brequire\b", "\bpackage\b",
    //         "\bif\b", "\belse\b", "\belsif\b", "\bwhile\b", "\bforeach\b"],
            
    //         //Shell script specific
    //         "Shell":["\b#!/bin/bash\b", "\b#!/bin/sh\b", "\b#!/bin/zsh\b", "\b#!/bin/csh\b",
    //         "\b#!/bin/ksh\b", "\b#!/bin/dash\b", "\b#!/usr/bin/env\b", "\b#!/usr/bin/bash\b"],
            
    //         //PowerShell specific
    //         "Powershell":["\bfunction\b", "\bparam\b", "\bbegin\b", "\bprocess\b", "\bend\b",
    //         "\bif\b", "\belse\b", "\belseif\b", "\bfor\b", "\bforeach\b",
    //         "\bfunction\b", "\bparam\b", "\bbegin\b", "\bprocess\b", "\bend\b"],
            
    //         //SQL specific
    //         "SQL":["\bSELECT\b", "\bINSERT\b", "\bUPDATE\b", "\bDELETE\b", "\bCREATE\b",
    //         "\bALTER\b", "\bDROP\b", "\bJOIN\b", "\bINNER\b", "\bOUTER\b"],
            
    //         //XML specific
    //         "XML":["<\bxml\b", "<\bversion\b", "<\bencoding\b", "<\broot\b", "<\belement\b"],
            
    //         //YAML specific
    //         "YAML":["\b---\b", "\bversion\b", "\bname\b", "\bvalue\b", "\barray\b"],
            
    //         //JSON specific
    //         "JSON":["\{\b\"key\"\b", "\b:value\b", "\b\"array\"\b"],
            
    //         //Bash specific
    //         "Bash":["\#!/bin/bash\b", "\b#!/bin/sh\b", "\b#!/bin/zsh\b", "\b#!/bin/csh\b",
    //         "\bif\b", "\belse\b", "\belif\b", "\bwhile\b", "\bdo\b"],
            
    //         //R specific
    //         "R": [
    //             "\blibrary\b", "\brequire\b", "\bfunction\b", "\breturn\b"
    //         ],
            
    //         //VBScript specific
    //         "VBScript": [
    //             "\bFunction\b", "\bSub\b", "\bEnd\b", "\bIf\b", "\bThen\b",
    //             "\bElse\b", "\bFor\b", "\bNext\b", "\bWhile\b", "\bDo\b"
    //         ],
            
    //         //MATLAB specific
    //         "MATLAB": [
    //             "\bfunction\b", "\bclassdef\b", "\bproperties\b", "\bmethods\b"
    //         ],
            
    //         //Fortran specific
    //         "Fortran": [
    //             "\bprogram\b", "\bend\b", "\bmodule\b", "\bfunction\b", "\bsubroutine\b",
    //             "\breal\b", "\binteger\b", "\bcharacter\b", "\blogical\b", "\bcomplex\b"
    //         ],
            
    //         //Scala specific
    //         "Scala": [
    //             "\bdef\b", "\bval\b", "\bvar\b", "\bclass\b", "\bobject\b"
    //         ],
            
    //         //Groovy specific
    //         "Groovy": [
    //             "\bclass\b", "\bdef\b", "\bvoid\b", "\bimport\b", "\bfrom\b"
    //         ],
            
    //         //Clojure specific
    //         "Clojure": [
    //             "\bdefn\b", "\bdef\b", "\bns\b", "\bfn\b", "\bloop\b"
    //         ],
            
    //         //Lisp specific
    //         "Lisp": [
    //             "\bdefun\b", "\bdefmacro\b", "\bloop\b", "\bif\b", "\bwhen\b"
    //         ],
            
    //         //Erlang specific
    //         "Erlang": [
    //             "\b-module\b", "\bexport\b", "\bimport\b", "\bcase\b", "\bfun\b"
    //         ],
            
    //         //Elixir specific
    //         "Elixir": [
    //             "\bdef\b", "\bdefmodule\b", "\bdefp\b", "\bdefstruct\b", "\bdefdelegate\b"
    //         ],
            
    //         //Markdown specific
    //         "Markdown": [
    //             "\b#\b", "\b##\b", "\b###\b", "\b####\b", "\b#####\b", "\b######\b",  //Markdown headers
    //             "\\b", "\\*\b", "_\b", "\b-\b", "\+\b", "\b1\.\b", "\b2\.\b",  //Markdown list markers
    //             "\b-\b", "\b_\b", "\\b", "\\*\b", "\b`\b", "\b~~\b", "\b\[\b"  //Markdown emphasis
    //         ],
            
    //         //Assembly specific
    //         "Assembly": [
    //             "\bsection\b", "\bglobal\b", "\bextern\b", "\bsection\b", "\bsegment\b",  //Assembly directives
    //             "\bEND\b", "\bENDS\b", "\bORG\b", "\bEQU\b", "\bSEGMENT\b"  //Assembly end directives
    //         ],
            
    //         //Prolog specific
    //         "Prolog": [
    //             "\bconsult\b", "\bpredicate\b", "\bfact\b", "\brule\b", "\bquery\b"
    //         ],
            
    //         //VHDL specific
    //         "VHDL": [
    //             "\barchitecture\b", "\bentity\b", "\bcomponent\b", "\bprocess\b", "\bbegin\b"
    //         ],
            
    //         //Verilog specific
    //         "Verilog": [
    //             "\bmodule\b", "\bendmodule\b", "\binput\b", "\boutput\b", "\bwire\b"
    //         ],
            
    //         //Tcl specific
    //         "Tcl": [
    //             "\bproc\b", "\bnamespace\b", "\bset\b", "\bif\b", "\belse\b"
    //         ],
            
    //         //Ada specific
    //         "Ada": [
    //             "\bprocedure\b", "\bfunction\b", "\bpackage\b", "\bend\b", "\buse\b"
    //         ],
            
    //         //Julia specific
    //         "Julia": [
    //             "\bfunction\b", "\bend\b", "\bif\b", "\belseif\b", "\belse\b"
    //         ],
            
    //         //Scheme specific
    //         "Scheme": [
    //             "\bdefine\b", "\blambda\b", "\bquote\b", "\bcond\b", "\belse\b"
    //         ],
            
    //         //Crystal specific
    //         "Crystal": [
    //             "\brequire\b", "\bdef\b", "\bend\b", "\bif\b", "\belsif\b"
    //         ],
            
    //         //Haxe specific
    //         "Haxe": [
    //             "\bclass\b", "\bfunction\b", "\bvar\b", "\bextern\b", "\binterface\b"
    //         ],
            
    //         //ReasonML specific
    //         "ReasonML": [
    //             "\blet\b", "\btype\b", "\bexternal\b", "\bfun\b", "\bswitch\b"
    //         ],
            
    //         //OCaml specific
    //         "OCaml": [
    //             "\blet\b", "\btype\b", "\bexternal\b", "\bfun\b", "\bmatch\b"
    //         ],
            
    //         //F//specific
    //         "F#": [
    //             "\blet\b", "\btype\b", "\bmodule\b", "\bfunction\b", "\bmatch\b"
    //         ],
            
    //         //Dart specific 
    //         "Dart": [
    //             "\bimport\b", "\bexport\b", "\bclass\b", "\bextends\b", "\bimplements\b"
    //         ],
            
    //         //Eiffel specific
    //         "Eiffel": [
    //             "\bclass\b", "\bfeature\b", "\binherit\b", "\bcreate\b", "\bdo\b"
    //         ],
            
    //         //Smalltalk specific
    //         "Smalltalk": [
    //             "\bclass\b", "\bmethod\b", "\bself\b", "\btrue\b", "\bfalse\b"
    //         ],
            
    //         //Elm specific
    //         "Elm": [
    //             "\btype\b", "\bport\b", "\bmodule\b", "\bimport\b", "\bexposing\b"
    //         ],
            
    //         //PureScript specific
    //         "PureScript": [
    //             "\bdata\b", "\bnewtype\b", "\bforeign\b", "\bmodule\b", "\bimport\b"
    //         ],
            
    //         //Racket specific
    //         "Racket": [
    //             "\bdefine\b", "\bmodule\b", "\brequire\b", "\bprovide\b", "\bmatch\b"
    //         ],
            
    //         //Nim specific
    //         "Nim": [
    //             "\bproc\b", "\bfunc\b", "\bmethod\b", "\blet\b", "\bvar\b"
    //         ],
            
    //         //Lua specific
    //         "Lua": [
    //             "\bfunction\b", "\blocal\b", "\bend\b", "\bfor\b", "\bwhile\b",
    //             "\bif\b", "\bthen\b", "\belse\b", "\belseif\b", "\breturn\b"
    //         ],
            
    //         //Erl specific
    //         "Erl": [
    //             "\bmodule\b", "\bexport\b", "\bimport\b", "\bcase\b", "\bfun\b"
    //         ],
            
    //         //Apex specific
    //         "Apex": [
    //             "\bpublic\b", "\bprivate\b", "\bprotected\b", "\bstatic\b", "\bvoid\b"
    //         ],
            
    //         //Solidity specific
    //         "Solidity": [
    //             "\bcontract\b", "\bfunction\b", "\bevent\b", "\bmodifier\b", "\bview\b"
    //         ],
            
    //         //Puppet specific
    //         "Puppet":["\bnode\b", "\bclass\b", "\binclude\b", "\brequire\b", "\bfile\b"],
            
    //         //QML specific
    //         "QML":["\bimport\b", "\bproperty\b", "\bsignal\b", "\bComponent\b", "\bRectangle\b"],
    //     };
    
    // function toggleLanguageSelection() {
    //    // document.querySelector('input[name="selectionOption"]:checked').value;
        
    //     var languageSelectionDiv = document.getElementById('languageSelection');
            
    //     if (selectedOption === 'choose') {
    //         var languages = Object.keys(languagePatterns);
    //         var checkboxes = languages.map(function(language) {
    //             return '<label ><input type="checkbox" name="languageCheckbox" value="' + language + '"> ' + language + '</label>';
                
    //         }).join('<br>');
    //         languageSelectionDiv.innerHTML = checkboxes;
    //     } else {
    //         languageSelectionDiv.innerHTML = '';
    //     }
    // }
    
    // function chooseLanguage() {
    //     //var selectedOption = document.querySelector('input[name="selectionOption"]:checked').value;
    //     var selectedLanguages=[];
        
    //     if (selectedOption === 'default') {
    //         selectedLanguages = Object.keys(languagePatterns);
    //         alert("All languages are selected !");
    //         // Your logic for default languages
    //     } else if (selectedOption === 'choose') {
    //         var checkboxes = document.querySelectorAll('input[name="languageCheckbox"]:checked');
    //         var selectedLanguages = [];
    //         checkboxes.forEach(function(checkbox) {
    //             selectedLanguages.push(checkbox.value);
    //         });
    
    //         if (selectedLanguages.length > 0) {
    //             alert("Selected languages: "+ selectedLanguages.join(","));
    //         } else {
    //             alert("Please select at least one language.");
    //             return;
    //         }
    //     }
    
    //     submitSelectedLanguages(selectedLanguages);
    // }
    
    // // Function to submit selected languages to the server
    // function submitSelectedLanguages(languages) {
    //     var form = document.createElement('form');
    //     form.method = 'POST';
    //     form.action = '/checkbox'; // Flask route
    
    //     // Convert languages array to JSON
    //     var hiddenInput = document.createElement('input');
    //     hiddenInput.type = 'hidden';
    //     hiddenInput.name = 'selectedLanguages';
    //     hiddenInput.value = JSON.stringify(languages);
    
    //     form.appendChild(hiddenInput);
    //     document.body.appendChild(form);
    //     form.submit();
    // }
    //     // Automatically initialize the language selection on page load
    //     document.addEventListener('DOMContentLoaded', function() {
    //         toggleLanguageSelection(); // Initialize language selection
    //         populateLanguageSelection(); // Populate language dropdown options
    //     });
    
    // // Populate dropdown options on page load
    // function populateLanguageSelection() {
    //     var languageSelection = document.getElementById("languageSelection");
    
    //     var checkboxDropdown = document.createElement('div');
    //     checkboxDropdown.className = 'checkbox-dropdown';
    //     for (var lang in languagePatterns) {
    //         var checkbox = document.createElement('input');
    //         checkbox.type = 'checkbox';
    //         checkbox.value = lang;
    //         checkbox.id = lang;
    //         var label = document.createElement('label');
    //         label.setAttribute('for', lang);
    //         label.textContent = lang;
    //         label.insertBefore(checkbox, label.firstChild);
    //         checkboxDropdown.appendChild(label);
    //     }
    //     languageSelection.appendChild(checkboxDropdown);
    
    //     var radioOptions = document.querySelectorAll('input[name="selectionOption"]');
    //     radioOptions.forEach(function(radio) {
    //         radio.addEventListener('change', function() {
    //             if (this.value === 'choose') {
    //                 checkboxDropdown.style.display = 'block';
    //             } else {
    //                 checkboxDropdown.style.display = 'none';
    //             }
    //         });
    //     });
    // }

    //new
    var languages = ["General", "Java", "Python", "JavaScript", "C", "Ruby", "PHP", "Swift", "TypeScript", "Go", "Kotlin", "Rust", "Perl", "Shell", "PowerShell", "SQL", "XML", "YAML", "JSON", "Bash", "R", "VBScript", "MATLAB", "Fortran", "Scala", "Groovy", "Clojure", "Lisp", "Erlang", "Elixir", "Markdown", "Assembly", "Prolog", "VHDL", "Verilog", "Tcl", "Ada", "Julia", "Scheme", "Crystal", "Haxe", "ReasonML", "OCaml", "F#", "Dart", "Eiffel", "Smalltalk", "Elm", "PureScript", "Racket", "Nim", "Lua", "Erl", "Apex", "Solidity", "Puppet", "QML"];

var dropdown = document.getElementsByClassName("dropdown-btn");
var i;

for (i = 0; i < dropdown.length; i++) {
  dropdown[i].addEventListener("click", function() {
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
    var languageSelectionDiv = document.getElementById('languageSelection');
        
    if (selectedOption === 'choose') {
        var checkboxes = languages.map(function(language) {
            return '<label><input type="checkbox" name="languageCheckbox" value="' + language + '"> ' + language + '</label>';
        }).join('<br>');
        languageSelectionDiv.innerHTML = checkboxes;
    } else {
        languageSelectionDiv.innerHTML = '';
    }
}

function submitLanguages() {
    var selectedLanguages = [];
    var checkboxes = document.querySelectorAll('input[name="languageCheckbox"]:checked');
    checkboxes.forEach(function(checkbox) {
        selectedLanguages.push(checkbox.value);
    });

    // Send selected languages to the server
    fetch('/submit_languages', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ languages: selectedLanguages })
    })
    .then(response => response.json())
    .then(data => {
        alert('Selected languages: ' + selectedLanguages.join(', ')); // Show an alert with the message received from the server
    })
    .catch(error => {
        console.error('Error:', error);
        // Handle error if needed
    });
}

document.addEventListener('DOMContentLoaded', function() {
    toggleLanguageSelection();
});
 const dr=document.getElementById("dropbtn");
    
    const dr2=document.getElementById("btn1");
    var selectedOption 
    const selectbtn=document.getElementById("collapseWidthExample");
    dr2.addEventListener('click',()=>
    {
        dr2.style.background="green";
        dr.style.background="";
        console.log("this worked");
        selectedOption = "default";
       toggleLanguageSelection();

    selectbtn.classList.remove("show");
       })
    dr.addEventListener('click',()=>
    { 
        dr.style.background="green";
        dr2.style.background="";
        selectedOption = "choose";
     
        toggleLanguageSelection()
    }
)