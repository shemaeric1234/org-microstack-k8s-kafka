// Simple API wrapper for the frontend.
// Concept: The gateway is the single entrypoint for the browser.
import axios from "axios";

const api = axios.create({
  baseURL: "/"
});

// Call the auth service through the gateway to get a JWT.
export const login = async (username) => {
  const response = await api.post("/auth/login/", { username });
  return response.data.token;
};

// Fetch service info through the gateway. The JWT is attached as a Bearer token.
export const fetchServiceInfo = async (service, token) => {
  const response = await api.get(`/api/${service}/info/`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  return response.data;
};

export default api;
