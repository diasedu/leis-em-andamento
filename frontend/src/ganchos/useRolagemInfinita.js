import { useEffect, useRef, useState } from 'react'

// Libera mais itens, de página em página, sempre que o fim da lista aparece na tela.
// O elemento que marca o fim da lista deve receber a referência devolvida em referenciaDoFimDaLista.
export function useRolagemInfinita(totalDeItens, itensPorPagina) {
  const [quantidadeVisivel, definirQuantidadeVisivel] = useState(itensPorPagina)
  const referenciaDoFimDaLista = useRef(null)

  const temMaisItens = quantidadeVisivel < totalDeItens

  // O observador é recriado a cada página liberada porque, ao começar a observar,
  // ele avisa na hora se o fim da lista ainda está visível. Assim, quando a página
  // não preenche a tela inteira, a próxima é liberada sem depender de rolagem.
  useEffect(() => {
    const elementoDoFimDaLista = referenciaDoFimDaLista.current

    if (!temMaisItens) {
      return
    }

    if (elementoDoFimDaLista === null) {
      return
    }

    function liberarProximaPaginaAoChegarNoFim(entradas) {
      const chegouAoFimDaLista = entradas.some((entrada) => entrada.isIntersecting)

      if (chegouAoFimDaLista) {
        definirQuantidadeVisivel((quantidadeAtual) => quantidadeAtual + itensPorPagina)
      }
    }

    const observador = new IntersectionObserver(liberarProximaPaginaAoChegarNoFim)

    observador.observe(elementoDoFimDaLista)

    return () => {
      observador.disconnect()
    }
  }, [quantidadeVisivel, temMaisItens, itensPorPagina])

  return { quantidadeVisivel, temMaisItens, referenciaDoFimDaLista }
}
