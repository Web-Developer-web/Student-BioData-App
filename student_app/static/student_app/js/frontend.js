document.addEventListener("DOMContentLoaded", function () {
  var navToggle = document.getElementById("navToggle");
  var navActions = document.getElementById("navActions");
  if (navToggle && navActions) {
    navToggle.addEventListener("click", function () {
      var isOpen = navActions.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", String(isOpen));
    });
  }

  var photoInput = document.getElementById("id_photo");
  if (photoInput) {
    var preview = document.createElement("img");
    preview.className = "live-photo-preview";
    photoInput.parentNode.appendChild(preview);

    photoInput.addEventListener("change", function () {
      var file = photoInput.files && photoInput.files[0];
      if (!file) {
        preview.style.display = "none";
        return;
      }
      var reader = new FileReader();
      reader.onload = function (event) {
        preview.src = event.target.result;
        preview.style.display = "block";
      };
      reader.readAsDataURL(file);
    });
  }

  var deleteButtons = document.querySelectorAll("[data-confirm-delete]");
  deleteButtons.forEach(function (btn) {
    btn.addEventListener("click", function (event) {
      var name = btn.getAttribute("data-confirm-delete") || "this student";
      if (!window.confirm("Delete biodata record for " + name + "?")) {
        event.preventDefault();
      }
    });
  });
});