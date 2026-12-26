import { Inbox } from 'lucide-react'

function SemResultados() {
  return (
    <div className="mx-auto mt-10 flex max-w-md flex-col items-center gap-2 rounded-lg border border-slate-200 bg-slate-50 px-6 py-4 text-center text-slate-600">
      <Inbox className="h-6 w-6 text-slate-400" />
      <p>Nenhuma lei em andamento foi encontrada ainda.</p>
    </div>
  )
}

export default SemResultados
