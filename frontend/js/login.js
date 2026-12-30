const API_URL = "http://127.0.0.1:5000";
const formLogin = document.getElementById("form-login");
const mensajeError = document.getElementById("mensaje-error");
const botonEntrar = document.getElementById("boton-entrar");

formLogin.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    mensajeError.textContent = "";

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    botonEntrar.textContent = "Entrando...";

    try {
        const respuesta = await fetch(`${API_URL}/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password }),
        });
        const datos = await respuesta.json();

        if (respuesta.ok) {
            localStorage.setItem("token", datos.token);
            window.location.href = "canchas.html";
        } else {
            mensajeError.textContent = datos.error || "Revisá los datos ingresados.";
        }
    } catch (error) {
        mensajeError.textContent = "No se pudo conectar con el servidor.";
    } finally {
        botonEntrar.textContent = "Entrar";
    }
});