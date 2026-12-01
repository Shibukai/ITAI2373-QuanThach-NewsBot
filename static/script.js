document.addEventListener("DOMContentLoaded", function () {
  const textarea = document.getElementById("text");
  const charCount = document.getElementById("charCount");
  if (textarea && charCount) {
    textarea.addEventListener("input", () => { charCount.textContent = textarea.value.length; });
  }
});
