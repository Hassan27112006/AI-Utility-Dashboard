const API_BASE = "";
const panelLabel = document.getElementById("panelLabel");
const panelTitle = document.getElementById("panelTitle");
const panelMeta = document.getElementById("panelMeta");
const panelContent = document.getElementById("panelContent");
const quickGrid = document.getElementById("quickGrid");
const toast = document.getElementById("toast");
const themeToggle = document.getElementById("themeToggle");
const navLinks = document.querySelectorAll(".nav-link");

const quickCards = [
  { key: "weather", title: "Weather Checker", description: "Search daily weather conditions for any city.", icon: "🌦" },
  { key: "news", title: "Top Headlines", description: "Browse the latest curated news stories.", icon: "📰" },
  { key: "jokes", title: "Daily Jokes", description: "Fetch a fresh joke and brighten your day.", icon: "😂" },
  { key: "recipes", title: "Recipe Finder", description: "Find simple recipes with one search term.", icon: "🍳" },
  { key: "vehicle", title: "Vehicle Lookup", description: "Inspect model details from CarQuery API.", icon: "🚗" },
  { key: "stocks", title: "Stock Quotes", description: "Lookup real-time stock quotes and changes.", icon: "📈" },
];

const views = {
  welcome: {
    title: "Dashboard Overview",
    label: "Dashboard",
    meta: "Select a tool from the sidebar or quick cards.",
    render: () => {
      panelContent.innerHTML = `<div class="message-card"><h3>Welcome to the AI Utility Dashboard</h3><p>Use the sidebar to open a feature panel. Each card fetches live data from the Flask backend and presents it as a clear, friendly result.</p></div>`;
    },
  },
  weather: {
    title: "Live Weather Lookup",
    label: "Weather",
    meta: "Search by city name and see simplified weather details.",
    render: () => {
      panelContent.innerHTML = `
        <div class="input-group">
          <label for="weatherCity">City name</label>
          <input id="weatherCity" placeholder="Enter a city like London or Mumbai" />
          <button class="primary" id="weatherButton">Fetch weather</button>
        </div>
        <div id="weatherResult"></div>
      `;
      document.getElementById("weatherButton").addEventListener("click", async () => {
        const city = document.getElementById("weatherCity").value.trim();
        if (!city) return showToast("Please enter a city name.");
        const resultContainer = document.getElementById("weatherResult");
        const data = await fetchEndpoint(`/weather?city=${encodeURIComponent(city)}`, resultContainer);
        renderWeather(data, resultContainer);
      });
    },
  },
  news: {
    title: "Latest News Feed",
    label: "News",
    meta: "Fetch the top headlines from the backend API.",
    render: async () => {
      panelContent.innerHTML = `<div id="newsResult"></div>`;
      const resultContainer = document.getElementById("newsResult");
      const data = await fetchEndpoint("/news", resultContainer);
      renderNews(data, resultContainer);
    },
  },
  jokes: {
    title: "Quick Joke Break",
    label: "Jokes",
    meta: "Get a light-hearted joke in one click.",
    render: () => {
      panelContent.innerHTML = `
        <button class="primary" id="jokeButton">Get a joke</button>
        <div id="jokeResult"></div>
      `;
      document.getElementById("jokeButton").addEventListener("click", async () => {
        const resultContainer = document.getElementById("jokeResult");
        const data = await fetchEndpoint("/joke", resultContainer);
        renderJoke(data, resultContainer);
      });
    },
  },
  recipes: {
    title: "Recipe Explorer",
    label: "Recipes",
    meta: "Search for meal ideas and easy recipe summaries.",
    render: () => {
      panelContent.innerHTML = `
        <div class="input-group">
          <label for="recipeDish">Dish name</label>
          <input id="recipeDish" placeholder="e.g. pasta, chicken, curry" />
          <button class="primary" id="recipeButton">Search recipes</button>
        </div>
        <div id="recipeResult"></div>
      `;
      document.getElementById("recipeButton").addEventListener("click", async () => {
        const dish = document.getElementById("recipeDish").value.trim();
        if (!dish) return showToast("Please enter a dish name.");
        const resultContainer = document.getElementById("recipeResult");
        const data = await fetchEndpoint(`/recipe?dish=${encodeURIComponent(dish)}`, resultContainer);
        renderRecipes(data, resultContainer);
      });
    },
  },
  vehicle: {
    title: "Vehicle Lookup",
    label: "Vehicle",
    meta: "Search model details using the CarQuery API.",
    render: () => {
      panelContent.innerHTML = `
        <div class="input-group">
          <label for="vehicleModel">Vehicle model</label>
          <input id="vehicleModel" placeholder="e.g. Civic, Mustang, Corolla" />
          <button class="primary" id="vehicleButton">Look up vehicle</button>
        </div>
        <div id="vehicleResult"></div>
      `;
      document.getElementById("vehicleButton").addEventListener("click", async () => {
        const model = document.getElementById("vehicleModel").value.trim();
        if (!model) return showToast("Please enter a vehicle model.");
        const resultContainer = document.getElementById("vehicleResult");
        const data = await fetchEndpoint(`/vehicle?model=${encodeURIComponent(model)}`, resultContainer);
        renderVehicles(data, resultContainer);
      });
    },
  },
  stocks: {
    title: "Stock Quote Lookup",
    label: "Stocks",
    meta: "Lookup live stock quote data from Alpha Vantage.",
    render: () => {
      panelContent.innerHTML = `
        <div class="input-group">
          <label for="stockSymbol">Stock symbol</label>
          <input id="stockSymbol" placeholder="e.g. AAPL, TSLA, MSFT" />
          <button class="primary" id="stockButton">Fetch quote</button>
        </div>
        <div id="stockResult"></div>
      `;
      document.getElementById("stockButton").addEventListener("click", async () => {
        const symbol = document.getElementById("stockSymbol").value.trim();
        if (!symbol) return showToast("Please enter a stock symbol.");
        const resultContainer = document.getElementById("stockResult");
        const data = await fetchEndpoint(`/stock?symbol=${encodeURIComponent(symbol)}`, resultContainer);
        renderStock(data, resultContainer);
      });
    },
  },
  nasa: {
    title: "NASA Photo of the Day",
    label: "NASA",
    meta: "Fetch NASA's Astronomy Picture of the Day and description.",
    render: async () => {
      panelContent.innerHTML = `<div id="nasaResult"></div>`;
      const resultContainer = document.getElementById("nasaResult");
      const data = await fetchEndpoint("/nasa", resultContainer);
      renderNasa(data, resultContainer);
    },
  },
};

