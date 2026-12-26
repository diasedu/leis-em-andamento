import { useEffect } from 'react'
import { createPortal } from 'react-dom'
import { X } from 'lucide-react'

function JanelaPopUp({ titulo, Icone, aoFechar, children }) {
  useEffect(() => {
    function fecharAoPressionarEscape(evento) {
      if (evento.key === 'Escape') {
        aoFechar()
      }
    }

    document.addEventListener('keydown', fecharAoPressionarEscape)

    return () => {
      document.removeEventListener('keydown', fecharAoPressionarEscape)
    }
  }, [aoFechar])

  return createPortal(
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 px-4"
      onClick={aoFechar}
    >
      <div
        className="max-h-[80vh] w-full max-w-lg overflow-y-auto rounded-lg bg-white p-6 shadow-lg"
        onClick={pararPropagacaoDoClique}
      >
        <div className="flex items-start justify-between gap-4">
          <h3 className="flex items-center gap-2 text-lg font-semibold text-brasil-azul">
            {renderizarIconeDoTitulo(Icone)}
            {titulo}
          </h3>

          <button
            type="button"
            onClick={aoFechar}
            className="rounded-full p-1 text-slate-400 transition hover:bg-slate-100 hover:text-slate-600"
            aria-label="Fechar"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="mt-4">{children}</div>
      </div>
    </div>,
    document.body,
  )
}

function pararPropagacaoDoClique(evento) {
  evento.stopPropagation()
}

function renderizarIconeDoTitulo(Icone) {
  if (!Icone) {
    return null
  }

  return <Icone className="h-5 w-5 text-brasil-verde" />
}

export default JanelaPopUp
