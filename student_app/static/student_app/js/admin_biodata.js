document.addEventListener("DOMContentLoaded", function () {
  var photoInput = document.getElementById("id_photo");
  if (photoInput) {
    var previewImg = document.createElement("img");
    previewImg.className = "biodata-live-preview";
    previewImg.style.display = "none";
    photoInput.parentNode.appendChild(previewImg);

    photoInput.addEventListener("change", function () {
      var file = photoInput.files && photoInput.files[0];
      if (!file) {
        previewImg.style.display = "none";
        return;
      }
      var reader = new FileReader();
      reader.onload = function (event) {
        previewImg.src = event.target.result;
        previewImg.style.display = "block";
      };
      reader.readAsDataURL(file);
    });
  }

  var addressField = document.getElementById("id_address");
  if (addressField) {
    var counter = document.createElement("div");
    counter.className = "biodata-counter";
    addressField.parentNode.appendChild(counter);

    var updateCount = function () {
      counter.textContent = "Address characters: " + addressField.value.length;
    };
    updateCount();
    addressField.addEventListener("input", updateCount);
  }
});