function initialize() {
  quickGrid.innerHTML = quickCards
    .map(
      (card) => `
        <button class="quick-card" data-key="${card.key}">
          <h3>${card.icon} ${card.title}</h3>
          <p>${card.description}</p>
        </button>
      `
    )
    .join("");

  document.querySelectorAll(".quick-card").forEach((card) => {
    card.addEventListener("click", () => activateView(card.dataset.key));
  });

  navLinks.forEach((link) => {
    link.addEventListener("click", () => activateView(link.dataset.view));
  });

  themeToggle.addEventListener("click", toggleTheme);
  activateView("welcome");
}

function activateView(key) {
  navLinks.forEach((link) => {
    link.classList.toggle("active", link.dataset.view === key);
  });

  const view = views[key] || views.welcome;
  panelLabel.textContent = view.label;
  panelTitle.textContent = view.title;
  panelMeta.textContent = view.meta;
  view.render();
}

async function fetchEndpoint(path, targetContainer = panelContent) {
  const container = targetContainer || panelContent;
  container.innerHTML = `<div class="loader"></div>`;
  try {
    const response = await fetch(`${API_BASE}${path}`, {
      headers: { Accept: "application/json" },
    });
    const payload = await response.json();
    if (!response.ok || payload.status === "error") {
      throw new Error(payload.message || payload.details || "Unable to fetch data.");
    }
    return payload.data;
  } catch (error) {
    const displayContainer = container || panelContent;
    displayContainer.innerHTML = `<div class="message-card"><h3>Error</h3><p>${error.message}</p></div>`;
    showToast(error.message, true);
    return null;
  }
}

