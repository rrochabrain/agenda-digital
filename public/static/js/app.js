// mascara do telefone
var telefone = document.getElementById("telefone");

if (telefone != null) {
  telefone.addEventListener("input", function () {
    var numeros = telefone.value.replace(/\D/g, "").substring(0, 11);

    if (numeros.length > 10) {
      telefone.value = "(" + numeros.substring(0, 2) + ") " + numeros.substring(2, 7) + "-" + numeros.substring(7);
    } else if (numeros.length > 6) {
      telefone.value = "(" + numeros.substring(0, 2) + ") " + numeros.substring(2, 6) + "-" + numeros.substring(6);
    } else if (numeros.length > 2) {
      telefone.value = "(" + numeros.substring(0, 2) + ") " + numeros.substring(2);
    } else if (numeros.length > 0) {
      telefone.value = "(" + numeros;
    } else {
      telefone.value = "";
    }
  });
}

// faz a busca sozinho quando para de digitar
var busca = document.getElementById("busca");
var timer;

if (busca != null) {
  busca.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      busca.form.submit();
    }, 400);
  });

  if (busca.value != "") {
    busca.focus();
    busca.setSelectionRange(busca.value.length, busca.value.length);
  }
}
