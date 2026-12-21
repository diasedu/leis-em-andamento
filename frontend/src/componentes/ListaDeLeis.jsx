import CartaoDeLei from './CartaoDeLei.jsx'

function ListaDeLeis({ leis }) {
  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
      {leis.map((lei) => (
        <CartaoDeLei key={lei.identificacao} lei={lei} />
      ))}
    </div>
  )
}

export default ListaDeLeis
