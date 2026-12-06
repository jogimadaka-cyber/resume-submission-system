// Client-side validation for PDF/DOCX resume uploads
document.addEventListener("DOMContentLoaded", () => {
  const fileInput = document.querySelector('input[type="file"][name="resume"]');
  if (!fileInput) return;
  fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    if (!file) return;
    const ext = file.name.split(".").pop().toLowerCase();
    if (!["pdf", "docx"].includes(ext)) {
      alert("Only PDF and DOCX resume files are allowed.");
      fileInput.value = "";
    }
  });
});
