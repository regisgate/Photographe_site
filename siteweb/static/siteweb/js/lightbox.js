document.addEventListener("DOMContentLoaded", function () {
  const items = Array.from(document.querySelectorAll(".lb-item"));
  const lb = document.getElementById("lightbox");
  const img = document.getElementById("lbImg");
  const title = document.getElementById("lbTitle");
  const closeBtn = document.getElementById("lbClose");
  const prevBtn = document.getElementById("lbPrev");
  const nextBtn = document.getElementById("lbNext");

  if (!items.length || !lb || !img || !closeBtn || !prevBtn || !nextBtn) return;

  let idx = -1;

  function openAt(i) {
    idx = i;
    const a = items[idx];
    img.src = a.getAttribute("href");
    img.alt = a.querySelector("img")?.alt || "";
    title.textContent = a.dataset.title || "";
    lb.classList.add("is-open");
    lb.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }

  function close() {
    lb.classList.remove("is-open");
    lb.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    img.src = "";
  }

  function prev() {
    openAt((idx - 1 + items.length) % items.length);
  }

  function next() {
    openAt((idx + 1) % items.length);
  }

  items.forEach((a, i) => {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      openAt(i);
    });
  });

  closeBtn.addEventListener("click", close);
  prevBtn.addEventListener("click", prev);
  nextBtn.addEventListener("click", next);

  lb.addEventListener("click", function (e) {
    if (e.target === lb) close();
  });

  window.addEventListener("keydown", function (e) {
    if (!lb.classList.contains("is-open")) return;
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") prev();
    if (e.key === "ArrowRight") next();
  });

  let startX = 0;
  lb.addEventListener("touchstart", function (e) {
    startX = e.changedTouches[0].clientX;
  });

  lb.addEventListener("touchend", function (e) {
    const endX = e.changedTouches[0].clientX;
    const diff = endX - startX;
    if (Math.abs(diff) > 40) {
      if (diff > 0) prev();
      else next();
    }
  });
});