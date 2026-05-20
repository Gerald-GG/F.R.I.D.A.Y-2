const BASE_URL = "http://localhost:5000/api/v1"; // 👈 Synchronized to port 5000

export const FridayAPI = {
  async fetchTelemetry() {
    const res = await fetch(`${BASE_URL}/system/status`);
    return res.json();
  },
  async fetchHistory() {
    const res = await fetch(`${BASE_URL}/conversation/history`);
    return res.json();
  },
  async sendCommand(commandText) {
    const res = await fetch(`${BASE_URL}/conversation/command`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: commandText })
    });
    return res.json();
  }
};
