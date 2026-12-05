const demo = document.querySelector(".booking-interactive");
const times = demo.querySelector(".booking-times");
const slots = demo.querySelectorAll("[data-slot]");
const reply = demo.querySelector("[data-reply]");

times.hidden = false;
times.addEventListener("click", (event) => {
  const choice = event.target.closest("button[data-time]");
  if (!choice || choice.getAttribute("aria-pressed") === "true") return;

  times.querySelector("[aria-pressed='true']").setAttribute("aria-pressed", "false");
  choice.setAttribute("aria-pressed", "true");

  for (const slot of slots) {
    const booked = slot.dataset.slot === choice.dataset.time;
    slot.classList.toggle("is-booked", booked);
    slot.querySelector("span").textContent = booked ? "Marina · Confirmada" : "Disponível";
  }
  reply.textContent = `Confirmado para amanhã às ${choice.textContent}.`;
});
