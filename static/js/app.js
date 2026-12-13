// Client-side helpers for JSON preview and CSRF-protected POST requests.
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

document.addEventListener("DOMContentLoaded", () => {
  const jsonBtn = document.getElementById("load-json-btn");
  const jsonBox = document.getElementById("json-output");
  if (jsonBtn && jsonBox) {
    jsonBtn.addEventListener("click", async () => {
      const url = jsonBtn.dataset.jsonUrl;
      jsonBox.textContent = "Loading JSON...";
      try {
        const res = await fetch(url);
        const data = await res.json();
        jsonBox.textContent = JSON.stringify(data, null, 2);
      } catch (err) {
        jsonBox.textContent = `Error loading JSON: ${err.message}`;
      }
    });
  }

  const postForm = document.getElementById("post-note-form");
  const postResult = document.getElementById("post-note-result");
  if (postForm && postResult) {
    postForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const url = postForm.action;
      const noteInput = postForm.querySelector("input[name='note']");
      const body = new URLSearchParams({ note: noteInput ? noteInput.value : "" });

      try {
        const res = await fetch(url, {
          method: "POST",
          headers: {
            "Content-Type": "application/x-www-form-urlencoded",
            "X-CSRFToken": getCookie("csrftoken") || "",
            "X-Requested-With": "XMLHttpRequest",
          },
          body: body.toString(),
        });
        const text = await res.text();
        postResult.className = res.ok
          ? "alert alert-success mt-3 mb-0"
          : "alert alert-warning mt-3 mb-0";
        postResult.textContent = `Status ${res.status}: ${text}`;
      } catch (err) {
        postResult.className = "alert alert-danger mt-3 mb-0";
        postResult.textContent = `Request failed: ${err.message}`;
      }
    });
  }
});