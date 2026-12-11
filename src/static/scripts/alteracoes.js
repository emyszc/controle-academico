for (const element of document.querySelectorAll('.json-data')) {
  const jsonData = JSON.parse(element.innerHTML)

  if (jsonData)
    element.innerHTML = JSON.stringify(jsonData, null, 4)
  else
    element.innerHTML = 'Sem Dados Enviados'
}
