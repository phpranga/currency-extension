chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "convertUSD",
    title: "Convert '%s' to INR & Copy",
    contexts: ["selection"] // Only appears when text is highlighted
  });
});

// Listen for clicks on the right-click menu
chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === "convertUSD" && info.selectionText) {
    fetch("https://currency-extension-1.onrender.com/convert", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: info.selectionText })
    })
    .then(res => res.json())
    .then(data => {
      if (data.converted) {
        // Show a quick confirmation popup on the active webpage
        chrome.scripting.executeScript({
          target: { tabId: tab.id },
          func: (msg) => alert(msg),
          args: [`Copied to clipboard: ${data.converted}`]
        });
      }
    })
    .catch(err => console.error("Is your Python server running?", err));
  }
});