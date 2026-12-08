
const classesArquivoAnexado = ['btn-outline-warning', 'border-warning']
const classesArquivoNaoAnexado = ['btn-outline-info', 'border-info']

function alteraOpcoesTurmas(element) {
  const elementoTurmas = document.getElementById('curso_turma')
  const elementoTemplate = document.getElementById(`opcoes_turmas_${element.value}`)
  elementoTurmas.innerHTML = elementoTemplate.innerHTML
}

function carregarDadosArquivo(elemento) {
  const {
    tipoDocumento,
    urlArquivo,
    nomeAluno,
  } = elemento.dataset

  document.getElementById('tipo_documento').textContent = `${tipoDocumento} de ${nomeAluno}`
  document.getElementById('documento').src = urlArquivo

  const iconesTemplate = document.getElementById('icones-documentos')
  const iconeDocumento = iconesTemplate.content.querySelector(`[data-tipo-documento="${tipoDocumento}"]`)

  document.getElementById('icone_tipo_documento').innerHTML = iconeDocumento ? iconeDocumento.outerHTML : ''
}

function removeClasses(elemento, classes) {
  for ( const klass of classes) {
    elemento.classList.remove(klass)
  }
}

function addClasses(elemento, classes) {
  for ( const klass of classes) {
    elemento.classList.add(klass)
  }
}

function alteraLabelArquivoPraAnexado(label) {
  const span = label.querySelector('span')
  const texto = span.querySelector('span')

  removeClasses(span, classesArquivoNaoAnexado)
  addClasses(span, classesArquivoAnexado)

  texto.textContent = 'Anexado'
}

function alteraLabelArquivoPraNaoAnexado(label) {
  const span = label.querySelector('span')
  const texto = span.querySelector('span')

  removeClasses(span, classesArquivoAnexado)
  addClasses(span, classesArquivoNaoAnexado)

  texto.textContent = 'Anexar Arquivo'
}

function trataArquivoAnexado(input) {
  const labelArquivo = document.querySelector(`#card-documentos label[for="${input.id}"]`)

  if (input.files && input.files[0]) {
    alteraLabelArquivoPraAnexado(labelArquivo)
  } else {
    alteraLabelArquivoPraNaoAnexado(labelArquivo)
  }
}

document.addEventListener('DOMContentLoaded', function() {
  const elementoCurso = document.getElementById('curso')
  alteraOpcoesTurmas(elementoCurso)

  for ( const arquivoInput of document.querySelectorAll('#card-documentos input[type="file"]') ) {
    arquivoInput.addEventListener('change', () => { trataArquivoAnexado(arquivoInput) })
  }
})
