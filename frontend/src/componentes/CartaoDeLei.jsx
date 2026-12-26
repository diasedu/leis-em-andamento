import { useState } from 'react'
import { CalendarDays, FileText, Lightbulb, ScrollText, Sparkles } from 'lucide-react'
import JanelaPopUp from './JanelaPopUp.jsx'

function CartaoDeLei({ lei }) {
  const [mostrandoResumo, definirMostrandoResumo] = useState(false)
  const [popUpDeExemplosAberto, definirPopUpDeExemplosAberto] = useState(false)

  const temResumo = lei.resumo.resumo !== null
  const temExemplos = lei.resumo.exemplos.length > 0

  function alternarExibicaoDoResumo() {
    definirMostrandoResumo((estaMostrandoAtualmente) => !estaMostrandoAtualmente)
  }

  function abrirPopUpDeExemplos() {
    definirPopUpDeExemplosAberto(true)
  }

  function fecharPopUpDeExemplos() {
    definirPopUpDeExemplosAberto(false)
  }

  const textoExibido = obterTextoExibido(lei, mostrandoResumo)

  return (
    <article className="rounded-lg border border-slate-200 border-t-4 border-t-brasil-verde bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md">
      <div className="flex items-start justify-between gap-3">
        <h2 className="flex items-center gap-2 font-semibold text-brasil-azul">
          <ScrollText className="h-4 w-4 shrink-0 text-brasil-verde" />
          {lei.identificacao}
        </h2>

        <span className="flex shrink-0 items-center gap-1 rounded-full bg-brasil-amarelo px-2 py-0.5 text-xs font-semibold text-brasil-azul">
          <CalendarDays className="h-3 w-3" />
          {lei.ano}
        </span>
      </div>

      <p className="mt-2 text-sm text-slate-700">{textoExibido}</p>

      <div className="mt-3 flex flex-wrap gap-2">
        {renderizarTagDeResumir(temResumo, mostrandoResumo, alternarExibicaoDoResumo)}
        {renderizarTagDeExemplos(temExemplos, abrirPopUpDeExemplos)}
      </div>

      <p className="mt-3 flex items-center gap-1 text-xs text-slate-400">
        <CalendarDays className="h-3 w-3" />
        Apresentada em {lei.dataApresentacao}
      </p>

      {renderizarPopUpDeExemplos(popUpDeExemplosAberto, lei, fecharPopUpDeExemplos)}
    </article>
  )
}

function obterTextoExibido(lei, mostrandoResumo) {
  if (mostrandoResumo) {
    return lei.resumo.resumo
  }

  return lei.ementa
}

function renderizarTagDeResumir(temResumo, mostrandoResumo, alternarExibicaoDoResumo) {
  if (!temResumo) {
    return null
  }

  let texto
  let Icone
  if (mostrandoResumo) {
    texto = 'Ver ementa original'
    Icone = FileText
  } else {
    texto = 'Resumir'
    Icone = Sparkles
  }

  return (
    <button
      type="button"
      onClick={alternarExibicaoDoResumo}
      className="flex items-center gap-1.5 rounded-full border border-brasil-azul px-3 py-1 text-xs font-semibold text-brasil-azul transition hover:scale-105 hover:bg-brasil-azul hover:text-white active:scale-95"
    >
      <Icone className="h-3.5 w-3.5" />
      {texto}
    </button>
  )
}

function renderizarTagDeExemplos(temExemplos, abrirPopUpDeExemplos) {
  if (!temExemplos) {
    return null
  }

  return (
    <button
      type="button"
      onClick={abrirPopUpDeExemplos}
      className="flex items-center gap-1.5 rounded-full border border-brasil-verde px-3 py-1 text-xs font-semibold text-brasil-verde transition hover:scale-105 hover:bg-brasil-verde hover:text-white active:scale-95"
    >
      <Lightbulb className="h-3.5 w-3.5" />
      Exemplos práticos
    </button>
  )
}

function renderizarPopUpDeExemplos(popUpAberto, lei, fecharPopUpDeExemplos) {
  if (!popUpAberto) {
    return null
  }

  return (
    <JanelaPopUp
      titulo="Exemplos práticos"
      Icone={Lightbulb}
      aoFechar={fecharPopUpDeExemplos}
    >
      <ul className="list-disc space-y-2 pl-5 text-sm text-slate-700">
        {lei.resumo.exemplos.map((exemplo, indice) => (
          <li key={indice}>{exemplo}</li>
        ))}
      </ul>
    </JanelaPopUp>
  )
}

export default CartaoDeLei
