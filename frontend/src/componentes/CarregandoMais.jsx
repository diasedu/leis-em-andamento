function CarregandoMais() {
  return (
    <div
      className="flex items-center justify-center gap-2 py-6 text-sm text-slate-500"
      role="status"
    >
      <span className="h-4 w-4 animate-spin rounded-full border-2 border-brasil-verde border-t-transparent" />
      <p>Carregando mais leis...</p>
    </div>
  )
}

export default CarregandoMais
