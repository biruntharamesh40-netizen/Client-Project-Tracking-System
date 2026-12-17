// Small client-side confirmation for destructive actions.
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form[onsubmit]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!window.confirm("Are you sure you want to continue?")) {
        event.preventDefault();
      }
    });
  });
});
