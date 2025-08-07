const list = ["Aadhar", "Pin", "Voter ID", "EPF"];
function patternspush() {
  console.log("helo");
  const divcont = document.getElementById("patterndiv");
  var this1 = list
    .map(function (pattern) {
      console.log("helo44");
      console.log(pattern);
      return (
        '<label><input type="checkbox" name="patternselection" value="' +
        pattern +
        '">' +
        pattern +
        "</label>"
      );
    })
    .join("<br>");
  divcont.innerHTML = this1;
}
function getSelectedCheckboxes() {
  var selected = [];
  var checkboxes = document.querySelectorAll(
    'input[name="patternselection"]:checked'
  );
  checkboxes.forEach((checkbox) => {
    selected.push(checkbox.value);
  });
  alert(selected);
  console.log(selected);
  fetch("/submit_pattern", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ languages: selected }),
  })
    .then((response) => response.json())
    .then((data) => {
      console.log("worked");
      //alert('Selected languages: ' + selectedLanguages.join(', ')); // Show an alert with the message received from the server
    })
    .catch((error) => {
      console.error("Error:", error);
      // Handle error if needed
    });
}
