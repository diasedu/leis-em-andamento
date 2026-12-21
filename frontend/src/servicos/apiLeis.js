const CAMINHO_ENDPOINT_LEIS = '/api/leis-em-andamento'

function converterParaFormatoDoFrontend(lei) {
  return {
    identificacao: lei.identificacao,
    ano: lei.ano,
    ementa: lei.ementa,
    dataApresentacao: lei.data_apresentacao,
  }
}

export async function buscarLeisEmAndamento() {
  const resposta = await fetch(CAMINHO_ENDPOINT_LEIS)

  if (resposta.status === 404) {
    return []
  }

  if (!resposta.ok) {
    throw new Error(`Falha ao buscar as leis em andamento (status ${resposta.status}).`)
  }

  const leis = await resposta.json()

  return leis.map(converterParaFormatoDoFrontend)
}
