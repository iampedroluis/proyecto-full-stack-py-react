import { useState } from "react";
import { registerUser, getUsers } from "../api/users";
import "./Register.css";

function Register() {
  const [formData, setFormData] = useState({
    email: "",
    username: "",
    full_name: "",
    password: "",
  });
  const [message, setMessage] = useState({ text: "", type: "" });
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage({ text: "Registrando...", type: "info" });

    const result = await registerUser(formData);

    if (result.success) {
      setMessage({
        text: `✅ Usuario ${result.data.data.username} registrado exitosamente!`,
        type: "success",
      });
      setFormData({
        email: "",
        username: "",
        full_name: "",
        password: "",
      });
      setTimeout(() => loadUsers(), 500);
    } else {
      setMessage({
        text: `❌ Error: ${result.error}`,
        type: "error",
      });
    }

    setLoading(false);
  };

  const loadUsers = async () => {
    setLoading(true);
    const result = await getUsers(0, 20);

    if (result.success) {
      setUsers(result.data.data);
    } else {
      setMessage({
        text: `❌ Error al cargar usuarios: ${result.error}`,
        type: "error",
      });
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <div className="header">
        <h1>🚀 Registro de Usuarios</h1>
        <p>Sistema de gestión con FastAPI + PostgreSQL</p>
      </div>

      <div className="form-container">
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              type="email"
              id="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              placeholder="usuario@ejemplo.com"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="username">Nombre de Usuario</label>
            <input
              type="text"
              id="username"
              name="username"
              value={formData.username}
              onChange={handleChange}
              placeholder="johndoe"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="full_name">Nombre Completo</label>
            <input
              type="text"
              id="full_name"
              name="full_name"
              value={formData.full_name}
              onChange={handleChange}
              placeholder="John Doe"
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">Contraseña</label>
            <input
              type="password"
              id="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="Mínimo 8 caracteres"
              minLength={8}
              required
            />
          </div>

          <button type="submit" className="btn-primary" disabled={loading}>
            {loading ? "Registrando..." : "Registrar Usuario"}
          </button>
        </form>

        {message.text && (
          <div className={`message ${message.type}`}>{message.text}</div>
        )}
      </div>

      <div className="users-section">
        <h2>Usuarios Registrados</h2>
        <button
          onClick={loadUsers}
          className="btn-secondary"
          disabled={loading}
        >
          {loading ? "Cargando..." : "Cargar Usuarios"}
        </button>

        <div className="users-list">
          {users.length === 0 ? (
            <p className="no-data">No hay usuarios registrados</p>
          ) : (
            <div className="users-grid">
              {users.map((user) => (
                <div key={user.id} className="user-card">
                  <div className="user-avatar">
                    {user.username.charAt(0).toUpperCase()}
                  </div>
                  <div className="user-info">
                    <h3>{user.full_name || user.username}</h3>
                    <p className="user-email">{user.email}</p>
                    <p className="user-meta">@{user.username}</p>
                    <span
                      className={`user-status ${
                        user.is_active ? "active" : "inactive"
                      }`}
                    >
                      {user.is_active ? "🟢 Activo" : "🔴 Inactivo"}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default Register;
