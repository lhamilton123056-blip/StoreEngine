const images = [
    "../static/Menu_images/REV_VERONICA.jpeg",
    "../static/Menu_images/GTA6.jpg",
    "../static/Menu_images/AIR.jpg",
    "../static/Menu_images/CONSOLAS.jpEg",
    "../static/Menu_images/DIABLO_IV.jpg",
    "../static/Menu_images/F1.jpg",
    "../static/Menu_images/IPHONE_18.jpg",
    "../static/Menu_images/MARIOKART.jpg",
    "../static/Menu_images/NINTENDO.jpg",
    "../static/Menu_images/PS5.jpeg"

  ];
  
  let index = 0;
  
  function changeBackground() {
    document.getElementById("background-images").style.backgroundImage = `url(${images[index]})`;
    index = (index + 1) % images.length;
  }
  changeBackground(); // Cambiar la imagen inicial
  
  setInterval(changeBackground, 5000); // Cambiar la imagen cada 3 segundos (5000 milisegundos)