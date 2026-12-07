# FIN — Ley Fintech y Disposiciones CNBV (no seguridad)

## Fuentes
| Norma | Emisor | Publicación DOF | Última reforma considerada | URL oficial |
|---|---|---|---|---|
| Ley para Regular las Instituciones de Tecnología Financiera (LRITF) | Congreso de la Unión | 09-03-2018 | DOF 14-11-2025 (reformas: 20-05-2021, 24-01-2024, 14-11-2025; confirmado en índice de reformas de diputados.gob.mx al 07-12-2026) | https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://dof.gob.mx/nota_detalle_popup.php?codigo=5515623 |
| Disposiciones de carácter general aplicables a las instituciones de tecnología financiera ("CUITF") | CNBV | 10-09-2018 | DOF 06-07-2026 (resoluciones: 25-03-2019, 15-12-2021, 20-01-2023, 02-09-2024, 24-07-2025, 09-09-2025, 06-07-2026; compilación CNBV) | https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5537450 |
| Disposiciones aplicables a las instituciones de fondos de pago electrónico a que se refieren los artículos 48, segundo párrafo; 54, primer párrafo, y 56, primer y segundo párrafos de la LRITF ("Disposiciones conjuntas IFPE") — solo capítulos no tecnológicos | CNBV y Banco de México (conjuntas) | 28-01-2021 | Sin reformas localizadas (la página de Banxico solo lista el "Texto original" DOF 28-01-2021) | https://dof.gob.mx/nota_detalle.php?codigo=5610487 · https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/reglas-conjuntas-instituciones-de-fondos-de-pago-e/pagina-reglas-conjuntas-ins.html |
| Disposiciones de carácter general aplicables a los requerimientos de información que formulen las autoridades a que se refieren los artículos 142 LIC, … y 73 LRITF | CNBV | 12-02-2013 | DOF 24-12-2021 (compilación CNBV; reformas 26-08-2014, 13-03-2017, 04-09-2018, 24-12-2021) | https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20los%20requerimientos%20de%20informaci%C3%B3n%20que%20formulen%20las%20autoridades%20a%20que%20se.pdf |
| Disposiciones de carácter general aplicables a las entidades y emisoras supervisadas por la CNBV que contraten servicios de auditoría externa de estados financieros básicos ("CUAE") | CNBV | 26-04-2018 | DOF 15-11-2018 (compilación CNBV; no se localizaron reformas posteriores) | https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20entidades%20y%20emisoras%20supervisadas%20por%20la%20Comisi%C3%B3n%20Nacional%20Bancaria%20y%20de%20Valores%20que%20contraten%20servicios%20de%20auditor%C3%ADa%20externa%20de%20estados%20financieros%20b%C3%A1sicos.pdf |
| Disposiciones de carácter general relativas a las interfaces de programación de aplicaciones informáticas estandarizadas a que hace referencia la LRITF | CNBV | 04-06-2020 | Sin reformas localizadas | https://dof.gob.mx/nota_detalle.php?codigo=5594445 |
| Ley de Instituciones de Crédito (LIC) — solo arts. 103 y 105 | Congreso de la Unión | 18-07-1990 | DOF 14-11-2025 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIC.pdf |
| Ley sobre el Escudo, la Bandera y el Himno Nacionales (LEBHN) — solo art. 6o. | Congreso de la Unión | 08-02-1984 | DOF 21-07-2025 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LEBHN.pdf |

## Requisitos

### REG-FIN-01 · Catálogo cerrado de operaciones permitidas a la IFPE
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 22, fr. I–V; art. 25, fr. I–XIII y último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La IFPE solo puede emitir, administrar, redimir y transmitir fondos de pago electrónico (abrir cuentas de FPE, transferencias entre clientes, transferencias a/desde otras IFPE y Entidades Financieras, redención, registro de cuentas) y, adicionalmente, "únicamente" las actividades del art. 25 (medios de disposición, transmisión de dinero, servicios de redes de medios de disposición, procesamiento de pagos, sobregiros, activos virtuales, financiamiento propio no masivo, emisión de valores propios, depósitos en entidades, bienes, puesta en contacto y compraventa de activos virtuales). Cualquier otro producto (crédito distinto a sobregiro, inversión, seguros, captación) está fuera de su objeto.
- **Aplica a:** FE, BE, Mobile, Legal, Operación
- **Verificación FE:** Inventariar pantallas/flujos de producto (home, menús, onboarding, ofertas) y mapear cada uno a una fracción del art. 22 o 25; marcar como hallazgo cualquier oferta de "préstamo", "inversión", "plazo fijo", "BNPL", "seguro" ofrecida como producto propio.
- **Verificación BE:** Enumerar tipos de operación/transacción del ledger y endpoints de negocio; cada `operation_type` debe corresponder a una operación autorizada; no deben existir motores de crédito, cálculo de rendimientos ni productos de inversión propios.
- **Evidencia para auditoría:** Matriz producto ↔ fracción del art. 22/25 ↔ oficio de autorización CNBV; catálogo de tipos de operación del ledger.

### REG-FIN-02 · Nuevas operaciones solo con autorización específica
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 37, primer párrafo y fr. I–IV; art. 103, fr. V, inciso a); art. 105, párrafo "Se considerarán conductas graves", fr. III; art. 124, fr. I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La autorización de la CNBV menciona las Operaciones específicas que la IFPE puede realizar; para realizar otro tipo de Operaciones debe solicitar nueva autorización. Realizar actividades no autorizadas se multa con 30,000 a 150,000 UMA y es conducta grave.
- **Aplica a:** FE, BE, Mobile, Legal, Operación
- **Verificación FE:** Funcionalidades nuevas de producto deben estar detrás de feature flags que no se habiliten en producción sin evidencia de autorización; revisar que no existan pantallas "ocultas" o en beta abiertas al público para operaciones no autorizadas.
- **Verificación BE:** Feature flags/configuración por tipo de operación con campo de referencia al oficio de autorización; pruebas que fallen si se habilita una operación sin dicha referencia.
- **Evidencia para auditoría:** Oficio de autorización con operaciones listadas; registro de cambios de configuración de producto con aprobación de Cumplimiento.

### REG-FIN-03 · Moneda extranjera y activos virtuales solo con autorización previa de Banco de México
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF art. 22, fr. III; art. 23, fr. I; art. 26, segundo párrafo; art. 30, segundo y tercer párrafos; art. 37, último párrafo; art. 104, fr. I. CUITF art. 7, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** La IFPE opera en moneda nacional; emitir FPE referidos a moneda extranjera o activos virtuales, transferir en moneda extranjera o transmitir dinero en moneda extranjera requiere autorización previa de Banxico, y solo con los activos virtuales que Banxico determine. Si se autorizan, el capital mínimo sube a 700,000 UDIs (CUITF art. 7). Multa 30,000–150,000 UMA y delito (art. 124, fr. II) si se opera sin autorización. Las reglas operativas son del dominio BANXICO.
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** Selectores de moneda, montos y saldos deben estar fijos a MXN; no mostrar divisas, criptoactivos, tokens o "dólares digitales" si no hay autorización.
- **Verificación BE:** Campo `currency` restringido a `MXN` en cuentas, transacciones y SPEI salvo configuración con referencia a autorización Banxico; rechazar operaciones con otro código de moneda; no integrar proveedores de cripto/FX.
- **Evidencia para auditoría:** Esquema de datos/validaciones de moneda; en su caso, oficio de autorización de Banxico.

