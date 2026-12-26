const CAMINHO_ENDPOINT_LEIS = '/api/leis-em-andamento'
const RESUMO_VAZIO = { resumo: null, exemplos: [] }

function interpretarResumo(resumoBruto) {
  if (!resumoBruto) {
    return RESUMO_VAZIO
  }

  try {
    const resumoInterpretado = JSON.parse(resumoBruto)

    return {
      resumo: resumoInterpretado.resumo ?? null,
      exemplos: resumoInterpretado.exemplos ?? [],
    }
  } catch {
    return RESUMO_VAZIO
  }
}

function converterParaFormatoDoFrontend(lei) {
  return {
    identificacao: lei.identificacao,
    ano: lei.ano,
    ementa: lei.ementa,
    dataApresentacao: lei.data_apresentacao,
    resumo: interpretarResumo(lei.resumo),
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
