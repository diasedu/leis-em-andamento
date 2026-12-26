import { Landmark } from 'lucide-react'

function Cabecalho() {
  return (
    <header className="border-b-4 border-brasil-amarelo bg-brasil-azul">
      <div className="mx-auto flex max-w-4xl items-center gap-3 px-6 py-5">
        <span className="flex h-9 w-9 items-center justify-center rounded-full bg-brasil-verde">
          <Landmark
            className="h-5 w-5 text-white"
            strokeWidth={2}
          />
        </span>

        <h1 className="text-xl font-semibold text-white sm:text-2xl">Leis em Andamento</h1>
      </div>
    </header>
  )
}

export default Cabecalho