### REG-FIN-04 · Divulgación de riesgos de activos virtuales (solo si se operan)
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 34, fr. I–IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Si la IFPE opera activos virtuales, debe informar de manera sencilla y clara en su página de internet o medio que utilice para prestar su servicio, como mínimo, los cuatro riesgos siguientes (contenido mínimo obligatorio; la ley no fija redacción, se recomienda reproducirlo íntegro).
- **Texto literal:** "I. El activo virtual no es moneda de curso legal y no está respaldado por el Gobierno Federal, ni por el Banco de México; II. La imposibilidad de revertir las operaciones una vez ejecutadas, en su caso; III. La volatilidad del valor del activo virtual, y IV. Los riesgos tecnológicos, cibernéticos y de fraude inherentes a los activos virtuales."
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Si existe cualquier flujo de activos virtuales, verificar que el sitio web y la app muestren los cuatro puntos antes de operar y en una sección consultable; buscar las cadenas en i18n/CMS.
- **Verificación BE:** Si el contenido viene de CMS/API, que exista y no sea opcional; registrar aceptación/visualización previa a la primera operación con activos virtuales.
- **Evidencia para auditoría:** Capturas web/app; registro de visualización/aceptación por cliente.

### REG-FIN-05 · Custodia y entrega de activos virtuales (solo si se operan)
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 31, primer a tercer párrafos; art. 33, primer y segundo párrafos — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La IFPE debe poder entregar al cliente, cuando lo solicite, sus activos virtuales o el monto en moneda nacional; el contravalor de compraventas se entrega en el mismo acto; tiene prohibido vender, ceder, prestar, dar en garantía o afectar los activos virtuales que custodia por cuenta de clientes salvo por orden de éstos; derivados sobre activos virtuales solo con autorización de Banxico.
- **Aplica a:** BE, Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Si hay custodia, verificar que los movimientos de wallets de clientes solo se originen por instrucción del cliente (no hay endpoints de rehipotecación, préstamo o uso de saldos de clientes); conciliación 1:1 entre registro de clientes y wallets.
- **Evidencia para auditoría:** Conciliaciones de custodia; bitácora de instrucciones de cliente.

### REG-FIN-06 · Sobregiros: única forma de crédito y sin intereses ni comisiones
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 25, fr. V; art. 27, fr. I–IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Solo puede otorgar crédito como sobregiro derivado únicamente de la transmisión de FPE; no puede concederse con cargo a fondos de clientes; no puede cobrar intereses, accesorios ni comisiones; el saldo deudor se cobra en cuanto ingresen recursos del cliente deudor; monto máximo según límite de Banxico (dominio BANXICO).
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** Si existe sobregiro, no mostrar tasa, CAT, intereses ni comisiones asociadas; no presentarlo como "préstamo" o "línea de crédito" independiente.
- **Verificación BE:** Lógica de abono que primero liquide el saldo deudor del sobregiro; ausencia de cálculo de intereses/comisiones sobre saldos negativos; límite parametrizable con referencia a la regla Banxico; el fondeo del sobregiro debe venir de recursos propios (cuenta contable distinta a la concentradora de clientes).
- **Evidencia para auditoría:** Reglas de negocio del sobregiro; pruebas unitarias de liquidación automática; reporte R24 de sobregiros.

### REG-FIN-07 · Prohibición de pagar intereses, rendimientos o beneficios monetarios por el saldo
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 29, primer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La IFPE no puede pagar a sus clientes intereses ni cualquier otro rendimiento o beneficio monetario por el saldo que acumulen en el tiempo o mantengan en un momento dado. Solo puede ofrecer beneficios no monetarios si Banxico lo permite en sus disposiciones (dominio BANXICO).
- **Aplica a:** FE, BE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Buscar en textos, i18n, banners y CMS términos como "rendimiento", "intereses", "gana", "% anual", "GAT", "tu dinero crece", "cashback por saldo"; marcar cualquier promesa de beneficio ligado al saldo o a su permanencia.
- **Verificación BE:** No deben existir jobs, tablas ni reglas que calculen o abonen intereses/rendimientos/bonos en función del saldo promedio o saldo a fecha; revisar campañas/promociones que abonen dinero condicionadas a saldo.
- **Evidencia para auditoría:** Búsqueda de términos en repositorios; catálogo de promociones aprobado por Cumplimiento.

### REG-FIN-08 · Los recursos no son depósitos bancarios; emisión de FPE contra recepción
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 29, segundo a quinto párrafos; art. 23, fr. I–IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Los recursos recibidos para emitir FPE en ningún caso se consideran depósitos bancarios; los FPE se emiten en el mismo acto de su recepción (excepciones: adquirencia con tarjeta u operaciones con instituciones del exterior, con disponibilidad de recursos a más tardar al quinto día hábil). Si un tercero recibe recursos por cuenta de la IFPE (con autorización CNBV), la emisión sigue las disposiciones del art. 54.
- **Aplica a:** FE, BE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Copys y comprobantes no deben llamar "depósito bancario" o "cuenta bancaria" al saldo; usar "fondos de pago electrónico"/"saldo".
- **Verificación BE:** El abono al cliente (emisión de FPE) debe registrarse en la misma transacción que la recepción confirmada (p. ej., liquidación SPEI); no deben existir saldos "pendientes de emitir" fuera de las excepciones legales; si se usan excepciones, control de disponibilidad ≤ 5 días hábiles.
- **Evidencia para auditoría:** Diagrama de flujo de fondeo y asientos; muestreo de timestamps recepción vs. abono.

### REG-FIN-09 · Programas de lealtad y prepagos no convertibles a dinero
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 24, fr. I y II — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Los puntos/recompensas solo quedan fuera del régimen de FPE si no pueden convertirse a moneda de curso legal; si un programa de recompensas permite convertir a dinero, se trata como FPE (y además puede chocar con la prohibición de beneficios monetarios del art. 29).
- **Aplica a:** FE, BE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Revisar flujos de puntos/recompensas: no debe existir opción "canjear por saldo/dinero" ni "retirar puntos".
- **Verificación BE:** Los puntos deben vivir en un registro separado del ledger de FPE y sin endpoint de conversión a saldo o retiro.
- **Evidencia para auditoría:** Términos del programa de lealtad; modelo de datos de puntos.

### REG-FIN-10 · Reembolso del saldo a solicitud del cliente
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 29, sexto párrafo; art. 22, fr. IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La IFPE debe estar en posibilidad de reembolsar al cliente, cuando lo solicite, la cantidad equivalente a los FPE de que disponga, salvo los que formen parte de una orden de pago en ejecución y sujeto a los términos del contrato.
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** Debe existir un flujo visible para retirar/redimir el saldo disponible total (no solo parcial); no bloquear el retiro por condiciones comerciales (p. ej., saldo mínimo de permanencia).
- **Verificación BE:** Endpoint de redención que permita el saldo disponible completo (excluyendo retenciones por órdenes en ejecución); sin reglas de "saldo mínimo" que impidan redimir.
- **Evidencia para auditoría:** Prueba funcional de retiro total; cláusula contractual de reembolso.

### REG-FIN-11 · Designación de beneficiarios
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 29, séptimo a noveno párrafos — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** El cliente "deberá designar beneficiarios" y puede sustituirlos y modificar porcentajes en cualquier tiempo; en caso de fallecimiento se entrega el importe a los beneficiarios designados expresamente y por escrito en el porcentaje estipulado; sin beneficiarios, conforme a la legislación común. Aplica materialmente a personas físicas.
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** Onboarding de persona física con captura de beneficiarios (nombre, parentesco, porcentaje) y pantalla para consultarlos/modificarlos; validar que porcentajes sumen 100 %.
- **Verificación BE:** Entidad `beneficiarios` ligada a la cuenta con historial de cambios, fecha y evidencia de consentimiento del titular; validación de suma = 100 %; proceso operativo de pago por fallecimiento.
- **Evidencia para auditoría:** Registros de designación con firma/autenticación del cliente; bitácora de modificaciones.

