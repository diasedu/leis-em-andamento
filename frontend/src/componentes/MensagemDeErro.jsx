function MensagemDeErro({ mensagem }) {
  return (
    <div className="mx-auto mt-10 max-w-md rounded-lg border border-red-200 bg-red-50 px-6 py-4 text-center text-red-700">
      <p className="font-medium">Não foi possível carregar as leis.</p>
      <p className="mt-1 text-sm text-red-600">{mensagem}</p>
    </div>
  )
}

export default MensagemDeErro
