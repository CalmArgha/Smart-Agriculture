const select = document.getElementById("crops");
const button = document.getElementById("ok");
const assi = document.getElementById("assi");


button.addEventListener("click", async () => {
    const crop = select.value;
  
    if (crop === "r") window.location.href = "rice.html";
    else if (crop === "w") window.location.href = "wheat.html";
    else if (crop === "m") window.location.href = "maize.html";
    else if (crop === "p") window.location.href = "potato.html";
});

assi.addEventListener("click", async () => {
    window.location.href="SMARTASSISTANT.html";
});