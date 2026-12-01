// ===== Máscara do telefone: (00) 00000-0000 =====
const campoTelefone = document.querySelector("#telefone");

if (campoTelefone) {
  campoTelefone.addEventListener("input", function () {
    const numeros = campoTelefone.value.replace(/\D/g, "").slice(0, 11);
    let texto = numeros;

    if (numeros.length > 10) {
      texto = numeros.replace(/^(\d{2})(\d{5})(\d{0,4}).*/, "($1) $2-$3");
    } else if (numeros.length > 6) {
      texto = numeros.replace(/^(\d{2})(\d{4})(\d{0,4}).*/, "($1) $2-$3");
    } else if (numeros.length > 2) {
      texto = numeros.replace(/^(\d{2})(\d{0,5}).*/, "($1) $2");
    } else if (numeros.length > 0) {
      texto = "(" + numeros;
    }

    campoTelefone.value = texto;
  });
}

// ===== Busca da lista: envia o formulário enquanto a pessoa digita =====
const campoBusca = document.querySelector("#busca");

if (campoBusca) {
  let espera;

  campoBusca.addEventListener("input", function () {
    clearTimeout(espera);
    espera = setTimeout(function () {
      campoBusca.form.submit();
    }, 400);
  });

  // Depois de buscar, devolve o cursor para o final do campo
  if (campoBusca.value) {
    campoBusca.focus();
    campoBusca.setSelectionRange(campoBusca.value.length, campoBusca.value.length);
  }
}
