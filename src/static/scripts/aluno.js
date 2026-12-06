
function alteraOpcoesTurmas(element) {
  const elementoTurmas = document.getElementById('curso_turma')
  const elementoTemplate = document.getElementById(`opcoes_turmas_${element.value}`)
  elementoTurmas.innerHTML = elementoTemplate.innerHTML
}

document.addEventListener('DOMContentLoaded', function() {
  const elementoCurso = document.getElementById('curso')
  alteraOpcoesTurmas(elementoCurso)
})
