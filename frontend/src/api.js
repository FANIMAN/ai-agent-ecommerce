import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const runAgent = async () => {
  try {
    const response = await api.post("/run-agent");
    return response.data;
  } catch (error) {
    console.error("Failed to run agent:", error);
    throw error; 
  }
};
