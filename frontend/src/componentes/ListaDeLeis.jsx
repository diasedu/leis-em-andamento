import { useRolagemInfinita } from '../ganchos/useRolagemInfinita.js'
import CarregandoMais from './CarregandoMais.jsx'
import CartaoDeLei from './CartaoDeLei.jsx'

const LEIS_POR_PAGINA = 10

function ListaDeLeis({ leis }) {
  const { quantidadeVisivel, temMaisItens, referenciaDoFimDaLista } = useRolagemInfinita(
    leis.length,
    LEIS_POR_PAGINA,
  )

  const leisVisiveis = leis.slice(0, quantidadeVisivel)

  return (
    <section>
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
        {leisVisiveis.map((lei) => (
          <CartaoDeLei
            key={lei.identificacao}
            lei={lei}
          />
        ))}
      </div>

      <div
        ref={referenciaDoFimDaLista}
        className="h-px"
        aria-hidden="true"
      />

      {renderizarIndicadorDeCarregamento(temMaisItens)}
    </section>
  )
}

function renderizarIndicadorDeCarregamento(temMaisItens) {
  if (!temMaisItens) {
    return null
  }

  return <CarregandoMais />
}

export default ListaDeLeis
