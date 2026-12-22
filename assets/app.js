const heading = document.querySelector("h1");
const generate = document.querySelector("#generate");
const copy = document.querySelector("#copy");
const statusLine = document.querySelector("#status");
const historyDialog = document.querySelector("#history");
const recent = document.querySelector("#recent");
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
let current = "";
let excuses;
let statusTimer;

function showExcuse(text) {
  current = text;
  statusLine.textContent = "";
  heading.textContent = text;
  heading.className = text.length > 120 ? "result long" : "result";
  generate.querySelector("span").textContent = "Another excuse";
  copy.hidden = false;

  if (!reduceMotion.matches) {
    document.querySelector(".clock").animate([
      { transform: "translateY(0)" },
      { transform: "translateY(-10px) rotate(-4deg)" },
      { transform: "translateY(0)" }
    ], { duration: 270, easing: "ease-out" });
  }
}

generate.addEventListener("click", async () => {
  generate.disabled = true;
  clearTimeout(statusTimer);
  try {
    if (!excuses) {
      const response = await fetch("./assets/excuses.json");
      if (!response.ok) throw new Error("Could not load excuses");
      excuses = await response.json();
    }
    const others = excuses.filter(text => text !== current);
    const choices = others.length ? others : excuses;
    showExcuse(choices[Math.floor(Math.random() * choices.length)]);

    const previous = Array.from(recent.children).find(item => item.textContent === current);
    const entry = previous || document.createElement("button");
    entry.textContent = current;
    recent.prepend(entry);
  } catch {
    statusLine.textContent = "Couldn’t load excuses. Please try again.";
  } finally {
    generate.disabled = false;
  }
});

document.addEventListener("keydown", event => {
  if (event.code !== "Space" || event.altKey || event.metaKey || event.ctrlKey ||
      historyDialog.open || event.target.closest("button, a")) return;
  event.preventDefault();
  if (!event.repeat) generate.click();
});

copy.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(current);
    statusLine.textContent = "Copied!";
  } catch {
    window.getSelection().selectAllChildren(heading);
    statusLine.textContent = "Text selected. Use your device’s Copy command.";
  }
  clearTimeout(statusTimer);
  statusTimer = setTimeout(() => statusLine.textContent = "", 2200);
});

document.querySelector("#history-button").onclick = () => historyDialog.showModal();
historyDialog.querySelector("button").onclick = () => historyDialog.close();
recent.onclick = event => {
  if (event.target.matches("button")) {
    showExcuse(event.target.textContent);
    historyDialog.close();
    generate.focus();
  }
};
