const images = [

  ];
  
  let index = 0;
  
  function changeBackground() {
    document.getElementById("background-images").style.backgroundImage = `url(${images[index]})`;
    index = (index + 1) % images.length;
  }
  changeBackground(); // Cambiar la imagen inicial
  
  setInterval(changeBackground, 5000); // Cambiar la imagen cada 3 segundos (5000 milisegundos)