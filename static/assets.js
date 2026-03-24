// Este mensaje aparecerá en la consola del navegador de los usuarios (F12)
console.log("¡Motor JavaScript conectado y funcionando al 100%! 🚀");

document.addEventListener("DOMContentLoaded", () => {
  // Seleccionamos todas las tarjetas de los animales
  const tarjetas = document.querySelectorAll(".tarjeta");

  // Le añadimos un pequeño evento a cada tarjeta
  tarjetas.forEach((tarjeta) => {
    tarjeta.addEventListener("click", () => {
      // Cuando hagan clic en cualquier parte de la tarjeta, cambiará ligeramente su opacidad
      tarjeta.style.opacity = "0.8";
      setTimeout(() => {
        tarjeta.style.opacity = "1";
      }, 200);
    });
  });
});
