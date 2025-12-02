const API_URL = "http://localhost:8000/api/v1";

export async function registerUser(userData) {
  try {
    const response = await fetch(`${API_URL}/users`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(userData),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Error al registrar usuario");
    }

    return { success: true, data };
  } catch (error) {
    return { success: false, error: error.message };
  }
}

export async function getUsers(skip = 0, limit = 10) {
  try {
    const response = await fetch(
      `${API_URL}/users?skip=${skip}&limit=${limit}`
    );
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Error al obtener usuarios");
    }

    return { success: true, data };
  } catch (error) {
    return { success: false, error: error.message };
  }
}
