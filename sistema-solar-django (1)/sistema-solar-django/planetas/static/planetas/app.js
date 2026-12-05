document.addEventListener('DOMContentLoaded', () => {
  // Evento 1: mostrar e esconder a curiosidade
  const botao = document.querySelector('#botao-curiosidade');
  const texto = document.querySelector('#curiosidade');

  if (botao && texto) {
    botao.addEventListener('click', () => {
      texto.classList.toggle('escondido');
      if (texto.classList.contains('escondido')) {
        botao.textContent = 'Mostrar curiosidade';
      } else {
        botao.textContent = 'Esconder curiosidade';
      }
    });
  }

  // Evento 2: calculadora do seu peso em cada planeta
  const calcular = document.querySelector('#calcular');
  const massa = document.querySelector('#massa');
  const aviso = document.querySelector('#aviso-peso');
  const tabela = document.querySelector('#tabela-pesos');

  if (calcular && massa && aviso && tabela) {
    const GRAVIDADE_TERRA = 9.81;

    calcular.addEventListener('click', () => {
      const kg = parseFloat(massa.value);

      if (isNaN(kg) || kg <= 0) {
        aviso.textContent = 'Digite uma massa válida, maior que zero.';
        tabela.classList.add('escondido');
        return;
      }

      aviso.textContent = '';
      tabela.classList.remove('escondido');

      tabela.querySelectorAll('tbody tr').forEach((linha) => {
        const gravidade = parseFloat(linha.dataset.gravidade);
        // peso sentido = massa x (gravidade do planeta / gravidade da Terra)
        const peso = kg * (gravidade / GRAVIDADE_TERRA);
        linha.querySelector('.peso').textContent =
          peso.toFixed(1).replace('.', ',') + ' kg';
      });
    });
  }
});
