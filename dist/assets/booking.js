const demo = document.querySelector(".booking-interactive");
if (demo) {
  const times = demo.querySelector(".booking-times");
  const slots = demo.querySelectorAll("[data-slot]");
  const reply = demo.querySelector("[data-reply]");
  let syncTimer = null;

  const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");

  const renderSlots = (activeBtn) => {
    const isEs = getLang() === "es";
    const selectedTime = activeBtn ? activeBtn.dataset.time : "14:00";
    const selectedLabel = activeBtn ? activeBtn.textContent : "14h";

    for (const slot of slots) {
      const booked = slot.dataset.slot === selectedTime;
      slot.classList.toggle("is-booked", booked);
      slot.querySelector("span").textContent = booked
        ? "Marina · Confirmada"
        : isEs
          ? "Disponible"
          : "Disponível";
    }
    reply.textContent = isEs
      ? `Confirmado para mañana a las ${selectedLabel}.`
      : `Confirmado para amanhã às ${selectedLabel}.`;
  };

  times.hidden = false;
  times.addEventListener("click", (event) => {
    const choice = event.target.closest("button[data-time]");
    if (!choice || choice.getAttribute("aria-pressed") === "true") return;

    times.querySelector("[aria-pressed='true']").setAttribute("aria-pressed", "false");
    choice.setAttribute("aria-pressed", "true");

    renderSlots(choice);

    demo.classList.remove("is-syncing");
    void demo.offsetWidth;
    demo.classList.add("is-syncing");
    clearTimeout(syncTimer);
    syncTimer = setTimeout(() => demo.classList.remove("is-syncing"), 500);
  });

  document.addEventListener("codeart:langchange", () => {
    renderSlots(times.querySelector("[aria-pressed='true']"));
  });
}
