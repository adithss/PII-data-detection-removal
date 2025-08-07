/* Loop through all dropdown buttons to toggle between hiding and showing its dropdown content - This allows the user to have multiple dropdowns without any conflict */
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
const mainh=document.querySelector(".maininner");
const card=document.querySelectorAll(".card");
const card_body=document.querySelectorAll(".card-body");
sidenav.style.display="none";
dropbtn.addEventListener('click',trans1);
let toggle=1;
function trans1()
{
  if(toggle==1)
{
  mainh.classList.add('moveright');
  card.forEach(Element=>{
    Element.classList.add('moveright');
  }
  )
  card_body.forEach(Element=>{
    Element.classList.add('moveright');
  }
  )
  
   sidenav.style.display="";
   toggle=0;
}
  else
  {
    mainh.classList.remove('moveright');
    card.forEach(Element=>{
      Element.classList.remove('moveright');
  })
  card_body.forEach(Element=>{
      Element.classList.remove('moveright');
  })
   
   
  sidenav.style.display="none";
  toggle=1;
}
  

}
