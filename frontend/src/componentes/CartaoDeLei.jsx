function CartaoDeLei({ lei }) {
  return (
    <article className="rounded-lg border border-slate-200 border-t-4 border-t-brasil-verde bg-white p-5 shadow-sm">
      <div className="flex items-start justify-between gap-3">
        <h2 className="font-semibold text-brasil-azul">{lei.identificacao}</h2>
        <span className="shrink-0 rounded-full bg-brasil-amarelo px-2 py-0.5 text-xs font-semibold text-brasil-azul">
          {lei.ano}
        </span>
      </div>

      <p className="mt-2 text-sm text-slate-700">{lei.ementa}</p>

      <p className="mt-3 text-xs text-slate-400">Apresentada em {lei.dataApresentacao}</p>
    </article>
  )
}

export default CartaoDeLei