function renderWeather(data, container) {
  if (!data) return;
  container.innerHTML = `
    <div class="result-card">
      <h4>${data.location}</h4>
      <p>🌡 Temperature: <strong>${data.temperature}</strong></p>
      <p>☁ Condition: <strong>${data.condition}</strong></p>
      <p>💧 Humidity: <strong>${data.humidity}</strong></p>
      <p>🌬 Wind: <strong>${data.wind_speed}</strong></p>
      <p>🔆 Feels like: <strong>${data.feels_like}</strong></p>
    </div>
  `;
}

function renderNews(data, container) {
  if (!data) return;
  container.innerHTML = `
    <div class="result-list">
      ${data.headlines
        .map(
          (item) => `
            <div class="result-card">
              <h4>${item.title}</h4>
              <p>${item.summary}</p>
              <p><strong>Source:</strong> ${item.source}</p>
              <p><a href="${item.url}" target="_blank">Read full story</a></p>
            </div>
          `
        )
        .join("")}
    </div>
  `;
}

function renderJoke(data, container) {
  if (!data) return;
  container.innerHTML = `
    <div class="result-card">
      <h4>Joke</h4>
      <p>${data.setup}</p>
      <p><strong>${data.punchline}</strong></p>
    </div>
  `;
}

function renderRecipes(data, container) {
  if (!data) return;
  container.innerHTML = data.recipes.length
    ? `
      <div class="result-list">
        ${data.recipes
          .map(
            (recipe) => `
              <div class="result-card">
                <h4>${recipe.title}</h4>
                ${recipe.category ? `<p><strong>Category:</strong> ${recipe.category}</p>` : ""}
                ${recipe.area ? `<p><strong>Area:</strong> ${recipe.area}</p>` : ""}
                <p>${recipe.instructions}</p>
                ${recipe.image ? `<div style="margin:16px 0;"><img src="${recipe.image}" alt="${recipe.title}" style="max-width:100%;border-radius:16px;"></div>` : ""}
                ${recipe.source ? `<p><a href="${recipe.source}" target="_blank">Recipe source</a></p>` : ""}
              </div>
            `
          )
          .join("")}
      </div>
    `
    : `<div class="message-card"><h3>No recipes found</h3><p>Try another keyword.</p></div>`;
}

function renderVehicles(data, container) {
  if (!data) return;
  container.innerHTML = `
    <div class="result-list">
      ${data.results
        .map(
          (item) => `
            <div class="result-card">
              <h4>${item.make} ${item.model}</h4>
              <p><strong>Year:</strong> ${item.year}</p>
              <p><strong>Trim:</strong> ${item.trim}</p>
            </div>
          `
        )
        .join("")}
    </div>
  `;
}

function renderStock(data, container) {
  if (!data) return;
  container.innerHTML = `
    <div class="result-card">
      <h4>${data.symbol}</h4>
      <p>💵 Price: <strong>${data.price}</strong></p>
      <p>📈 Change: <strong>${data.change}</strong></p>
      <p>📊 Change percent: <strong>${data.change_percent}</strong></p>
      <p>📦 Volume: <strong>${data.volume}</strong></p>
    </div>
  `;
}

function renderNasa(data, container) {
  if (!data) return;
  container.innerHTML = `
    <div class="result-card">
      <h4>${data.title}</h4>
      <p><strong>Date:</strong> ${data.date}</p>
      ${data.media_type === "image" ? `<img src="${data.url}" alt="${data.title}" style="width:100%;border-radius:20px;margin:18px 0;">` : ``}
      <p>${data.explanation}</p>
      ${data.hdurl ? `<p><a href="${data.hdurl}" target="_blank">View HD image</a></p>` : ""}
    </div>
  `;
}

function showToast(message, isError = false) {
  toast.textContent = message;
  toast.classList.remove("hidden");
  toast.style.background = isError ? "rgba(205, 45, 96, 0.95)" : "rgba(10, 12, 24, 0.95)";
  clearTimeout(window.toastTimer);
  window.toastTimer = setTimeout(() => toast.classList.add("hidden"), 3600);
}

function toggleTheme() {
  document.body.classList.toggle("light-theme");
  const isLight = document.body.classList.contains("light-theme");
  themeToggle.textContent = isLight ? "Dark" : "Light";
  document.body.style.color = isLight ? "#1f2937" : "#f7f9ff";
}

document.addEventListener("DOMContentLoaded", initialize);
