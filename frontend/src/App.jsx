import { useEffect, useState } from 'react'
import Cabecalho from './componentes/Cabecalho.jsx'
import Carregando from './componentes/Carregando.jsx'
import ListaDeLeis from './componentes/ListaDeLeis.jsx'
import MensagemDeErro from './componentes/MensagemDeErro.jsx'
import SemResultados from './componentes/SemResultados.jsx'
import { buscarLeisEmAndamento } from './servicos/apiLeis.js'

function App() {
  const [leis, definirLeis] = useState([])
  const [carregando, definirCarregando] = useState(true)
  const [mensagemDeErro, definirMensagemDeErro] = useState(null)

  // useEffect com array de dependências vazio ([]) roda uma única vez,
  // logo depois do componente aparecer na tela — é o lugar certo para
  // buscar dados externos. O callback do useEffect não pode ser async
  // diretamente, por isso a busca fica numa função declarada aqui dentro.
  useEffect(() => {
    async function carregarLeis() {
      try {
        const leisEncontradas = await buscarLeisEmAndamento()

        definirLeis(leisEncontradas)
      } catch (erro) {
        definirMensagemDeErro(erro.message)
      } finally {
        definirCarregando(false)
      }
    }

    carregarLeis()
  }, [])

  return (
    <div className="flex h-dvh flex-col bg-slate-50">
      <Cabecalho />

      <main className="flex-1 overflow-y-auto">
        <div className="mx-auto max-w-4xl px-6 py-8">
          {renderizarConteudo({ carregando, mensagemDeErro, leis })}
        </div>
      </main>
    </div>
  )
}

function renderizarConteudo({ carregando, mensagemDeErro, leis }) {
  if (carregando) {
    return <Carregando />
  }

  if (mensagemDeErro !== null) {
    return <MensagemDeErro mensagem={mensagemDeErro} />
  }

  if (leis.length === 0) {
    return <SemResultados />
  }

  return <ListaDeLeis leis={leis} />
}

export default App
