const left = localStorage.getItem("navTilt") !== "left";
localStorage.setItem("navTilt", left ? "left" : "right");
document.documentElement.style.setProperty("--current-tilt", left ? "-2deg" : "2deg");