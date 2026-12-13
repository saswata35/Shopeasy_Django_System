// Client-side helpers for checking auth status JSON and logging out via POST.
function getCookie(name) {
  const cookies = document.cookie ? document.cookie.split(";") : [];
  for (let i = 0; i < cookies.length; i += 1) {
    const cookie = cookies[i].trim();
    if (cookie.startsWith(`${name}=`)) {
      return decodeURIComponent(cookie.slice(name.length + 1));
    }
  }
  return null;
}

function getCsrfToken() {
  const input = document.querySelector('input[name="csrfmiddlewaretoken"]');
  return (input && input.value) || getCookie("csrftoken") || "";
}

document.addEventListener("DOMContentLoaded", () => {
  const statusBtn = document.getElementById("js-check-status");
  const logoutBtn = document.getElementById("js-ajax-logout");
  const previewBox = document.getElementById("account-json-preview");

  function showPreview(payload) {
    if (!previewBox) return;
    previewBox.textContent =
      typeof payload === "string" ? payload : JSON.stringify(payload, null, 2);
  }

  if (statusBtn) {
    statusBtn.addEventListener("click", async () => {
      const url = statusBtn.dataset.url;
      showPreview("Checking session status...");
      try {
        const res = await fetch(url, {
          headers: { "X-Requested-With": "XMLHttpRequest" },
        });
        const data = await res.json();
        showPreview(data);
      } catch (err) {
        showPreview(`Status check failed: ${err.message}`);
      }
    });
  }

  if (logoutBtn) {
    logoutBtn.addEventListener("click", async () => {
      const url = logoutBtn.dataset.url;
      showPreview("Logging out...");
      try {
        const res = await fetch(url, {
          method: "POST",
          headers: {
            "X-CSRFToken": getCsrfToken(),
            "X-Requested-With": "XMLHttpRequest",
          },
        });
        const data = await res.json();
        showPreview(data);
      } catch (err) {
        showPreview(`Logout failed: ${err.message}`);
      }
    });
  }
});