### REG-FIN-12 · Cuentas sin movimiento: cuenta global y beneficencia pública
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 28, párrafos primero a sexto — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Saldos sin movimiento (abonos, redención, transmisión o consulta de saldo) durante tres años se abonan a una cuenta global, con aviso escrito (físico o electrónico) al cliente con 90 días de anticipación; el cobro de comisiones no cuenta como movimiento; no se pueden cargar comisiones a la cuenta global; si el cliente opera después, se le reintegra el total; prescriben a favor de la beneficencia pública a los 3 años (≤ 300 UMA) o 7 años (> 300 UMA) en la cuenta global; enterar dentro de 15 días a partir del 31 de diciembre; notificar a la CNBV el cumplimiento en los dos primeros meses de cada año.
- **Aplica a:** BE, FE, Mobile, Operación, Legal
- **Verificación FE:** La consulta de saldo en app/web debe registrarse como movimiento (evento auditable); si la cuenta está en cuenta global, la app debe permitir reactivar/recuperar.
- **Verificación BE:** Job de inactividad que excluya cargos de comisión del cómputo, registre la consulta de saldo como actividad, genere aviso a T-90 días, traspase a cuenta global, bloquee comisiones sobre la cuenta global, reintegre al operar el cliente, y calcule prescripción por umbral de 300 UMA.
- **Evidencia para auditoría:** Bitácora del job; avisos enviados; constancias de entero a beneficencia; acuse de notificación anual a CNBV.

### REG-FIN-13 · Origen y destino de recursos; efectivo y transferencias con el exterior solo con autorización
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF art. 45; CUITF art. 9, primer y segundo párrafos; arts. 10 y 11 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** La IFPE solo recibe recursos que provengan directamente de cuentas de depósito en Entidades Financieras y entrega recursos a sus clientes mediante abonos/transferencias a cuentas que éstos mantengan en Entidades Financieras y designen. Recibir/entregar efectivo requiere autorización CNBV (hasta 10,000 UDIs mensuales por cliente en recepción y 1,500 UDIs diarias en entrega, más niveles de cuenta Banxico). Transferencias desde/hacia cuentas en el exterior requieren autorización CNBV (hasta 1,700 UDIs mensuales por cliente de bajo riesgo; sin límite en otros) y no con jurisdicciones GAFI de alto riesgo.
- **Aplica a:** BE, FE, Mobile, Operación, Legal
- **Verificación FE:** El retiro a cuenta propia debe usar una cuenta destino registrada y designada por el cliente (CLABE/tarjeta de débito a su nombre); no ofrecer "depósito en efectivo" ni "envío internacional" sin autorización.
- **Verificación BE:** Validar que los fondeos entren por SPEI/medios desde cuentas de depósito; rechazar canales de efectivo no autorizados; si hay efectivo autorizado, acumuladores mensual (10,000 UDIs) y diario (1,500 UDIs) por cliente con conversión UDI vigente; bloquear transferencias con el exterior sin autorización y aplicar 1,700 UDIs/mes para bajo riesgo y lista de jurisdicciones GAFI.
- **Evidencia para auditoría:** Oficios de autorización CNBV (efectivo/exterior); configuración de límites; reportes de excepciones.

### REG-FIN-14 · Segregación de recursos de clientes y límite en cuentas a la vista
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 46, primer y segundo párrafos; art. 103, fr. VII, inciso a) y c); art. 105, conductas graves fr. II — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Mantener recursos propios segregados de los de clientes e identificados por cliente; depositar el dinero de clientes a más tardar al final del día en cuentas a la vista a nombre de la IFPE distintas de las de recursos propios, o en reportos a un día con valores gubernamentales/Banxico (directo o vía fideicomiso). El saldo en cuentas a la vista no puede superar el máximo entre 1 millón de UDIs y el doble de la mayor redención en 24 horas de los últimos 365 días. Usar fondos de clientes para fines distintos es conducta grave.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Cuentas contables/bancarias separadas (concentradora de clientes vs. propia) parametrizadas; conciliación diaria suma de saldos de clientes = saldo concentradora + reportos; cálculo diario del límite (1 M UDIs vs. 2× máxima redención 24 h móvil de 365 días) con alerta; ningún pago de gastos propios desde la concentradora.
- **Evidencia para auditoría:** Conciliaciones diarias firmadas; cálculo del límite; contratos de cuentas y reporto/fideicomiso.

### REG-FIN-15 · Registro de cuentas transaccional
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 47, primer párrafo; art. 22, fr. V; art. 103, fr. IV, inciso a), y fr. V, inciso f) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Llevar un registro de cuentas sobre movimientos transaccionales que identifique a cada titular y sus saldos (FPE y, en su caso, activos virtuales), actualizado con cada ingreso, transferencia y retiro. No incluir información transaccional en el registro: multa 30,000–150,000 UMA. (Requisitos de seguridad/continuidad del registro: dominio SEG.)
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Ledger de doble partida con titular identificado por cuenta, saldo derivable de movimientos, inmutabilidad (sin UPDATE/DELETE de movimientos; correcciones por contra-asiento), y cobertura de todos los tipos de operación (incluidos los de comisionistas y cuenta global).
- **Evidencia para auditoría:** Modelo de datos del ledger; prueba de reconstrucción de saldo desde movimientos.

### REG-FIN-16 · Comprobantes de operación o estados de cuenta electrónicos
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 47, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Poner a disposición de los clientes, a través de sus plataformas y de manera electrónica, comprobantes de cada operación realizada o estados de cuenta que avalen, entre otros, sus derechos de cobro y las instrucciones otorgadas. (Contenido de estados de cuenta: dominios BANXICO/CONDUSEF.)
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Cada operación debe tener comprobante descargable/consultable (fecha, monto, ordenante, beneficiario, clave de rastreo SPEI, estatus, instrucción); sección de estados de cuenta en web PM y app PF.
- **Verificación BE:** Endpoint de comprobante por transacción y generación periódica de estado de cuenta; para PM, que el comprobante refleje quién capturó y quién autorizó (maker-checker) como evidencia de la instrucción.
- **Evidencia para auditoría:** Muestras de comprobantes y estados de cuenta; trazabilidad instrucción → comprobante.

### REG-FIN-17 · Conservación de comprobantes por 10 años
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 48, tercer párrafo; art. 103, fr. II; art. 128 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Conservar mínimo diez años los comprobantes originales de las Operaciones, impresos o en medios electrónicos conforme a la norma oficial mexicana de digitalización y conservación de mensajes de datos, relacionables con la operación y su registro. Incumplir: multa 3,000–15,000 UMA; destruir o modificar registros antes del plazo es delito.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Políticas de retención ≥ 10 años en BD, almacenamiento de objetos y backups (sin TTL/lifecycle menor); vínculo comprobante ↔ id de transacción; mecanismo de conservación de mensajes de datos (constancia NOM-151 o equivalente) para comprobantes/contratos digitales; bloqueo de borrado (object lock/WORM).
- **Evidencia para auditoría:** Configuración de lifecycle/retención; muestras de comprobantes antiguos recuperados; constancias de conservación.

