import { Loader2 } from 'lucide-react'

function Carregando() {
  return (
    <div className="flex flex-col items-center gap-3 py-20 text-slate-500">
      <Loader2 className="h-8 w-8 animate-spin text-brasil-verde" />
      <p>Buscando as leis em andamento...</p>
    </div>
  )
}

export default Carregando
