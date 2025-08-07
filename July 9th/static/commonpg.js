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
  const dropbtn=document.querySelector(".drop");//selecting drop button
const sidenav=document.querySelector(".sidenav");
const main=document.querySelector(".mainS");
console.log("working");

sidenav.style.display="";
main.style.marginLeft = "200px";
dropbtn.addEventListener('click',trans1);

let toggle=1;
function trans1()
{
  if(toggle==1)
{
    main.style.marginLeft = "0px";
   sidenav.style.display="none";
   toggle=0;
}
  else
  {
    main.style.marginLeft = "200px";
  sidenav.style.display="";
  toggle=1;
}
  

}

  