### REG-FIN-18 · Leyenda "Ni el Gobierno Federal…" en web, app, publicidad y contratos
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 11, tercer párrafo; art. 103, fr. V, inciso c) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Señalar expresamente lo dispuesto en el párrafo en (i) páginas de internet, (ii) mensajes mostrados en aplicaciones informáticas o transmitidos por medios electrónicos/digitales usados para ofrecer y realizar operaciones, (iii) publicidad y (iv) contratos. La ley exige "señalar expresamente lo mencionado en este párrafo", sin fórmula sacramental; se recomienda reproducir el texto íntegro. Omitir divulgación exigida por la ley: multa 30,000–150,000 UMA.
- **Texto literal:** "Ni el Gobierno Federal ni las entidades de la administración pública paraestatal podrán responsabilizarse o garantizar los recursos de los Clientes que sean utilizados en las Operaciones que celebren con las ITF o frente a otros, así como tampoco asumir alguna responsabilidad por las obligaciones contraídas por las ITF o por algún Cliente frente a otro, en virtud de las Operaciones que celebren."
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal, BE
- **Verificación FE:** Buscar la cadena (o constante i18n) en footer global del sitio público, portal PM (login y post-login), app móvil (pantalla de bienvenida/onboarding, "Acerca de"/legal, pantallas de contratación y de confirmación de operación), landing pages y plantillas de publicidad digital; verificar que no esté truncada ni condicionada a un flag.
- **Verificación BE:** Plantillas de contratos (PDF/HTML), correos y notificaciones transaccionales de contratación incluyen la leyenda; si se sirve desde CMS/config, que sea obligatoria y versionada.
- **Evidencia para auditoría:** Capturas por canal con fecha; plantillas de contrato y publicidad aprobadas por Cumplimiento.

### REG-FIN-19 · Difusión notoria de que la IFPE está autorizada, regulada y supervisada
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 12, primer párrafo, segunda oración; art. 103, fr. V, inciso c) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Difundir de manera notoria, en los medios por los cuales contacta a sus clientes, que se encuentra autorizada, regulada y supervisada por las Autoridades Financieras (CNBV y Banxico). No hay texto literal obligatorio; debe contener las tres ideas.
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** En sitio público, portal PM, app y correos/SMS de contacto, verificar mención visible (no oculta en T&C) con las palabras "autorizada", "regulada" y "supervisada" y la identificación de las autoridades (CNBV, Banco de México); idealmente con referencia a la publicación de la autorización en el DOF (art. 38).
- **Verificación BE:** Plantillas de notificaciones/correos de contacto con el texto; contenido del CMS no opcional.
- **Evidencia para auditoría:** Capturas por canal; referencia del oficio/DOF de autorización.

### REG-FIN-20 · Denominación social con "institución de fondos de pago electrónico"
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF art. 12, primer párrafo, primera oración; CUITF art. 3, fr. IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** La IFPE debe agregar a su denominación las palabras "institución de fondos de pago electrónico". En la solicitud de autorización se informa la denominación y el nombre comercial o marca con que ofrecerá servicios.
- **Texto literal:** "institución de fondos de pago electrónico"
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal, BE
- **Verificación FE:** Donde aparezca la razón social (footer, aviso legal, contratos, comprobantes, stores) debe ser la denominación completa incluyendo "Institución de Fondos de Pago Electrónico"; la marca comercial usada debe ser la informada a CNBV.
- **Verificación BE:** Constante/config de razón social única reutilizada en PDFs, comprobantes, CFDI/estados de cuenta y correos (sin variantes abreviadas).
- **Evidencia para auditoría:** Escritura/estatutos con denominación; capturas de footer y comprobantes.

### REG-FIN-21 · Uso exclusivo de las expresiones ITF/IFPE: socios, co-branding y comisionistas
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones conjuntas IFPE (CNBV-Banxico)
- **Artículo:** LRITF art. 12, segundo y tercer párrafos; art. 103, fr. I; art. 110; art. 129. Disposiciones conjuntas IFPE art. 54, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5610487
- **Obligación:** Las expresiones "institución de tecnología financiera", "ITF", "institución de fondos de pago electrónico" u otras semejantes no pueden usarse en nombre, publicidad, interfaces, apps o páginas de personas distintas a ITF autorizadas (multa 1,000–5,000 UMA; ostentarse como ITF sin autorización es delito). Los comisionistas deben informar a los clientes que actúan a nombre y por cuenta de la IFPE.
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** En experiencias white-label/co-branding o embebidas en sitios de socios, la marca del socio no debe presentarse como IFPE; debe identificarse a la IFPE como proveedor del servicio; en flujos de comisionistas, mensaje "operación a nombre y por cuenta de [IFPE]".
- **Verificación BE:** Configuración de tenant/partner que obligue a mostrar la denominación de la IFPE; plantillas de comprobantes de comisionista con la leyenda de actuación por cuenta de la IFPE.
- **Evidencia para auditoría:** Contratos con socios/comisionistas; capturas de experiencias co-branded.

### REG-FIN-22 · No usar "banco", "crédito", "ahorro", "fiduciario" ni presentar el saldo como depósito
- **Norma:** Ley de Instituciones de Crédito (Congreso de la Unión); Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** LIC art. 105, primer párrafo; LIC art. 103, primer párrafo y fr. I; LRITF art. 29, segundo párrafo; art. 11, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LIC.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Las palabras banco, crédito, ahorro, fiduciario u otras semejantes en cualquier idioma que hagan inferir el ejercicio de banca y crédito no pueden usarse en el nombre de personas morales y establecimientos distintos de instituciones de crédito (LIC 105). Los recursos de la IFPE no son depósitos bancarios (LRITF 29). El texto de LIC 105 se refiere a "nombre"; extenderlo a marcas de producto y copys es interpretación prudencial apoyada en la prohibición de información engañosa (LRITF 11).
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Buscar en nombres de producto, marca, dominio, nombre de la app en stores, copys e i18n: "banco", "bank", "banca", "neobanco", "cuenta de ahorro", "ahorra", "savings", "depósito bancario", "crédito"/"credit" (salvo descripción precisa del sobregiro), "fiduciario"; marcar para revisión legal.
- **Verificación BE:** Nombres de producto/catálogos expuestos por API y plantillas de comunicación sin esos términos.
- **Evidencia para auditoría:** Dictamen legal de naming/marca; resultado de búsqueda de términos.

### REG-FIN-23 · Prohibición de información falsa o engañosa y reglas de promoción
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 11, segundo párrafo, primera oración; art. 13, cuarto párrafo; art. 103, fr. V, inciso b); art. 105, conductas graves fr. I; art. 127 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La IFPE debe tomar medidas para evitar que se difunda información falsa o engañosa a través de ella (multa 30,000–150,000 UMA; conducta grave; delito si se difunde información falsa o que induzca al error). Las Entidades Financieras accionistas de la IFPE no pueden usar su personal y canales de promoción propios para promover a la IFPE. Requisitos detallados de publicidad: dominios CONDUSEF/BANXICO.
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Revisar claims absolutos o no sustentados ("sin riesgo", "garantizado", "protegido por el gobierno", "100 % seguro", "respaldado por Banxico/CNBV"), comparativos sin fuente y montos/condiciones de promociones sin vigencia; si hay contenido generado por usuarios (p. ej., cobros con concepto), mecanismos de moderación/reporte.
- **Verificación BE:** Flujo de aprobación de contenido publicitario (CMS con estado "aprobado por Cumplimiento" antes de publicar); bitácora de versiones de piezas publicadas.
- **Evidencia para auditoría:** Registro de aprobaciones de publicidad; histórico de piezas publicadas.

### REG-FIN-24 · Información al cliente sobre riesgos y responsabilidades
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 11, segundo párrafo, segunda oración; art. 39, fr. V; art. 103, fr. V, inciso c) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Difundir información que permita a los clientes identificar los riesgos de las Operaciones; contar con políticas de divulgación de riesgos y responsabilidades en lenguaje sencillo y claro, que incluyan conceptos y montos de todas las comisiones, cargos o retenciones, y advertencias sobre el uso de la interfaz, página o medio electrónico. No se localizaron disposiciones CNBV específicas para IFPE sobre este contenido (las de la CUITF art. 43 son solo para IFC).
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Sección accesible ("Riesgos"/"Información importante") en sitio, portal PM y app, enlazada desde contratación; advertencias de uso del canal visibles antes de operar.
- **Verificación BE:** Contenido versionado y registro de qué versión vio/aceptó el cliente al contratar.
- **Evidencia para auditoría:** Política de divulgación de riesgos aprobada (la presentada con la solicitud de autorización); capturas y bitácora de aceptación.

