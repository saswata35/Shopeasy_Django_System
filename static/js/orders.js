// Client-side actions for creating, inspecting JSON, cancelling, and deleting orders.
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
  const previewBox = document.getElementById("order-json-preview");
  const createForm = document.getElementById("create-order-form");

  function showPreview(payload) {
    if (!previewBox) return;
    previewBox.textContent =
      typeof payload === "string" ? payload : JSON.stringify(payload, null, 2);
  }

  if (createForm) {
    createForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(createForm);
      showPreview("Creating order...");
      try {
        const res = await fetch(createForm.action, {
          method: "POST",
          headers: {
            "X-CSRFToken": getCsrfToken(),
            "X-Requested-With": "XMLHttpRequest",
          },
          body: formData,
        });
        const data = await res.json();
        showPreview(data);
        if (res.ok && data.ok) {
          window.location.reload();
        }
      } catch (err) {
        showPreview(`Create failed: ${err.message}`);
      }
    });
  }

  document.querySelectorAll(".js-order-json").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const url = btn.dataset.url;
      showPreview("Loading order JSON...");
      try {
        const res = await fetch(url, {
          headers: { "X-Requested-With": "XMLHttpRequest" },
        });
        const data = await res.json();
        showPreview(data);
      } catch (err) {
        showPreview(`Error: ${err.message}`);
      }
    });
  });

  document.querySelectorAll(".js-cancel-order").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const url = btn.dataset.url;
      const row = btn.closest("tr");
      showPreview("Cancelling order...");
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
        if (res.ok && data.ok && row) {
          const badge = row.querySelector(".js-status-badge");
          if (badge && data.order) {
            badge.textContent = data.order.status;
            badge.className = "badge text-bg-danger order-status-pill js-status-badge";
          }
        }
      } catch (err) {
        showPreview(`Cancel failed: ${err.message}`);
      }
    });
  });

  document.querySelectorAll(".js-delete-order").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const url = btn.dataset.url;
      const row = btn.closest("tr");
      showPreview("Deleting order...");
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
        if (res.ok && data.ok && row) {
          row.remove();
        }
      } catch (err) {
        showPreview(`Delete failed: ${err.message}`);
      }
    });
  });
});
