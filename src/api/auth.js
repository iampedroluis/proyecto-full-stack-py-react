const API_URL = "http://localhost:8000/api/v1";

export async function login(credentials) {
  try {
    const response = await fetch(`${API_URL}/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(credentials),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Error al iniciar sesión");
    }

    return { success: true, data };
  } catch (error) {
    return { success: false, error: error.message };
  }
}