### REG-FIN-25 · Uso de logotipos o emblemas de autoridades
- **Norma:** Ley sobre el Escudo, la Bandera y el Himno Nacionales (Congreso de la Unión); Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** LEBHN art. 6o., primer párrafo; LRITF art. 11, segundo párrafo; art. 130 — **Estado:** ⚠️ por validar (LEBHN art. 6o. y LRITF verificados; no se localizó en LRITF ni en disposiciones CNBV una regla expresa sobre uso de logotipos de CNBV/Banxico en publicidad; posible regla en disposiciones de CONDUSEF — dominio de otro investigador)
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LEBHN.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Las personas morales que no son autoridades solo pueden reproducir el Escudo Nacional con autorización de SEGOB y para fines de culto/difusión del símbolo; logotipos institucionales que lo contengan no deben usarse en publicidad. Usar emblemas de autoridades para sugerir respaldo o garantía puede constituir información engañosa (art. 11) y, si suplanta a la autoridad, delito (art. 130). La mención de supervisión debe ser textual (REG-FIN-19).
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Buscar assets (`*.svg`, `*.png`) y referencias a logos de CNBV, Banxico, SHCP, CONDUSEF, IPAB o Escudo Nacional en sitio, app y plantillas; si existen, requerir autorización documentada.
- **Verificación BE:** Plantillas de correo/PDF sin logos de autoridades.
- **Evidencia para auditoría:** Inventario de assets gráficos; dictamen legal sobre uso de emblemas.

### REG-FIN-26 · Comisiones: transparencia y prohibiciones expresas de la LRITF
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV); Disposiciones conjuntas IFPE (CNBV-Banxico)
- **Artículo:** LRITF art. 39, fr. V; art. 27, fr. II; art. 28, primer párrafo. CUITF art. 3, fr. II, inciso b). Disposiciones conjuntas IFPE art. 47, fr. II, inciso f), numeral 5 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5610487
- **Obligación:** Divulgar conceptos y montos de la totalidad de comisiones, cargos o retenciones (política presentada con la autorización; plan de negocios con comisiones). Prohibido cobrar intereses, accesorios o comisiones por sobregiros; prohibido cargar comisiones a la cuenta global; los cargos por comisión no cuentan como movimiento para inactividad; los comisionistas no pueden cobrar comisiones por cuenta propia ni recibir diferenciales. El régimen general de comisiones (registro, autorización, límites) corresponde a los dominios BANXICO y CONDUSEF.
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** Tabla de comisiones visible y consistente con el motor de cobro; ninguna comisión asociada a sobregiro; montos mostrados antes de confirmar cada operación con costo.
- **Verificación BE:** Catálogo de comisiones único (fuente de verdad) consumido por FE y motor de cargos; reglas que impidan comisión sobre sobregiro y sobre cuenta global; exclusión de cargos de comisión en el cálculo de inactividad.
- **Evidencia para auditoría:** Catálogo de comisiones vigente vs. publicado; pruebas de reglas de cobro.

### REG-FIN-27 · Contratación por canales digitales: consentimiento expreso y contenido mínimo
- **Norma:** Disposiciones conjuntas IFPE (CNBV-Banxico); Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** Disposiciones conjuntas IFPE art. 2, primer párrafo y fr. I (incisos a–e), II y III; art. 3, fr. I–III. LRITF art. 56, tercer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487 · https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Al pactar operaciones y servicios por canales de instrucción, requerir consentimiento expreso del cliente (puede obtenerse mediante autenticación); el contrato debe establecer de forma clara: operaciones/servicios disponibles por canal, mecanismos de autenticación y responsabilidades, mecanismos de notificación, cancelación con mecanismos similares a la contratación, y restricciones operativas; informar antes de contratar los términos y condiciones de uso del canal y mantenerlos consultables; informar riesgos del canal y sugerencias de prevención; modificaciones con afectación financiera requieren consentimiento expreso. Las formas de autenticación que cumplan las disposiciones tienen los efectos de la firma autógrafa. (Aspectos técnicos de autenticación/notificaciones: dominio SEG.)
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** Pantalla de T&C mostrada antes de la aceptación (no pre-marcada), con enlace permanente a T&C vigentes; flujo de cancelación accesible desde el mismo canal; aviso de riesgos del canal; nuevo consentimiento al cambiar condiciones con impacto financiero.
- **Verificación BE:** Registro de consentimiento (id cliente/usuario PM, versión de contrato y T&C, timestamp, canal, evidencia de autenticación); versionado de contratos; endpoint de cancelación.
- **Evidencia para auditoría:** Bitácora de consentimientos por versión; contrato vigente con los incisos a)–e).

### REG-FIN-28 · Secreto financiero: solo cliente, representantes y apoderados
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 73, primer párrafo y párrafo de responsabilidad ("Los empleados y funcionarios de las ITF serán responsables…"); art. 58, penúltimo párrafo; art. 70, segundo párrafo; art. 77 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** La información de actividades, servicios y Operaciones es confidencial: solo puede darse al propio cliente, sus representantes legales o quienes tengan poder para disponer o intervenir en la Operación o servicio. Excepciones: autoridades del art. 73 (vía CNBV), PLD (art. 58), CNBV/Banxico (art. 70) e intercambio por APIs (art. 77). Empleados responden por violación del secreto y la IFPE repara daños y perjuicios.
- **Aplica a:** FE, BE, Mobile, Operación, Legal
- **Verificación FE:** Portal PM: los usuarios solo ven cuentas/operaciones de las empresas para las que tienen facultades registradas; roles de consulta ligados a poderes/autorizaciones del cliente; sin exposición de datos de terceros en búsquedas, autocompletados o comprobantes compartibles (enmascarar cuentas de contrapartes). App PF: sin datos de otros clientes en pantallas de transferencias P2P más allá de lo necesario.
- **Verificación BE:** Autorización a nivel objeto (cuenta ↔ usuario ↔ facultad/poder vigente); vigencia de poderes con baja automática; acceso interno (backoffice/soporte) por necesidad con bitácora; ningún endpoint que devuelva saldos/movimientos sin verificar titularidad o poder.
- **Evidencia para auditoría:** Matriz de roles vs. facultades; registro de poderes de PM; bitácoras de acceso.

### REG-FIN-29 · Uso de información de clientes para fines distintos a las Operaciones
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 122; art. 73, primer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Es delito (2 a 6 años de prisión) utilizar o divulgar información financiera o confidencial de los clientes para cualquier fin distinto a la realización de las Operaciones sin autorización previa y expresa del cliente. (Régimen de datos personales/aviso de privacidad: dominio DATOS.)
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** SDKs de analítica, publicidad, pixels, session replay y crash reporting no deben recibir saldos, montos, conceptos, CLABE, nombres de contrapartes ni identificadores de operación; revisar eventos de tracking y enmascaramiento en session replay.
- **Verificación BE:** Integraciones con terceros (CRM, marketing, data warehouse externo, LLMs) no deben exportar información financiera de clientes sin consentimiento expreso registrado; flags de consentimiento por finalidad.
- **Evidencia para auditoría:** Inventario de SDKs y flujos de datos a terceros; registros de consentimiento expreso por finalidad.

