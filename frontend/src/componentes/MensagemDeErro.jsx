import { CircleAlert } from 'lucide-react'

function MensagemDeErro({ mensagem }) {
  return (
    <div className="mx-auto mt-10 flex max-w-md flex-col items-center gap-2 rounded-lg border border-red-200 bg-red-50 px-6 py-4 text-center text-red-700">
      <CircleAlert className="h-6 w-6 text-red-500" />
      <p className="font-medium">Não foi possível carregar as leis.</p>
      <p className="text-sm text-red-600">{mensagem}</p>
    </div>
  )
}

export default MensagemDeErro
