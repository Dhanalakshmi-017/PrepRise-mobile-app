toast_css = """
/* Toast Notification */
.toast {
  visibility: hidden;
  min-width: 250px;
  background-color: #333;
  color: #fff;
  text-align: center;
  border-radius: 8px;
  padding: 16px;
  position: fixed;
  z-index: 1000;
  left: 50%;
  bottom: 80px;
  transform: translateX(-50%);
  font-size: 14px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.5);
  opacity: 0;
  transition: opacity 0.3s, bottom 0.3s, visibility 0.3s;
}

.toast.show {
  visibility: visible;
  opacity: 1;
  bottom: 100px;
}
"""

toast_js = """
// Toast Notification System
function showToast(message) {
  let toast = document.getElementById("toast");
  if (!toast) {
    toast = document.createElement("div");
    toast.id = "toast";
    toast.className = "toast";
    document.body.appendChild(toast);
  }
  toast.innerText = message;
  toast.classList.add("show");
  
  setTimeout(function(){ 
    toast.classList.remove("show"); 
  }, 2500);
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write("\n" + toast_css)

with open("app.js", "a", encoding="utf-8") as f:
    f.write("\n" + toast_js)

print("Added toast support")