### REG-FIN-30 · Atención de requerimientos de autoridades vía CNBV (aseguramiento, desbloqueo, transferencia)
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a los requerimientos de información que formulen las autoridades… (CNBV)
- **Artículo:** LRITF art. 73, segundo a quinto párrafos y antepenúltimo a último párrafos; art. 103, fr. III y IX. DCG requerimientos arts. 1, fr. III; 2, fr. VII; 4, fr. I, II y V — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20los%20requerimientos%20de%20informaci%C3%B3n%20que%20formulen%20las%20autoridades%20a%20que%20se.pdf
- **Obligación:** Responder en los plazos y condiciones que fije la CNBV los requerimientos de autoridades (información/documentación, órdenes de aseguramiento o desbloqueo de cuentas y transferencias de fondos), que llegan por conducto de la CNBV (o directamente de autoridad judicial). No responder en plazo: multa de 1 a 15,000 UMA. Los requerimientos identifican a la persona por nombre/denominación y RFC (o domicilio, CURP o fecha de nacimiento) y precisan periodo e información (saldos, contratos, estados de cuenta).
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** Backoffice: módulo para registrar requerimientos y ejecutar aseguramiento/desbloqueo con doble autorización; la app/portal debe reflejar la cuenta asegurada sin revelar el motivo más allá de lo permitido.
- **Verificación BE:** Búsqueda de clientes por RFC, CURP, nombre y fecha de nacimiento; generación de estados de cuenta/movimientos por periodo arbitrario; estado "asegurada" que bloquee cargos por el monto ordenado; operación de transferencia por orden de autoridad; bitácora con folio del oficio y fechas de vencimiento.
- **Evidencia para auditoría:** Registro de requerimientos con folio, fecha de recepción y respuesta; evidencias de aseguramiento/desbloqueo.

### REG-FIN-31 · Contratación de servicios con terceros (outsourcing): autorización, aviso, cláusulas y padrón
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones conjuntas IFPE (CNBV-Banxico)
- **Artículo:** LRITF art. 54, primer a tercer párrafos. Disposiciones conjuntas IFPE art. 44, fr. I–III y párrafos siguientes; art. 45; art. 49, fr. II; art. 51, fr. I–IV; art. 52, fr. I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5610487
- **Obligación:** Requieren autorización de Banxico y CNBV los terceros que (I) traten Información Personal/Sensible, identificaciones o biometría con privilegios de acceso, (II) hagan contabilidad o tesorería en el extranjero, o (III) sean proveedor primario de servicios cuya interrupción impida emitir, administrar, redimir o transmitir FPE; aviso con 20 días hábiles para proveedores secundarios y entidades financieras reguladas. Contratos en español con cláusulas obligatorias (apego al art. 54 LRITF, acceso de auditores y autoridades, confidencialidad, aviso de subcontratación, devolución/eliminación segura de información, etc.); aprobación del director general; padrón de proveedores y subcontratados actualizado. (Controles técnicos de seguridad y nube: dominio SEG.)
- **Aplica a:** BE, Legal, Operación
- **Verificación FE:** SDKs/servicios de terceros embebidos en web/app (KYC, biometría, firma, analítica) deben estar en el padrón y, si tratan biometría/identificaciones, contar con autorización.
- **Verificación BE:** Inventario de dependencias externas (APIs, SaaS, cloud, KYC, SPEI connector, core) conciliado contra el padrón del art. 52 fr. I (nombre, servicio, datos tratados, sistemas, interfaces, ubicación y centros de datos, oficio de autorización); alerta si se agrega un proveedor nuevo sin registro.
- **Evidencia para auditoría:** Padrón de proveedores; oficios de autorización/acuses de aviso; contratos con cláusulas obligatorias.

### REG-FIN-32 · Comisionistas: operaciones, límites, identificación y listado público
- **Norma:** Disposiciones conjuntas IFPE (CNBV-Banxico); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** Disposiciones conjuntas IFPE art. 46, fr. I–VI y párrafos siguientes; art. 47, fr. I y II; art. 48, fr. I y II; art. 52, fr. II y penúltimo y último párrafos; art. 54; art. 55. CUITF art. 100 (Serie R26) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487 · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Comisionistas solo para: retiros de efectivo, recepción de efectivo, consultas, puesta en circulación de instrumentos, apertura de cuentas y transferencias/pago de servicios, en moneda nacional y con autorización CNBV. Límites por comisionista y por cuenta: retiros 1,500 UDIs diarias; recepción 4,000 UDIs diarias (además de CUITF art. 9). Mantener identificadas por separado las operaciones vía comisionista; verificar que el comisionista informe que actúa a nombre y por cuenta de la IFPE; la IFPE responde por sus comisionistas. Difundir en página de Internet o aplicación el listado de módulos/establecimientos habilitados, las operaciones que se pueden realizar en cada uno y los montos máximos por operación. Reporte R26 a CNBV.
- **Aplica a:** FE, BE, Mobile, Operación, Legal
- **Verificación FE:** Si hay red de comisionistas: localizador/listado en sitio o app con establecimiento, domicilio, operaciones permitidas y monto máximo por operación; actualización desde el padrón.
- **Verificación BE:** Canal/origen `comisionista` en cada transacción con id de establecimiento; acumuladores diarios por cuenta y comisionista (1,500/4,000 UDIs) con rechazo automático; padrón de comisionistas (art. 52 fr. II) como fuente del listado público y del reporte R26.
- **Evidencia para auditoría:** Oficio de autorización CNBV; padrón; listado publicado; reportes R26; bitácora de rechazos por límite.

### REG-FIN-33 · Reportes regulatorios IFPE a la CNBV (Anexo 19 vía SITI)
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF art. 57; CUITF arts. 100, 101 (fr. I, incisos a y b; fr. II), 102 y 103 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Enviar a la CNBV vía SITI: mensual R24 (G-2470 "Información relativa a Clientes y Operaciones") dentro de los primeros 10 días hábiles del mes siguiente; mensual R01 (A-0111), R08 (D-0843), R10 (A-10111, A-10121), R13 (B-13211, B-13221) y R26 (A-2610, A-2611, B-2612, C-2613) dentro del mes siguiente; trimestral R13 (A-13111, A-13161) y R27 (A-2701 Reclamaciones) dentro del mes siguiente al trimestre. Envío vacío si no hay información; una sola vez, sin modificación posterior; consistencia entre reportes; información deficiente se tiene por no presentada. Designar responsables de calidad y envío (Anexo 20, cesiti@cnbv.gob.mx) y notificar sustituciones en 3 días hábiles. El R24 incluye información transaccional de cuentas de FPE, cuentas de recursos de clientes y propios, sobregiros y comisiones cobradas.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Pipelines de generación de R24 G-2470 con el layout CNBV (extracción reproducible desde el ledger, no desde hojas manuales); registro de reclamaciones con los campos del R27; padrón de comisionistas para R26; validaciones de consistencia cruzada (R01/R13 vs. R24) antes del envío; calendario con alertas de vencimiento; resguardo de acuses SITI.
- **Evidencia para auditoría:** Acuses SITI por periodo; scripts/versiones de generación; designación de responsables (Anexo 20).

### REG-FIN-34 · Entrega de información a CNBV/Banxico e inspección
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 70; art. 71, párrafos octavo y noveno ("Las ITF que sean objeto de una visita de inspección…" y "En la documentación…"); art. 103, fr. III y fr. VII, inciso e) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Proporcionar a CNBV y Banxico la información que requieran sobre sus Operaciones y las de sus clientes, incluso individualmente, y permitir acceso irrestricto en visitas de inspección a documentación, registros e Infraestructura Tecnológica; no cumplir en tiempo: multa 1,000–150,000 UMA; obstaculizar: 15,000–100,000 UMA. Este suministro no viola el secreto financiero.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Capacidad de extracción ad hoc (por cliente, cuenta, periodo, tipo de operación) desde fuentes auditables; accesos de solo lectura para supervisores con bitácora.
- **Evidencia para auditoría:** Procedimiento de atención a requerimientos de supervisión; tiempos de respuesta históricos.

