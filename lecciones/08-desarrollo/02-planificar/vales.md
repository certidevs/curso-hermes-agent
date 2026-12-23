# Vales de descuento

Un vale resta una cantidad fija en euros al total de los productos.

## Reglas

- Cada vale tiene un código, un importe, una compra mínima y un último día.
- La compra mínima se mira después del descuento en porcentaje y antes del envío.
- El último día el vale todavía sirve.
- Si un vale no se puede aplicar, el pedido se cobra sin él y se dice el motivo.

## Ejemplos

El vale `MONTE10` resta 10 €, exige 50 € de compra y sirve hasta el 30 de junio de 2030.

| Productos | Día | Resultado |
|---|---|---|
| 60,00 € | 1 de junio | 50,00 € |
| 50,00 € | 30 de junio | 40,00 € |
| 49,99 € | 1 de junio | 49,99 €, "compra mínima de 50,00 €" |
| 60,00 € | 1 de julio | 60,00 €, "caducado" |

## Fuera de este cambio

- La web.
- Usar dos vales en el mismo pedido.
- Cualquier otro fallo que aparezca: apúntalo, no lo arregles.