### REG-FIN-35 · Criterios contables IFPE (Anexo 7)
- **Norma:** Disposiciones de carácter general aplicables a las ITF (CNBV); Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** CUITF art. 12; art. 14; art. 30; art. 15, 15 Bis y 15 Bis 1 (criterios/registros especiales). LRITF art. 48, primer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Llevar la contabilidad conforme a los Criterios de Contabilidad para IFPE (Anexo 7: series A, B, C, D, sustituidos parcialmente por la resolución DOF 09-09-2025, vigente desde 01-01-2026); estados financieros básicos en miles de pesos.
- **Aplica a:** Legal, Operación, BE
- **Verificación FE:** N/A
- **Verificación BE:** El catálogo de cuentas contables y las interfaces ledger → contabilidad deben mapearse al Catálogo Mínimo R01 A-0111 vigente; montos con precisión decimal (no float).
- **Evidencia para auditoría:** Mapeo ledger ↔ catálogo mínimo; balanza de comprobación conciliada con el ledger operativo.

### REG-FIN-36 · Publicación de estados financieros en la página de Internet con leyendas obligatorias
- **Norma:** Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** CUITF art. 32, fr. I–IV; art. 33, primer y segundo párrafos; art. 34; art. 35; art. 36, primer párrafo y fr. I–IV; art. 37; art. 39, segundo y tercer párrafos; art. 41; art. 42 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Difundir en su página de Internet: (a) estados financieros anuales dictaminados con notas e informe del auditor externo, informe anual del director general/administrador único, integración del consejo (en su caso) y compensaciones de directivos, dentro de 90 días naturales tras el cierre; (b) estados financieros trimestrales (marzo, junio, septiembre) con notas mínimas del art. 37 dentro del mes siguiente. Mantener publicada la información trimestral al menos 5 trimestres y la anual 3 años. Los estados deben llevar al calce las constancias literales, el sitio de Internet de la IFPE, la liga directa a la información financiera y el sitio de la CNBV. Correcciones ordenadas por CNBV: republicar en 5 días hábiles indicando cambios.
- **Texto literal:** Art. 32, fr. I: "El presente estado de situación financiera se formuló de conformidad con los criterios de contabilidad para las instituciones de fondos de pago electrónico, emitidos por la Comisión Nacional Bancaria y de Valores, con fundamento en lo dispuesto por los artículos 48 y 49 de la Ley para Regular las Instituciones de Tecnología Financiera, de observancia general y obligatoria, aplicados de manera consistente, encontrándose reflejadas las operaciones efectuadas por la institución de fondos de pago electrónico hasta la fecha arriba mencionada, las cuales se realizaron y valuaron con apego a sanas prácticas y a las disposiciones legales y administrativas aplicables. El presente estado de situación financiera fue aprobado por el administrador único o, en su caso, el consejo de administración o el director general, según corresponda, bajo la responsabilidad de los directivos que lo suscriben." · Art. 32, fr. II: "El presente estado de resultado integral se formuló de conformidad con los criterios de contabilidad para las instituciones de fondos de pago electrónico, emitidos por la Comisión Nacional Bancaria y de Valores, con fundamento en lo dispuesto por los artículos 48 y 49 de la Ley para Regular las Instituciones de Tecnología Financiera, de observancia general y obligatoria, aplicados de manera consistente, encontrándose reflejados todos los ingresos y egresos derivados de las operaciones efectuadas por la institución de fondos de pago electrónico durante el período arriba mencionado, las cuales se realizaron y valuaron con apego a sanas prácticas y a las disposiciones legales y administrativas aplicables. El presente estado de resultado integral fue aprobado por el administrador único o, en su caso, el consejo de administración o el director general, según corresponda, bajo la responsabilidad de los directivos que lo suscriben." · Art. 32, fr. III: "El presente estado de cambios en el capital contable se formuló de conformidad con los criterios de contabilidad para las instituciones de fondos de pago electrónico, emitidos por la Comisión Nacional Bancaria y de Valores, con fundamento en lo dispuesto por los artículos 48 y 49 de la Ley para Regular las Instituciones de Tecnología Financiera, de observancia general y obligatoria, aplicados de manera consistente, encontrándose reflejados todos los movimientos en las cuentas de capital contable derivados de las operaciones efectuadas por la institución de fondos de pago electrónico durante el período arriba mencionado, las cuales se realizaron y valuaron con apego a sanas prácticas y a las disposiciones legales y administrativas aplicables. El presente estado de cambios en el capital contable fue aprobado por el administrador único o, en su caso, el consejo de administración o el director general, según corresponda, bajo la responsabilidad de los directivos que lo suscriben." · Art. 32, fr. IV: "El presente estado de flujos de efectivo se formuló de conformidad con los criterios de contabilidad para las instituciones de fondos de pago electrónico, emitidos por la Comisión Nacional Bancaria y de Valores, con fundamento en lo dispuesto por los artículos 48 y 49 de la Ley para Regular las Instituciones de Tecnología Financiera, de observancia general y obligatoria, aplicados de manera consistente, encontrándose reflejadas las entradas de efectivo y salidas de efectivo derivadas de las operaciones efectuadas por la institución de fondos de pago electrónico durante el período arriba mencionado, las cuales se realizaron y valuaron con apego a sanas prácticas y a las disposiciones legales y administrativas aplicables. El presente estado de flujos de efectivo fue aprobado por el administrador único o, en su caso, el consejo de administración o el director general, según corresponda, bajo la responsabilidad de los directivos que lo suscriben." · Art. 33: "Las notas aclaratorias que se acompañan, forman parte integrante de este estado financiero" · Art. 33, segundo párrafo (sitio de la CNBV a citar): "https://www.gob.mx/cnbv" · Art. 36, fr. I (al calce del informe anual): "El que suscribe manifiesto, bajo protesta de decir verdad que, en el ámbito de mis funciones, preparé la información relativa a la [institución de financiamiento colectivo / institución de fondos de pago electrónico] contenida en el presente informe anual la cual, a mi leal saber y entender, refleja razonablemente su situación financiera, sus resultados de operación, sus cambios en el capital contable y sus flujos de efectivo."
- **Aplica a:** FE, BE, Contenido/Marca, Operación
- **Verificación FE:** Sitio público con sección de información financiera: documentos anuales (EEFF dictaminados, notas, informe del auditor, informe anual, consejo, compensaciones) y trimestrales; enlace directo estable (URL que se cita al calce); sin borrar documentos antes de 5 trimestres (trimestrales) / 3 años (anuales); estados no dictaminados marcados como tales en notas.
- **Verificación BE:** Flujo de carga → aprobación → publicación con fecha de publicación registrada; validación de fecha límite (90 días naturales anual; mes siguiente trimestral); política de retención que impida despublicar antes de plazo; versionado para republicación por corrección CNBV con nota de cambios.
- **Evidencia para auditoría:** Bitácora de publicaciones con fechas; capturas/archivos históricos; PDFs con constancias al calce.

### REG-FIN-37 · Auditoría externa de estados financieros
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las entidades y emisoras supervisadas por la CNBV que contraten servicios de auditoría externa de estados financieros básicos (CNBV)
- **Artículo:** LRITF arts. 49, 51 y 52; CUAE art. 1, segundo párrafo, fr. XI; art. 36, fr. I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20entidades%20y%20emisoras%20supervisadas%20por%20la%20Comisi%C3%B3n%20Nacional%20Bancaria%20y%20de%20Valores%20que%20contraten%20servicios%20de%20auditor%C3%ADa%20externa%20de%20estados%20financieros%20b%C3%A1sicos.pdf
- **Obligación:** Estados financieros anuales dictaminados por auditor externo independiente designado por el órgano de administración y que cumpla la CUAE (aplicable a ITF); presentar a la CNBV el informe de auditoría con EEFF dictaminados dentro de los 90 días naturales siguientes al cierre del ejercicio.
- **Aplica a:** Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Contrato y declaración de independencia del auditor; acuse de entrega a CNBV.

### REG-FIN-38 · Capital mínimo suscrito y pagado
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF art. 36, fr. IV; art. 69, fr. I. CUITF art. 6, segundo y tercer párrafos; art. 7, segundo a cuarto párrafos; art. 8 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** IFPE solo en moneda nacional: capital mínimo equivalente a 500,000 UDIs; con activos virtuales, moneda extranjera, cámara de compensación en redes de medios de disposición, derivados sobre activos virtuales o valores de deuda inscritos en el RNV: 700,000 UDIs. Debe estar suscrito y pagado a más tardar el último día hábil del año, con la UDI al 31 de diciembre del año anterior. No mantenerlo es causal de revocación.
- **Aplica a:** Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Estados financieros y actas de aumento de capital; cálculo anual en UDIs.

### REG-FIN-39 · Capital neto (índice de capitalización)
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 55, primer y segundo párrafos (fr. I–III) y quinto párrafo; art. 103, fr. VII, inciso b); art. 105, conductas graves fr. IX — **Estado:** ⚠️ por validar (artículo de ley verificado; no se localizaron disposiciones CNBV vigentes que fijen el cálculo del capital neto para IFPE: la CUITF compilada al 06-07-2026 no las contiene, aunque su art. 37, fr. XIII exige revelar el "Índice de capitalización")
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Mantener un capital neto, expresado como índice frente al riesgo operacional y otros, no inferior a la suma de requerimientos por riesgo que fije la CNBV; para IFPE puede referirse al saldo promedio de FPE emitidos, número y monto de transmisiones y de ingresos de recursos.
- **Aplica a:** Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** N/A (si se emiten reglas, el ledger deberá proveer saldo promedio de FPE y número/monto de transmisiones e ingresos por periodo).
- **Evidencia para auditoría:** Cálculo del índice de capitalización revelado en EEFF trimestrales.

### REG-FIN-40 · Gobierno corporativo: consejo, consejeros independientes, director general y comité de auditoría
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF arts. 59, 60, 61, 62 y 63; CUITF art. 3, fr. I y V; art. 36, fr. II–IV — **Estado:** ⚠️ por validar (artículos de ley y CUITF verificados; no se localizaron las disposiciones CNBV que determinen qué ITF deben tener consejo de administración, director general y comité de auditoría, arts. 59 y 63)
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Cuando aplique consejo: máximo 9 consejeros propietarios con al menos 20 % independientes (suplentes de independientes también independientes); impedimentos para ser consejero (art. 60) y criterios de independencia (art. 61); la CNBV puede remover, suspender o inhabilitar administradores y auditores (art. 62). Administrador/consejeros y director general deben cumplir Anexos 1 y 2 de la CUITF; revelar integración del consejo y compensaciones en la página de Internet (CUITF art. 36).
- **Aplica a:** Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Actas de asamblea y consejo; expedientes de consejeros (Anexos 1 y 2); análisis de independencia.

### REG-FIN-41 · Control interno, administración de riesgos y conflictos de interés
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF art. 48, primer párrafo; art. 39, fr. V, VII y VIII; art. 68, fr. III. CUITF art. 3, fr. V — **Estado:** ⚠️ por validar (artículos verificados; no se localizaron disposiciones CNBV específicas para IFPE en materia de controles internos, administración de riesgos, segregación de funciones y conflictos de interés distintas de los manuales exigidos en la solicitud de autorización; las Disposiciones conjuntas IFPE art. 40 aluden a un "administrador integral de riesgos" conforme a disposiciones CNBV no localizadas)
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Contar con manuales de operación, control interno y administración de riesgos, segregación de funciones, políticas de solución de conflictos de interés y procesos de identificación de clientes; realizar actividades con conflicto de interés en perjuicio de clientes es causal de suspensión.
- **Aplica a:** Legal, Operación, BE, FE
- **Verificación FE:** Portal PM y backoffice: segregación de funciones en flujos sensibles (alta de beneficiarios, límites, liberación de pagos) mediante maker-checker; un mismo usuario no puede capturar y autorizar.
- **Verificación BE:** Enforcement en servidor de maker-checker (usuario autorizador ≠ capturista; roles incompatibles); cambios de parámetros de riesgo (límites, comisiones) con doble aprobación y bitácora.
- **Evidencia para auditoría:** Manuales aprobados; matriz de segregación de funciones; bitácoras de aprobación.

### REG-FIN-42 · Cambios en la tenencia accionaria
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general aplicables a las ITF (CNBV)
- **Artículo:** LRITF arts. 41 y 42; art. 103, fr. VII, inciso a). CUITF arts. 4 y 5 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** Adquirir o recibir en garantía ≥ 10 % del capital (o > 5 % por más de 1,500,000 UDIs) o el Control requiere autorización previa CNBV; < 10 % requiere aviso. La IFPE no debe inscribir transmisiones contrarias y debe informar a la CNBV dentro de 5 días hábiles.
- **Aplica a:** Legal
- **Verificación FE:** N/A
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Libro de registro de acciones; autorizaciones/avisos CNBV.

### REG-FIN-43 · Inicio de operaciones y continuidad de la autorización
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión)
- **Artículo:** art. 40, fr. I–IV; art. 69, fr. II, V y VI; art. 103, fr. VI — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf
- **Obligación:** Acreditar a la CNBV, con al menos 30 días hábiles de anticipación al inicio de operaciones, constitución, capital mínimo pagado, idoneidad de consejeros y directivos, e Infraestructura Tecnológica, controles, políticas y manuales (iniciar sin acreditarlo: multa 20,000–100,000 UMA). Son causales de revocación no iniciar operaciones en 6 meses, suspenderlas más de un año o no realizar las actividades autorizadas. Aplica también al lanzar un producto que requiera nueva autorización (REG-FIN-02).
- **Aplica a:** Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Acuse de acreditación ante CNBV; actas de visita de inspección previa.

### REG-FIN-44 · Interfaces de programación (APIs) estandarizadas — finanzas abiertas
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); Disposiciones de carácter general relativas a las interfaces de programación de aplicaciones informáticas estandarizadas a que hace referencia la LRITF (CNBV)
- **Artículo:** LRITF art. 76, primer párrafo, fr. I–III y párrafos siguientes; art. 77; art. 103, fr. X, XI y XIII. DCG APIs art. 1, fr. III y VIII; art. 3, segundo párrafo; art. 8 — **Estado:** ⚠️ por validar (textos verificados; las DCG APIs vigentes solo desarrollan datos abiertos con diccionarios de cajeros automáticos —Anexos 2 y 3—; no se localizó regulación CNBV para datos agregados o transaccionales, ni confirmación de qué datos abiertos debe exponer una IFPE sin cajeros)
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LRITF.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5594445
- **Obligación:** Las ITF están obligadas a establecer APIs estandarizadas para compartir datos financieros abiertos, agregados y transaccionales (estos últimos solo con autorización expresa del cliente y para los fines autorizados; interrumpir acceso al retirarse el consentimiento, notificando a la autoridad en ≤ 2 horas). Las contraprestaciones requieren autorización/registro; no pueden ser diferenciadas. Los Proveedores de Datos deben publicar en español en su página o app el proceso de acceso y las contraprestaciones. Seguridad de APIs: dominio SEG.
- **Aplica a:** BE, FE, Legal
- **Verificación FE:** Si se exponen APIs de datos abiertos: página pública en español con el proceso de acceso y contraprestaciones.
- **Verificación BE:** Si existen APIs de terceros con datos transaccionales: registro de consentimiento expreso por finalidad, revocación que corte el acceso de inmediato y notificación a la autoridad en ≤ 2 horas; uso de datos limitado a la finalidad autorizada.
- **Evidencia para auditoría:** Inventario de APIs expuestas; registros de consentimiento y revocación; registro de contraprestaciones ante CNBV.
