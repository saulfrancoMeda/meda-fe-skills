# BMX — Banco de México (IFPE, SPEI, ciberseguridad)

> Investigación al 2026-12-07. Textos leídos directamente de los PDF oficiales publicados por Banxico (textos compilados cuando existen). Alcance: IFPE que opera en SPEI **como Participante Indirecto** a través de un Participante directo, con app móvil (personas físicas) y plataforma web (personas morales).
>
> **Regla puente clave:** casi todas las obligaciones de las Reglas del SPEI están redactadas para el "Participante". Al Participante Indirecto le llegan por la Regla 9a. Bis 4., último párrafo (el Participante debe verificar que el Indirecto cumpla "los mismos requisitos técnicos, protocolos, procedimientos, formularios, formatos, términos, condiciones, plazos, horarios..." y haga con sus Clientes Indirectos "las mismas acciones" que el Participante con sus Clientes), por la 7a. Ter. (mismos tiempos de punta a punta) y por el contenido mínimo obligatorio del Contrato de Servicios de Participación Indirecta (9a. Bis 4.). Por eso cada requisito indica la regla original y, cuando aplica, la regla puente.
>
> **Limitación estructural:** el *Manual de Operación del SPEI* (Apéndices AN, Y, E, M, N, P, AD, AR, AS; secciones 5, 6, 8 y 9) es confidencial (Regla 100a.) y no está publicado. Todo detalle que dependa de él se marca ⚠️.

## Fuentes
| Norma | Emisor | Publicación DOF | Última reforma considerada | URL oficial |
|---|---|---|---|---|
| Circular 14/2017 — Reglas del Sistema de Pagos Electrónicos Interbancarios (SPEI), **texto compilado** | Banco de México | 04-jul-2017 | Circular 9/2026 (DOF 17-jun-2026). Incluye 5/2018, 11/2018, 18/2018, 3/2019, 8/2019, 1/2022, 15/2022, 16/2022, 12/2023, 2/2025 y 9/2026 | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf (página: https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/sistema-pagos-spei-disposicio.html) |
| Circular 9/2026 — Modificaciones a la Circular 14/2017 (homologación de la experiencia de usuario en transferencias por dispositivos móviles) | Banco de México | 17-jun-2026 | Vigor: día hábil bancario siguiente a su publicación; **plazo de cumplimiento para Participantes e Indirectos: 14-dic-2026** (Transitoria Segunda) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7B7D40F0A1-70F8-74D8-8F82-D96401557147%7D.pdf · https://dof.gob.mx/nota_detalle_popup.php?codigo=5790862 |
| Guías para la homologación de la experiencia de usuario en transferencias electrónicas de fondos a través de dispositivos móviles, v1.1 | Banco de México | No se publican en DOF (las publica el Administrador en su sitio, Regla 7a., último párrafo) | v1.1 publicada 28-ago-2026 (sustituye v1.0 de 16-jun-2026) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BFBF220A3-C5B8-268A-C57B-A00CD109BA63%7D.pdf |
| Circular 12/2018 — Disposiciones de carácter general aplicables a las operaciones de las IFPE | Banco de México | 10-sep-2018 | Sin reformas: la página oficial solo publica el texto original (consultada 07-dic-2026) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf (página: https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/operaciones-fondos-pago-banco.html) |
| Circular 36/2010 — Disposiciones en materia de registro de comisiones, **texto compilado** (sujetos: IC, IFC, **IFPE**, Sofomes reguladas) | Banco de México | 24-nov-2010 | Circular 20/2023 (DOF 22-dic-2023); incluye 8/2021 (DOF 22-nov-2021) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-36-2010/%7B26C55DE6-CC3A-3368-34FC-1A6C50B11130%7D.pdf |
| Circular 4/2019 — Operaciones de IC e ITF con activos virtuales, **texto compilado** | Banco de México | 08-mar-2019 | Circular 37/2020 (DOF 30-sep-2020) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-4-2019/%7BACDFD34F-1226-1893-52EE-D87A28645384%7D.pdf |
| Circular 22/2010 — Prohibiciones y límites al cobro de comisiones (consultada; **no aplica a IFPE**: sujetos IC y Sofomes reguladas) | Banco de México | 26-jul-2010 | Circular 24/2020 (DOF 05-jun-2020) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-22-2010/prohibiciones-limites-comisio.html |
| Circular 3/2025 y Circular 13/2026 "Seguridad Informática" (consultadas; **no aplican a IFPE**: dirigidas a instituciones de crédito, operaciones de caja SIBUC/AUDI/SAM) | Banco de México | 13/2026: 13-nov-2026 | 13/2026 (vigor 01-ene-2027) | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-3-2025/%7B9B93B34B-AFC9-8EEA-B3E2-343C09201CD2%7D.pdf |
| Disposiciones aplicables a las IFPE (arts. 48, 54 y 56 Ley Fintech) — Reglas conjuntas Banxico-CNBV (solo referencia cruzada; contenido lo cubre el investigador CNBV/seguridad) | Banco de México y CNBV | 28-ene-2021 | No revisada aquí | https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/reglas-conjuntas-instituciones-de-fondos-de-pago-e/pagina-reglas-conjuntas-ins.html |
| Página "Seguridad de la información" (marco de ciberseguridad referido por Banxico: Reglas SPEI, Bases de coordinación 2018, principios CESF) | Banco de México | N/A | Consultada 07-dic-2026 | https://www.banxico.org.mx/sistema-financiero/seguridad-informacion-banco.html |

## Requisitos

---
### Bloque A — Participación indirecta en SPEI

### REG-BMX-01 · Equivalencia de obligaciones del Participante Indirecto
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 4., último párrafo; Regla 7a. Ter., último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El Participante Indirecto debe cumplir los mismos requisitos técnicos, formatos, plazos y horarios que el Participante directo, y hacer con sus Clientes Indirectos las mismas acciones que el Participante hace con sus Clientes; el proceso completo (de la instrucción del cliente hasta el abono) debe ocurrir dentro de los mismos tiempos que fijan las Reglas.
- **Texto literal:** "...cumplan, en todo momento, con los mismos requisitos técnicos, protocolos, procedimientos, formularios, formatos, términos, condiciones, plazos, horarios y demás aspectos y características de las operaciones respectivas a los que el propio Participante está sujeto [...] así como llevar a cabo con sus Clientes Indirectos las mismas acciones que los Participantes deben llevar a cabo con sus Clientes conforme a estas Reglas, y no podrán exentarlos de ello."
- **Aplica a:** FE, BE, Mobile, Legal, Operación
- **Verificación FE:** Tratar todos los requisitos REG-BMX-12 a REG-BMX-54 como aplicables a la app y al portal; no aceptar "lo hace el participante directo" como excusa para omitir avisos, campos o leyendas al cliente final.
- **Verificación BE:** Medir latencia de punta a punta (instrucción del cliente → solicitud al directo → orden → aviso de liquidación → abono/aviso al cliente) y comprobar que el tramo propio no consume el presupuesto de tiempo del Participante (p. ej., 30 s de 17a.). Buscar colas, reintentos o batch que rompan los plazos.
- **Evidencia para auditoría:** Contrato de Servicios de Participación Indirecta con la cláusula de equivalencia; matriz requisito→control; métricas de latencia por tramo.

### REG-BMX-02 · Canal seguro, credenciales y trazabilidad hacia el Participante directo
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 4., fr. V y XI Bis; 9a. Bis 3., fr. II, incisos b), c) y e) — **Estado:** ✅ verificado en texto oficial (los "lineamientos mínimos de seguridad de la información" del Apéndice AN del Manual: ⚠️ por validar, Manual no público)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El Indirecto debe usar usuarios y contraseñas para enviar Órdenes de Transferencia al directo; la comunicación con el directo debe estar cifrada en todo momento; debe ser posible detectar alteraciones de la información que viaja del cliente al directo y asegurar trazabilidad de cada transferencia durante todo el proceso.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Integración con el participante directo (p. ej., cliente HTTP/SDK): TLS obligatorio y validado (sin `verify=false`/`rejectUnauthorized:false`), credenciales en bóveda de secretos (no en código/.env versionado), firma o MAC del payload si el directo lo soporta, `correlationId`/clave de rastreo propagada en logs de cada tramo, y almacenamiento del request/response firmado con hash.
- **Evidencia para auditoría:** Diagrama de conexión; configuración TLS; inventario de credenciales y rotación; muestra de trazas de punta a punta por clave de rastreo.

### REG-BMX-03 · Instrucciones de transferencia del Cliente Indirecto (campos, automatización, 2 factores, tiempos)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 10., primer párrafo y fr. I a V, y párrafos finales (modificada por Circulares 2/2025 y 9/2026) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Cada instrucción del Cliente Indirecto debe: (I) capturarse en formularios con identificador de cuenta beneficiaria (CLABE, tarjeta o 10 dígitos de celular, a elección del cliente), monto y **nombre del beneficiario** (obligatorios), y cumplir las Guías UX si es móvil; (II) permitir Concepto del Pago y Referencia Numérica opcionales; (III) procesarse sin pasos manuales (salvo contingencia); (IV) validarse con **al menos dos factores de autenticación independientes, guardando evidencia de dichos factores**; (V) procesarse en tiempos no mayores a los de un Participante. Las Solicitudes deben llevar RFC o CURP del Cliente Emisor Indirecto. El estado se notifica en el mismo plazo que 13a. (10 s) y, si se acepta, se entrega al cliente la Clave de Rastreo.
- **Texto literal:** "...se deberán establecer elementos de validación automática acerca de la identidad del Cliente Indirecto en los que, cuando menos, se requieran dos factores de autenticación independientes y se guarde evidencia sobre la información de dichos factores."
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Formulario de envío (web PM y app): campos obligatorios `cuentaBeneficiario` (selector de tipo CLABE/tarjeta/celular), `monto`, `nombreBeneficiario` con validación antes de enviar; campos opcionales `concepto`, `referenciaNumerica`; flujo de 2 factores (p. ej., contraseña de sesión + OTP/NIP/biometría) ligado a la operación concreta; mostrar estado y Clave de Rastreo al terminar.
- **Verificación BE:** Endpoint de envío rechaza la solicitud si falta cualquiera de los tres campos obligatorios o si no hay evidencia de 2 factores verificados **para esa solicitud** (no solo para la sesión); persiste qué factores se usaron, resultado y timestamp; incluye RFC/CURP del ordenante en el mensaje al directo; no existe ruta de aprobación manual fuera de contingencia.
- **Evidencia para auditoría:** Muestras de solicitudes con evidencia de dos factores enlazada por ID; especificación del formulario; pruebas de rechazo por campos faltantes.

### REG-BMX-04 · Integridad de la instrucción: sin modificaciones ni envíos sin instrucción del cliente
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 12a., último párrafo; Regla 16a., fr. II, segundo enunciado; Regla 9a. Bis., fr. IV, inciso d) (CoDi) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El Indirecto no puede modificar la información que el Cliente Indirecto capturó en su instrucción al generar la Solicitud de Envío al directo, ni presentar Solicitudes a nombre de un Cliente Indirecto sin instrucción de este.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A (salvo que el FE no reescriba datos después de la confirmación del cliente).
- **Verificación BE:** Comparar el payload confirmado por el cliente con el enviado al directo (hash de la instrucción confirmada vs. hash del mensaje saliente); no existen procesos internos, backoffice o scripts que creen solicitudes a nombre de clientes; maker-checker solo aprueba, no altera beneficiario/monto.
- **Evidencia para auditoría:** Bitácora con hash de instrucción y hash del mensaje enviado; ausencia de endpoints administrativos de alta de transferencias por cuenta de clientes.

### REG-BMX-05 · Identificación del ordenante en la orden y validación de nombre por el directo
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 72a., fr. I, segundo párrafo; 9a. Bis 6., fr. II, segundo párrafo; 7a. Ter., fr. III; 9a. Bis 4., fr. XII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Recabar nombre/denominación y CURP o RFC (con homoclave para personas morales) de cada Cliente Indirecto e incluirlos en las solicitudes; proporcionar al directo la lista de Clientes Indirectos e información de identificación necesaria, pues el directo valida el nombre del Cliente Emisor Indirecto contra esa lista antes de enviar la orden; el contrato con el cliente final debe autorizar compartir esa información.
- **Aplica a:** BE, Legal, Operación
- **Verificación FE:** Onboarding (app y PM) captura y valida formato de CURP/RFC (RFC con homoclave para PM).
- **Verificación BE:** Esquema de cliente con `curp`/`rfc` no nulos para cuentas que operan SPEI; el mensaje de envío incluye nombre exacto y CURP/RFC tal como están en la lista compartida; proceso de sincronización de lista de clientes con el directo; manejo de rechazo por discrepancia de nombre.
- **Evidencia para auditoría:** Muestra de órdenes con RFC/CURP; contrato con cláusula de autorización; registro de sincronizaciones con el directo.

### REG-BMX-06 · Expedientes de Clientes Indirectos
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 6., fr. I y II y párrafos siguientes; Regla 72a., fr. I Ter — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Obtener de los Clientes Indirectos al menos los datos que se exigen para cuentas bancarias de nivel 2 (o más si la regulación PLD lo exige), además de contacto y domicilio; actualizar expedientes en periodos no mayores a 5 años y conservarlos al menos 5 años después de terminado el contrato; no abrir cuentas anónimas.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** Formularios de onboarding con captura de contacto y domicilio.
- **Verificación BE:** Campos `ultimaActualizacionExpediente` y job que marque expedientes con más de 5 años; política de retención ≥ 5 años post-baja (no borrado físico en bajas de cuenta).
- **Evidencia para auditoría:** Reporte de antigüedad de expedientes; política de retención; muestra de expedientes completos.

### REG-BMX-07 · Información periódica al Participante directo (métricas mensuales)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 7., fr. IV, V y VII y último párrafo; 9a. Bis 4., fr. XVI — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El directo debe pedir cada mes al Indirecto, y reportar a Banxico, entre otros: número de Clientes Indirectos; solicitudes no procesadas por fallas de seguridad, infraestructura incorrecta o saldo insuficiente; solicitudes e instrucciones presuntamente fraudulentas; instrucciones intra devueltas, enviadas y recibidas; saldo promedio y máximo; cuentas activas, inactivas y bloqueadas; CLABE no asignadas; información para vigilar los umbrales de 9a. Bis 9.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Existencia de un reporte (consulta/ETL) reproducible con esas métricas por mes; estados de solicitud distinguen causa de rechazo (seguridad, infraestructura, saldo) y marca de presunto fraude; estados de cuenta activo/inactivo/bloqueado; inventario de CLABE asignadas y no asignadas.
- **Evidencia para auditoría:** Reportes mensuales enviados al directo y la consulta que los genera.

### REG-BMX-08 · Umbrales que obligan al Indirecto a ser Participante directo
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 9., fr. I a III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Si el Indirecto supera cualquiera de estos umbrales y no pide su admisión como Participante en 9 meses (u obtiene autorización en los 6 meses siguientes), el directo debe terminar el contrato o limitar la operación por debajo del umbral.
- **Texto literal:** (I) "más de quinientas mil Cuentas de Clientes Indirectos" con saldo positivo o al menos una transferencia en 12 meses; (II) "tres millones o más de transferencias de fondos" en 12 meses; (III) monto agregado "superior al equivalente a cuatro mil quinientas millones de UDIS" en 12 meses (incluidas transferencias entre cuentas del propio Indirecto).
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Métrica móvil de 12 meses (cuentas activas, número y monto de transferencias SPEI + intra) con alertas tempranas; conversión UDI según el valor del último día del mes anterior al inicio del periodo.
- **Evidencia para auditoría:** Tablero mensual de umbrales y notificaciones al directo.

### REG-BMX-09 · Amenazas, contingencias e incidentes en la conexión
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 4., fr. XXIII y XXIV; Regla 46a., párrafos primero a cuarto; 9a. Bis 7., fr. V; 58a., fr. I, ap. B, inciso g) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El Indirecto debe avisar al directo si identifica una amenaza en la conexión. El directo debe avisar a Banxico eventos de más de 30 minutos (por teléfono y luego por escrito firmado en ≤ 60 min, con fecha y hora de inicio, duración, procesos, sistemas y canales afectados) y amenazas inminentes (código malicioso, ataques, posibles fraudes) de inmediato; también avisa a sus Indirectos en ≤ 60 min. Cada año el directo reporta los incidentes de seguridad materializados en la conexión con el Indirecto. Deben existir esquemas de contingencia y medidas para atender incidentes en Canales Electrónicos.
- **Aplica a:** BE, Operación
- **Verificación FE:** Mensaje de indisponibilidad para clientes (ver REG-BMX-37).
- **Verificación BE:** Alertamiento que detecte caída o degradación de la integración con el directo y abra incidente con timestamp de inicio; runbook con canal y contacto del directo; registro de incidentes con campos de fecha y hora de inicio, fin, duración, sistemas y canales afectados (sirve para el reporte anual del directo).
- **Evidencia para auditoría:** Registro de incidentes; evidencias de notificación al directo; procedimiento de atención de incidentes.

### REG-BMX-10 · Terminación del servicio: aviso a Clientes Indirectos
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 4., fr. XIV, último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Si el directo da aviso de terminación anticipada, el Indirecto debe notificar a **todos** sus Clientes Indirectos el aviso y la fecha de terminación a más tardar el día hábil bancario siguiente.
- **Aplica a:** BE, Operación, Contenido/Marca
- **Verificación FE:** Capacidad de mostrar banner o aviso en app y portal.
- **Verificación BE:** Capacidad de notificación masiva (correo, push o in-app) a toda la base con registro de entrega.
- **Evidencia para auditoría:** Procedimiento y plantilla; prueba de envío masivo.

### REG-BMX-11 · Uso de marcas y prohibición de prestar SPEI a terceros vía cuentas de clientes
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis 1., párrafos segundo y tercero — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El Indirecto solo puede ofrecer servicios SPEI bajo marcas o nombres comerciales de los que sea titular o licenciatario. No debe procesar transferencias de clientes que, a su vez, presten a terceros servicios de envío y recepción de fondos (salvo remesas en los términos de 16a. Bis).
- **Aplica a:** Contenido/Marca, Legal, Operación, BE
- **Verificación FE:** Marcas y nombres comerciales visibles en app y web coinciden con los registrados o licenciados.
- **Verificación BE:** Reglas de monitoreo que detecten cuentas PM con patrón de "agregador" (muchos ordenantes o beneficiarios distintos que dispersan a terceros); bandera de giro en el expediente.
- **Evidencia para auditoría:** Títulos de marca o licencias; reglas de monitoreo y casos atendidos.

---
### Bloque B — Seguridad en Canales Electrónicos y protección al Cliente Emisor

### REG-BMX-12 · Controles de seguridad de Canales Electrónicos
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. I, ap. B, incisos a), b), c), f) y g); aplicable al Indirecto por 9a. Bis 4., fr. VIII, inciso a) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Procesos documentados para: separación de roles entre desarrollo y operación de los canales; gestión de vulnerabilidades por cambios, actualizaciones o errores; desarrollo formal con control de versiones; herramientas antimalware en los canales con actualización periódica; atención de incidentes de seguridad en los canales.
- **Aplica a:** FE, BE, Mobile, Operación
- **Verificación FE:** Escaneo de dependencias (SCA) en CI; versionado y etiquetado de releases; ningún despliegue manual a producción desde equipos de desarrollo.
- **Verificación BE:** Pipeline con SAST/SCA; permisos de despliegue a producción separados de los de desarrollo (no hay devs con acceso de escritura a prod); historial de versiones trazable; antimalware en hosts o imágenes; proceso de gestión de CVE con SLA.
- **Evidencia para auditoría:** Matriz de roles y permisos; reportes de escaneo; historial de despliegues; procedimiento de incidentes.

### REG-BMX-13 · Bitácoras generales de operación en Canales Electrónicos (≥ 1 año) y control de acceso
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. I, ap. B, incisos d) y e) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Resguardar bitácoras detalladas de la operación de los Clientes Emisores en los Canales Electrónicos, **incluyendo incidencias**, por al menos un año, con controles de acceso a dichas bitácoras.
- **Texto literal:** "Las bitácoras deben ser resguardadas por un periodo de al menos un año."
- **Aplica a:** FE, BE, Mobile, Operación
- **Verificación FE:** Los errores relevantes del cliente (fallas de autenticación, rechazos, timeouts) se reportan al backend y no solo a la consola.
- **Verificación BE:** Retención ≥ 365 días en el almacén de logs (revisar políticas de retención de CloudWatch, ELK, S3 lifecycle, tablas de auditoría); logs de auditoría inmutables o append-only; RBAC sobre el acceso a bitácoras y registro de quién las consulta.
- **Evidencia para auditoría:** Configuración de retención; política de acceso; muestra de bitácoras de hace más de 11 meses.

### REG-BMX-14 · "Requisito 11" — Huella digital de cada Solicitud de Envío
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso c) — **Estado:** ✅ contenido verificado en texto oficial · ⚠️ por validar: (1) la etiqueta "Requisito 11" no aparece en las Reglas; probablemente es la numeración del formato de evaluación del Manual (Apéndices N/AN), que no es público; (2) el método de cálculo está en el Apéndice Y del Manual (confidencial, 100a.)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Generar, para cada Solicitud de Envío, una huella digital que compruebe su autenticidad conforme al Apéndice Y del Manual; esa huella forma parte obligatoria de la bitácora de REG-BMX-15.
- **Texto literal:** "Generar una huella digital que compruebe la autenticidad de cada Solicitud de Envío de sus Clientes Emisores, de acuerdo al Apéndice Y del Manual."
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** El cliente no calcula la huella por su cuenta (no es confiable); como mucho aporta datos de dispositivo o sesión que el backend firma. Verificar que la confirmación del cliente y la validación del segundo factor quedan ligadas a la misma solicitud (mismo ID o nonce).
- **Verificación BE:** Existe función server-side que calcula la huella (p. ej., HMAC o firma sobre campos canónicos: ordenante, beneficiario, monto, timestamp, ID de sesión, ID de factor) con llave en HSM o KMS, se persiste junto a la solicitud y se puede re-verificar. Contrastar campos y algoritmo contra el Apéndice Y que tenga Cumplimiento.
- **Evidencia para auditoría:** Especificación de la huella alineada al Apéndice Y; muestra de solicitudes con huella y su re-verificación exitosa; gestión de llaves.

### REG-BMX-15 · "Requisito 12" — Bitácoras detalladas de Órdenes de Transferencia y Solicitudes de Envío
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso d), numerales 1 a 6 (en relación con 58a., fr. I, ap. B, inciso d) y Regla 83a.) — **Estado:** ✅ contenido verificado en texto oficial · ⚠️ por validar: la etiqueta "Requisito 12" no aparece en las Reglas (misma causa que REG-BMX-14)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Además de la bitácora general (REG-BMX-13), contar con bitácoras detalladas de **toda** la actividad de Órdenes de Transferencia y Solicitudes de Envío instruidas por el cliente en los Canales Electrónicos, con al menos los 6 datos literales.
- **Texto literal:** "1. Canal Electrónico utilizado; 2. Fecha y hora de acceso y finalización de la sesión en el Canal Electrónico; 3. Elementos de verificación de identidad utilizados por los Clientes; 4. Fecha y hora de presentación de las Solicitudes de Envío; 5. Para el caso de Órdenes de Transferencia Aceptadas por SPEI, la información referida en la 83a. de estas Reglas; 6. La generada conforme al inciso c) del presente literal [huella digital]".
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** El cliente envía en cada request un identificador de canal (`channel`: web-PM, app-iOS, app-Android) y un ID de sesión; el logout llama a un endpoint del backend (no solo purga el estado local) para registrar el fin de sesión; los timeouts por inactividad también se registran en el servidor.
- **Verificación BE:** Tabla o evento de auditoría por solicitud con: `canal`, `sessionId` + `sessionStart`/`sessionEnd` (incluido el fin por timeout o expiración), factores usados (`authFactors[]` con tipo, resultado y timestamp), `submittedAt` en reloj de servidor sincronizado (NTP), datos 83a. de la orden aceptada (participante receptor, fecha y hora de liquidación con segundos, monto, cuenta beneficiaria, nombre beneficiario, clave de rastreo, referencia, concepto) y la huella (REG-BMX-14). Retención ≥ 1 año (por remisión a I.B d). Cubre transferencias individuales, masivas (layout) y aprobaciones maker-checker.
- **Evidencia para auditoría:** Diccionario de datos de la bitácora mapeado a los 6 numerales; extracción de muestra por clave de rastreo que reconstruya la sesión completa; prueba de retención.

### REG-BMX-16 · Revisión anual de bitácoras y escalamiento de eventos inusuales
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso e) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Revisar al menos cada año las bitácoras de REG-BMX-15; si se detecta un evento inusual, notificar al comité de auditoría (o al director general si no hay comité).
- **Aplica a:** Operación, BE
- **Verificación FE:** N/A
- **Verificación BE:** Consultas o tableros predefinidos para la revisión (p. ej., sesiones sin cierre, solicitudes sin huella, factores ausentes, envíos fuera de horario habitual); reglas de detección de anomalías.
- **Evidencia para auditoría:** Acta o informe de revisión anual; notificaciones al comité.

### REG-BMX-17 · Contrato de Canales Electrónicos: contenido mínimo
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso a), numerales 1 a 7 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El contrato de canales electrónicos debe precisar: operaciones disponibles; mecanismos de identificación y elementos de verificación; medios de notificación de operaciones; límites individuales y diarios (si existen); cómo reportar robo o extravío de factores y operaciones no reconocidas; cancelación del canal; responsabilidades de la IFPE.
- **Aplica a:** Legal, Contenido/Marca, FE
- **Verificación FE:** Los términos que acepta el cliente en onboarding (app y PM) son la versión vigente con esas 7 secciones; se guarda la versión aceptada.
- **Verificación BE:** Registro de aceptación (`termsVersion`, timestamp, canal, usuario).
- **Evidencia para auditoría:** Contrato vigente; bitácora de aceptaciones.

### REG-BMX-18 · Resguardo y no exhibición de elementos de verificación de identidad
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso b); Regla 71a., fr. III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Resguardar de forma segura y robusta los elementos de verificación e identificadores de clientes, e impedir que los elementos de verificación se lean en pantalla.
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Inputs de contraseña, NIP y OTP enmascarados (`type="password"`, `secureTextEntry`), sin autocompletar, sin reflejarse en logs, analytics ni crash reports; no persistir NIP/OTP en localStorage o AsyncStorage; bloqueo de capturas de pantalla en pantallas sensibles (móvil).
- **Verificación BE:** Hash fuerte con sal (bcrypt, scrypt o argon2) para contraseñas y NIP; OTP de un solo uso con expiración; secretos nunca en logs; cifrado en reposo de identificadores sensibles.
- **Evidencia para auditoría:** Revisión de código; configuración de hashing; muestras de logs sin secretos.

### REG-BMX-19 · Elementos de verificación permitidos e inicio de sesión
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 71a., fr. I y II, y último párrafo (Apéndice P) — **Estado:** ✅ verificado en texto oficial · ⚠️ por validar: el catálogo de elementos permitidos está en el Apéndice P del Manual (no público)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Los elementos de verificación deben ser de tipo conocimiento (contraseña de al menos 8 caracteres en internet, 4 en cajero), posesión (OTP, chip o dispositivo móvil pre-registrado) o inherencia (biometría). Para iniciar sesión se valida un identificador único del cliente de al menos 6 caracteres y al menos un elemento de verificación. Solo se pueden usar los elementos del Apéndice P, o los que Banxico autorice.
- **Texto literal:** "Las contraseñas deberán tener una longitud mínima de: i) cuatro caracteres para operaciones instruidas a través cajeros automáticos; y de ii) ocho caracteres para operaciones instruidas a través de internet"; identificador "único para cada Cliente Emisor y tener una longitud mínima de 6 caracteres".
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Validación de longitud mínima de 8 en el alta y cambio de contraseña; el login pide identificador y contraseña.
- **Verificación BE:** Política de contraseñas aplicada en el servidor (mínimo 8); `username` o ID único de al menos 6 caracteres; el dispositivo usado como factor de posesión queda pre-registrado (binding) antes de aceptarse como factor.
- **Evidencia para auditoría:** Configuración de la política; inventario de factores usados vs. Apéndice P.

### REG-BMX-20 · Segundo factor por Solicitud de Envío
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 71a., fr. IV; Regla 9a. Bis 10., fr. IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** En cada Solicitud de Envío se debe pedir un segundo elemento de verificación, adicional a los del inicio de sesión; un Participante puede exentar montos de hasta 1,500 UDIS. **Para el Indirecto**, 9a. Bis 10., fr. IV exige "cuando menos" dos factores independientes con evidencia sin prever esa exención: lo conservador es no aplicar la exención en el canal del Indirecto.
- **Texto literal:** "...con excepción de instrucciones de Solicitudes de Envío por un monto de hasta el equivalente a mil quinientas UDIS, calculado conforme al valor de dicha unidad de cuenta que corresponda al primer día de enero del año en que se emita dicha orden".
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Toda pantalla de confirmación de envío (individual, masivo y aprobación maker-checker) pide el factor adicional (NIP, OTP o biometría) antes de llamar al endpoint de envío.
- **Verificación BE:** El endpoint de envío valida el segundo factor **en la misma llamada** o mediante un token de un solo uso ligado al ID de la solicitud y a su monto y beneficiario (no un "NIP validado" genérico reutilizable); si existe exención por monto, se calcula con la UDI del 1 de enero y queda registrada.
- **Evidencia para auditoría:** Pruebas de envío sin segundo factor (deben fallar); bitácora con factor por solicitud.

### REG-BMX-21 · Límites configurables por el cliente y pre-registro de beneficiarios
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso f); Regla 10a., fr. I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Permitir al cliente, por los canales electrónicos: fijar límites al monto diario agregado, por orden y por beneficiario por día; pre-registrar cuentas beneficiarias (si su regulación lo permite) y fijar el monto máximo para cuentas pre-registradas. Si la IFPE impone límites máximos propios, debe tener un procedimiento para que el cliente opere montos superiores.
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Pantallas de configuración de los tres límites y de alta de beneficiarios frecuentes con monto máximo.
- **Verificación BE:** Motor de reglas que aplica límites (diario, por operación, por beneficiario por día) antes de aceptar la solicitud, con mensaje de rechazo específico; cambios de límites auditados y notificados (REG-BMX-22).
- **Evidencia para auditoría:** Capturas de pantalla; pruebas de rechazo por límite; bitácora de cambios.

### REG-BMX-22 · Notificaciones al cliente en ≤ 10 segundos
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso g) (modificado por Circular 12/2023) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Notificar sin costo, en no más de 10 segundos: (1) operaciones enviadas y recibidas; (2) cambio de elementos de verificación; (3) cambio del canal de notificaciones, avisando al nuevo y al anterior.
- **Texto literal:** "...notificaciones sin costo para los Clientes Emisores y en un lapso no mayor a diez segundos a partir de la ocurrencia de los siguientes eventos".
- **Aplica a:** BE, Mobile, FE
- **Verificación FE:** Al cambiar correo o teléfono de notificación, el flujo dispara aviso a ambos destinos.
- **Verificación BE:** Disparo de notificación síncrono o en cola de alta prioridad con SLA medido (timestamp de evento vs. timestamp de envío); eventos cubiertos: envío, recepción (abono), cambio de contraseña/NIP/factor, cambio de email/teléfono/dispositivo; doble envío en cambio de canal.
- **Evidencia para auditoría:** Métricas de latencia de notificaciones (p95 < 10 s); muestras por tipo de evento.

### REG-BMX-23 · Monitoreo transaccional antifraude y reporte de robo, extravío u operaciones no reconocidas
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, incisos h) e i); Regla 9a. Bis 4., fr. X — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Monitorear patrones de comportamiento transaccional con procedimientos ante indicios de fraude; permitir al cliente reportar robo o extravío de un factor (para bloquear el acceso) y reportar y dar seguimiento a operaciones no reconocidas; el Indirecto debe permitir solicitudes de apoyo para el Convenio de Colaboración para la Protección del Cliente Emisor.
- **Aplica a:** FE, BE, Mobile, Operación
- **Verificación FE:** Opción visible de "reportar robo o extravío" y "no reconozco esta operación" con folio y seguimiento.
- **Verificación BE:** Motor de reglas o scoring de fraude sobre solicitudes (velocidad, beneficiario nuevo, monto atípico, dispositivo o IP nuevos); bloqueo inmediato del acceso tras un reporte; casos con estado y seguimiento.
- **Evidencia para auditoría:** Reglas de monitoreo; casos y tiempos de atención; procedimiento ante fraude.

### REG-BMX-24 · Bloqueo tras 5 intentos fallidos consecutivos
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso j) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Bloquear automáticamente el acceso a los canales al intentar acceder con información incorrecta en a lo más cinco ocasiones consecutivas.
- **Texto literal:** "...con información incorrecta en a lo más cinco ocasiones consecutivas".
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Mensaje de bloqueo y ruta de desbloqueo segura.
- **Verificación BE:** Contador server-side por usuario (no solo por IP ni en el cliente) con umbral ≤ 5, reinicio tras login exitoso, bloqueo persistente; aplicar también a NIP/OTP de operación.
- **Evidencia para auditoría:** Configuración; prueba de 5 intentos fallidos; bitácora de bloqueos.

### REG-BMX-25 · Cierre de sesión por inactividad (≤ 20 min) o por cambio de parámetros de comunicación
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. B, inciso k) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Terminar la sesión tras máximo 20 minutos de inactividad o cuando durante la sesión cambien parámetros relevantes (identificación del dispositivo, rango de direcciones IP o ubicación geográfica).
- **Texto literal:** "...cuando exista inactividad por máximo veinte minutos o cuando en el curso de una sesión el interesado identifique cambios relevantes en los parámetros de comunicación del Canal Electrónico, tales como identificación del dispositivo de acceso, rango de direcciones de los protocolos de comunicación, o ubicación geográfica."
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Timer de inactividad ≤ 20 min que invoca el logout del servidor; no basta un refresh token de larga vida que reabra la sesión sin reautenticar.
- **Verificación BE:** Expiración de sesión por inactividad del lado servidor (sliding ≤ 20 min); vinculación de sesión a huella de dispositivo e IP con invalidación ante cambio; registro del motivo de cierre (alimenta REG-BMX-15 num. 2).
- **Evidencia para auditoría:** Configuración de expiración; pruebas de cambio de IP o dispositivo; bitácora de cierres.

### REG-BMX-26 · Procesamiento automatizado y contingencia manual controlada
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. IV, ap. A, incisos a) y b); 9a. Bis 4., fr. VIII, inciso d); 9a. Bis 10., fr. III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Sin procesos manuales entre la presentación de la solicitud y su envío. Solo en contingencia se permite operar órdenes no automatizadas, y entonces se debe certificar la identidad del cliente, informarle los medios de contingencia y contar con autorización de al menos dos funcionarios de hasta dos niveles debajo del director general.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A (el maker-checker del cliente PM es control del cliente, no del proceso interno de la IFPE).
- **Verificación BE:** No hay colas que requieran intervención humana (p. ej., estados "pendiente de revisión manual" en el flujo normal); si existe una herramienta de contingencia, exige doble autorización con roles específicos y queda auditada.
- **Evidencia para auditoría:** Diagrama del flujo automatizado; procedimiento de contingencia con doble firma; bitácora de uso.

### REG-BMX-27 · Seguridad de la app móvil (CoDi y DiMo)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. I, ap. C, incisos a) a h) (el texto compilado anota "Apartado adicionado por la Circular 2/2025"; las modificaciones de 2/2025 a la 58a. entraron en vigor el 23-may-2025) — **Estado:** ✅ verificado en texto oficial · ⚠️ por validar: el apartado C es exigible a quien ofrezca CoDi o transferencias solo con celular (DiMo); para otras apps del Indirecto aplica por la regla puente (REG-BMX-01) y por buena práctica
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Promover la instalación y actualización de versiones; cifrar y almacenar de forma segura la información sensible; cifrar comunicaciones; factores de autenticación y manejo de sesiones; desarrollo formal; impedir la ejecución con permisos de administración o en sistemas operativos modificados (root/jailbreak); revisión estática y dinámica con gestión de amenazas; verificar la integridad de la app.
- **Aplica a:** Mobile, BE
- **Verificación FE:** (Mobile) Detección de root/jailbreak que bloquee la operación; Keychain/Keystore o almacenamiento cifrado (no AsyncStorage o SharedPreferences en claro); certificate pinning; attestation de integridad (Play Integrity/App Attest); versión mínima forzada.
- **Verificación BE:** Validación server-side del token de attestation; endpoint de versión mínima; rechazo de clientes con versión no soportada.
- **Evidencia para auditoría:** Reportes SAST/DAST de la app; configuración de attestation; política de versiones.

### REG-BMX-28 · Infraestructura tecnológica y ciberresiliencia (58a. I.A)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. I, ap. A, incisos a) a g) (reformada por Circular 12/2023; numerales escalonados con vigor 19-dic-2024 y 19-dic-2025) — **Estado:** ✅ texto verificado · ⚠️ por validar la aplicabilidad directa al Indirecto: 9a. Bis 4., fr. VIII, a) remite expresamente solo al apartado B; el apartado A se extendería por la regla puente o por el Apéndice AN (no público)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Para la infraestructura que opera con SPEI: área responsable de seguridad; protocolos seguros; antimalware; monitoreo de integridad; gestión de vulnerabilidades; hardening (sin servicios ni software innecesarios; lista blanca de ejecutables); gestión de incidentes; **registro centralizado de bitácoras con detección de patrones anómalos** (SIEM); pruebas de penetración; desarrollo seguro del aplicativo con revisión estática y dinámica; **bitácoras de accesos y de todas las operaciones del aplicativo por ≥ 6 meses**; detección de alteración de información; cifrado de información sensible; borrado seguro; control de accesos y privilegios; bloqueo por inactividad; segmentación de red; bitácoras de red con reloj sincronizado; cifrado de enlaces; inventario.
- **Texto literal:** "...resguardo de la información recabada por un periodo de al menos seis meses" (58a., I, A, c) 5 y 6; e) 5).
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Logs del servicio que conecta con el directo (equivalente funcional del "Aplicativo SPEI") centralizados en el SIEM; retención ≥ 6 meses de accesos y operaciones; NTP en todos los nodos; secretos y datos sensibles cifrados; segmentación de red del componente SPEI; reportes de pentest y su plan de remediación.
- **Evidencia para auditoría:** Inventario; reportes de pentest; configuración del SIEM; matriz de privilegios.

### REG-BMX-29 · Gestión del riesgo operacional y continuidad (RTO ≤ 2 h)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. II, incisos a) a c); 9a. Bis 4., fr. VIII, inciso b) y fr. XXIII — **Estado:** ✅ texto verificado · ⚠️ por validar: que el RTO ≤ 2 h exigido al Participante sea el mismo parámetro exigido al Indirecto (depende del Apéndice AN y del contrato)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Metodología de riesgo operacional; análisis de impacto al negocio con **tiempo objetivo de recuperación ≤ 2 horas** por proceso crítico y punto objetivo de recuperación con conciliación; análisis de capacidad; plan de continuidad, respuesta a incidentes y plan de pruebas.
- **Texto literal:** "Definir un tiempo objetivo de recuperación para cada proceso crítico relacionado con su operación con el SPEI, el cual deberá ser menor o igual a dos horas".
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Arquitectura con failover documentado; procedimiento de conciliación post-incidente (órdenes en vuelo, idempotencia por clave de rastreo); pruebas de DR con tiempos medidos.
- **Evidencia para auditoría:** BIA; resultados de pruebas de DR; procedimiento de conciliación.

---
### Bloque C — Flujo operativo SPEI hacia el cliente

### REG-BMX-30 · Datos de la Solicitud de Envío
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 12a., fr. I y II (modificada por Circulares 8/2019, 1/2022 y 2/2025) — **Estado:** ✅ verificado en texto oficial · ⚠️ longitudes y estructura de Concepto y Referencia en la sección 8 del Manual (no pública)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Obligatorios: identificador de la cuenta beneficiaria a elección del cliente según el catálogo (18 dígitos de CLABE; tarjeta de débito, FPE o crédito; o 10 dígitos de celular asociado a la cuenta) y monto. El cliente puede incluir Concepto del Pago, Referencia Numérica y nombre del beneficiario (para el Indirecto el nombre es obligatorio, REG-BMX-03).
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Validación de CLABE (18 dígitos y dígito verificador, ver REG-BMX-47), tarjeta (Luhn) y celular (10 dígitos); `referenciaNumerica` numérica; límites de longitud del Manual.
- **Verificación BE:** Mismas validaciones server-side; rechazo con causa clara; el tipo de cuenta se envía al directo según catálogo.
- **Evidencia para auditoría:** Especificación de validaciones; pruebas de campos inválidos.

### REG-BMX-31 · Validación de la solicitud y aviso de estado en ≤ 10 s
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 13a. — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** La solicitud es válida solo después de identificar y autenticar al cliente (71a.) y de verificar saldo suficiente. Dentro de los 10 s siguientes a la recepción se informa al cliente, sin costo y por el mismo medio, que está en verificación, aceptada o rechazada (CoDi: 1 s).
- **Texto literal:** "...dentro de los diez segundos siguientes a aquel en que se dé dicha recepción, que dicha Solicitud de Envío se encuentra en proceso de verificación, o bien, que ha sido aceptada o rechazada".
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** La UI muestra el estado devuelto (en proceso, aceptada o rechazada) y no se queda en spinner indefinido; el timeout del cliente es coherente con el límite de 10 s.
- **Verificación BE:** Respuesta síncrona del endpoint con estado en ≤ 10 s (o push en ≤ 10 s); verificación de saldo con bloqueo o retención atómica antes de aceptar.
- **Evidencia para auditoría:** Métricas de tiempo de respuesta; pruebas de saldo insuficiente.

### REG-BMX-32 · Información al aceptar o rechazar (Clave de Rastreo, hora, últimos 3 dígitos, CEP con leyenda)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 14a., fr. I y II, y último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Al aceptar, informar por el mismo medio y sin costo: (a) Clave de Rastreo; (b) hora, minutos y segundos de aceptación; (c) últimos tres dígitos de la cuenta beneficiaria; (d) vínculo al CEP (Apéndice E) habilitado a más tardar en 5 minutos, con la leyenda literal. Si se rechaza, informar en ≤ 5 s con la causa del rechazo.
- **Texto literal:** "Este vínculo se activará a más tardar dentro de los cinco minutos siguientes a la aceptación de la operación"
- **Aplica a:** FE, BE, Mobile, Contenido/Marca
- **Verificación FE:** Pantalla de resultado y comprobante muestran clave de rastreo, hora con segundos, últimos 3 dígitos y el enlace CEP con la leyenda exacta; el mensaje de rechazo muestra la causa.
- **Verificación BE:** La respuesta del endpoint incluye `claveRastreo`, `acceptedAt` (con segundos), `cuentaBeneficiarioUlt3` y `cepUrl`; el catálogo de causas de rechazo se mapea a mensajes al cliente; el rechazo se notifica en ≤ 5 s.
- **Evidencia para auditoría:** Capturas de pantalla; contrato de API; pruebas de rechazo.

### REG-BMX-33 · Clave de Rastreo: unicidad, reintentos y presentación
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 2a., fr. IX; 14a., fr. I, inciso a); 17a. (reintento); 23a., fr. X; 83a., fr. I, inciso f); 9a. Bis 10. (entrega al Cliente Indirecto) — **Estado:** ✅ verificado en texto oficial · ⚠️ estructura y longitud en la sección 6 del Manual (no pública)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** La clave identifica de forma única cada solicitud aceptada dentro del mismo día de operación (una clave repetida del mismo emisor y fecha es causa de devolución). Una orden eliminada que se reintenta lleva una nueva clave y nueva autenticación. Al cliente se le presenta en el mismo formato en que se envió al Administrador.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Mostrar la clave tal cual (sin truncar, reformatear ni cambiar mayúsculas); permitir copiarla.
- **Verificación BE:** Generación con restricción de unicidad por día de operación SPEI (que va de 18:00 del día hábil anterior a 17:59:59); reintento = nueva clave + nueva autenticación; almacenamiento de la clave exacta devuelta por el directo.
- **Evidencia para auditoría:** Índice único; pruebas de reintento; muestras de comprobantes.

### REG-BMX-34 · Envío de la orden en ≤ 30 s; operaciones programadas y cancelación con fondos disponibles en ≤ 10 s
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 17a., párrafo primero; 11a., último párrafo; 10a., párrafos tercero y cuarto; 7a. Ter., último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Un Participante no bancario envía la orden al Administrador en ≤ 30 s desde la aceptación (para el Indirecto, la cadena completa debe respetar ese plazo). Si se pacta envío programado, el plazo corre desde la hora convenida o, si no se fijó hora, desde las 06:00:00 del día pactado (y hay que avisar al cliente). El cliente puede cancelar las programadas antes de su procesamiento y debe poder disponer de los fondos en ≤ 10 s tras cancelar.
- **Texto literal:** "...durante los treinta segundos contados a partir del momento en que el propio Participante la haya aceptado"; "...disponer de los fondos dentro de los diez segundos posteriores a la cancelación".
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Si hay transferencias programadas, se envían la fecha y hora en el payload (no solo se capturan en la UI) y se avisa "se enviará a las 06:00:00" cuando no hay hora; botón de cancelar.
- **Verificación BE:** Scheduler preciso; la cancelación libera la retención de saldo de forma inmediata; métricas de tiempo de aceptación a envío al directo.
- **Evidencia para auditoría:** Métricas de latencia; pruebas de programación y cancelación.

### REG-BMX-35 · Contenido de la Orden de Transferencia
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 16a., párrafos primero y segundo; Regla 72a., fr. I — **Estado:** ✅ verificado en texto oficial · ⚠️ formatos y prioridad en las secciones 2 y 8 del Manual
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** La orden lleva la Clave de Rastreo, la Referencia Numérica y el Concepto que indicó el cliente, la CLABE del ordenante (para el Indirecto, la CLABE de la cuenta del Cliente Indirecto), CURP o RFC (persona física) o RFC con homoclave (persona moral) y la prioridad (normal o alta).
- **Aplica a:** BE
- **Verificación FE:** N/A
- **Verificación BE:** El mapper al directo incluye CLABE del ordenante (la del cliente, no una concentradora), RFC/CURP y los campos del cliente sin truncar.
- **Evidencia para auditoría:** Muestras de mensajes enviados al directo.

### REG-BMX-36 · Órdenes eliminadas: aviso en ≤ 10 s y reintento
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 17a., párrafos tercero a sexto; Regla 88a., párrafo tercero — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Si el Administrador elimina una orden (no liquidada al cierre, saldo insuficiente o desconexión del receptor, o impedimento del Administrador), avisar al cliente en ≤ 10 s por el mismo medio y por un medio adicional pactado. Se puede permitir reintentar (nueva clave y nueva autenticación). No se cobra por órdenes eliminadas; solo se puede cobrar un reintento exitoso.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Estado "eliminada" visible con opción de reintento que vuelve a pedir el segundo factor.
- **Verificación BE:** Manejo del evento de eliminación del directo → reversa de la retención o cargo → doble notificación en ≤ 10 s; la comisión no se aplica a eliminadas.
- **Evidencia para auditoría:** Pruebas de eliminación simulada; bitácora de notificaciones.

### REG-BMX-37 · Indisponibilidad: no aceptar solicitudes y avisar en ≤ 60 s
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 10a., párrafos tercero a quinto; Regla 14a., fr. III — **Estado:** ✅ verificado en texto oficial · ⚠️ textos de notificación en la sección 5 del Manual
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Si la infraestructura propia o el SPEI no está disponible, no aceptar solicitudes e informar a quien intente operar. Alternativamente, aceptar como programadas: avisar en ≤ 60 s que la infraestructura no está disponible, que puede impactar tiempos y que el cliente puede cancelar.
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Banner o mensaje de indisponibilidad al intentar transferir; si se ofrece programar, opción de cancelar.
- **Verificación BE:** Circuit breaker hacia el directo que cambia el endpoint a "no disponible" o "programar"; mensaje en ≤ 60 s.
- **Evidencia para auditoría:** Pruebas de caída simulada; textos usados.

### REG-BMX-38 · Abono al beneficiario en ≤ 30 s y aviso en ≤ 5 s
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 19a., párrafos primero a tercero, fr. I y III, y párrafos finales; 20a. Bis; 7a. Ter., fr. VI — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** El directo abona al Indirecto y debe asegurar que el Indirecto abone al Cliente Indirecto en ≤ 30 s desde el Aviso de Liquidación (días hábiles de 06:00:00 al cierre). Lo recibido entre la apertura y las 05:59:59 se abona a más tardar a las 06:00:30 (no bancos). Para recibir ≥ 6,000 UDIS con validaciones adicionales se necesita autorización de Banxico. El Indirecto confirma el abono al directo (para la Confirmación de Abono) y avisa al beneficiario en ≤ 5 s, sin costo, con: Clave de Rastreo, últimos 3 dígitos de la cuenta y vínculo CEP con leyenda.
- **Texto literal:** "Este vínculo se activará a más tardar dentro de los cinco minutos siguientes a la realización del abono"
- **Aplica a:** BE, FE, Mobile, Contenido/Marca
- **Verificación FE:** Notificación o detalle de depósito recibido con clave de rastreo, últimos 3 dígitos y CEP con la leyenda exacta.
- **Verificación BE:** Webhook o consumer de abonos del directo → abono a la cuenta FPE (y emisión de FPE en ≤ 3 s, REG-BMX-56) → confirmación al directo con los datos del Apéndice D → push en ≤ 5 s; no hay retenciones manuales del abono salvo los supuestos de 23a.
- **Evidencia para auditoría:** Métricas de latencia aviso→abono→notificación; muestras de notificaciones.

### REG-BMX-39 · Devoluciones de órdenes no acreditadas (causas, plazos y reingreso al ordenante)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Reglas 23a., 24a., 25a. (fr. II), 25a. Bis, 26a. y 27a. — **Estado:** ✅ verificado en texto oficial · ⚠️ catálogo de causas en la sección 9 del Manual
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Como receptor, devolver en ≤ 60 s desde el Aviso de Liquidación (las recibidas entre la apertura y las 05:59:00, a más tardar a las 06:01:00) en los supuestos de 23a.: cuenta inexistente, datos fuera de formato, presunto fraude, orden de autoridad, clave de rastreo duplicada, entre otros. Si la devolución es extemporánea, se envía con la compensación de 86a. Como emisor, reingresar al cliente el monto devuelto en ≤ 5 s y avisarle la causa en ≤ 5 s por el mismo medio, sin costo.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Movimiento de "devolución" visible con causa.
- **Verificación BE:** Validación de cuenta destino (existencia, estado, bloqueo judicial) que dispara la devolución automática con causa del catálogo; consumer de devoluciones recibidas que abona y notifica en ≤ 5 s; idempotencia por clave de rastreo.
- **Evidencia para auditoría:** Pruebas por causa; métricas de tiempo.

### REG-BMX-40 · Devolución de transferencias acreditadas (no reconocidas por el beneficiario)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Reglas 28a., 29a., 30a. y 31a. — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Permitir al beneficiario que no reconoce un abono devolverlo mediante una solicitud de tipo devolución, que se envía en ≤ 30 s (extemporánea si es otro día). Como emisor, reingresar al ordenante en ≤ 30 s desde el aviso de la devolución y avisarle en ≤ 5 s por el mismo medio y por el medio adicional pactado.
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** En el detalle de un depósito recibido, opción "devolver esta transferencia".
- **Verificación BE:** Tipo de orden "devolución acreditada" o "extemporánea" según el día; abono y notificación de devoluciones recibidas dentro de los plazos.
- **Evidencia para auditoría:** Capturas de pantalla; pruebas de punta a punta.

### REG-BMX-41 · Compensación por demora
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Reglas 86a. y 87a.; 9a. Bis 4., fr. XXV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Si el Indirecto incumple los plazos de 19a., 25a., 27a., 30a. o 31a. (86a., fr. I Bis, II y III Bis), o los de 17a. cuando el retraso le sea imputable según el contrato (9a. Bis 4., fr. XIX), paga al cliente afectado una compensación que abona en la misma cuenta a más tardar al cierre del siguiente día de operación SPEI. Si la demora pasa al día siguiente, se paga el mayor entre 3.5 UMA diarias y 2 veces el monto de referencia (CoDi: mayor entre 1 UMA y 2 veces el monto de referencia).
- **Texto literal:** Monto de referencia = "i. multiplicar la Tasa Ponderada de Fondeo Bancario, cerrada a cuatro decimales, dada a conocer por el Banco de México el Día Hábil Bancario anterior [...] por el monto de la Orden de Transferencia [...]; ii. multiplicar el resultado por el número de segundos de retraso [...], y iii. dividir el resultado obtenido entre 31,104,000. El monto será el resultado de cerrar a dos decimales".
- **Aplica a:** BE, Operación
- **Verificación FE:** El movimiento de compensación es visible para el cliente.
- **Verificación BE:** Job que detecta incumplimientos de plazo (timestamps de aviso, abono y envío), calcula la compensación con la fórmula exacta (TPFB del día hábil anterior, segundos de retraso, divisor 31,104,000, redondeo a 2 decimales), aplica la regla del día siguiente con UMA vigente y abona.
- **Evidencia para auditoría:** Código o cálculo; casos de compensación pagados.

### REG-BMX-42 · Información de cada Orden Aceptada por SPEI (Regla 83a.)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 83a., fr. I a IV (fr. IV adicionada por Circular 2/2025, vigor 25-nov-2025) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Al ordenante: (a) denominación del receptor según el catálogo SPEI; (b) fecha y hora de liquidación con minutos y segundos; (c) monto; (d) CLABE, tarjeta o celular del beneficiario; (e) nombre del beneficiario tal como lo capturó el ordenante seguido de la frase literal (CoDi: sin la frase; DiMo: solo iniciales); (f) Clave de Rastreo en el mismo formato enviado; (g) Referencia Numérica; (h) Concepto; (i) Folio CoDi. Al beneficiario: b), c), f), g), h) e i), más el emisor, la CLABE y el nombre del ordenante. La presentación debe ser idéntica a la de las Reglas. Para el Indirecto, el directo entrega además la denominación de los Participantes Indirectos involucrados y un identificador único. Estos datos son además el numeral 5 de la bitácora (REG-BMX-15).
- **Texto literal:** "(Dato no verificado por esta institución)" · CoDi: "Operación procesada por CoDi"
- **Aplica a:** FE, Mobile, BE, Contenido/Marca
- **Verificación FE:** Detalle de movimiento enviado y recibido con todos los campos; el nombre del beneficiario lleva el sufijo literal exacto (paréntesis y punto final incluidos); fecha y hora con segundos; clave de rastreo sin alterar.
- **Verificación BE:** El modelo del movimiento persiste los datos devueltos por el directo (receptor, `settledAt`, clave, etc.) y no los reconstruye con datos locales.
- **Evidencia para auditoría:** Capturas de pantalla de detalle enviado y recibido; contrato de API.

### REG-BMX-43 · Publicación de la información en portal y app; medios de aclaración
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 84a., fr. I a VII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Enviar cada mes, gratis, dentro de los primeros 15 días naturales, la información 83a. (o incluirla en el estado de cuenta). Mostrarla en el portal y la app a más tardar 60 s después del Aviso de Liquidación y mantenerla consultable al menos 3 meses. Tener un medio gratuito para que el beneficiario sepa por qué no se le abonó. Publicar en el sitio una página con el procedimiento de aclaraciones, consultas de estado o reclamaciones, enlazada desde los canales. CoDi: sección de estado de operaciones de al menos 3 meses.
- **Texto literal:** "...a más tardar a los sesenta segundos posteriores a aquel en que el Administrador haya puesto a disposición del Participante el Aviso de Liquidación [...] por un periodo no menor de tres meses".
- **Aplica a:** FE, Mobile, BE, Contenido/Marca
- **Verificación FE:** Historial de movimientos con al menos 3 meses consultables; enlace visible a la página de aclaraciones desde la app y el portal.
- **Verificación BE:** Paginación o consulta sin recorte menor a 90 días; publicación en ≤ 60 s; estado de cuenta mensual con los campos 83a.
- **Evidencia para auditoría:** Capturas de pantalla; URL de la página de aclaraciones; estado de cuenta muestra.

### REG-BMX-44 · Comprobante Electrónico de Pago (CEP)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 85a. (párrafo segundo modificado por Circular 2/2025, vigor 25-ago-2025); 14a., fr. I, inciso d); 19a. — **Estado:** ✅ verificado en texto oficial · ⚠️ construcción del vínculo en el Apéndice E del Manual (no público)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** En el portal y la app, para cada orden aceptada y en todas sus consultas, incluir el vínculo construido según el Apéndice E para consultar el estado o generar el CEP. Debe estar disponible ≤ 5 min después del Aviso de Liquidación y mantenerse al menos 3 meses. Al llegar al portal de Banxico por ese vínculo, se precargan: fecha de liquidación, Clave de Rastreo o Referencia, emisor y receptor, cuenta del beneficiario y monto.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Botón o enlace CEP en el detalle de cada transferencia inter-institución (enviada y recibida), no solo en la pantalla de éxito.
- **Verificación BE:** Generador del vínculo con parámetros del Apéndice E (fecha, clave, emisor, receptor, cuenta, monto); vigencia ≥ 3 meses.
- **Evidencia para auditoría:** Muestras de enlaces funcionales; especificación contra el Apéndice E.

### REG-BMX-45 · Horarios de servicio y huso horario
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Reglas 34a., 35a., 11a.; 19a., fr. II; 9a. Bis 4., fr. IV (párrafos añadidos por Circular 2/2025) — **Estado:** ✅ verificado en texto oficial · ⚠️ por validar: el alcance exacto del servicio 24×7 para una IFPE con ≥ 3,000 cuentas, porque la definición de "Orden de Transferencia de Bajo Valor" (2a., fr. XXXIV) se refiere a órdenes dirigidas a instituciones de crédito; confirmar con el directo y el contrato
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Los horarios se rigen por el huso de la Ciudad de México. El día SPEI va de las 18:00:00 del día hábil anterior a las 17:59:59. Por canales electrónicos se deben aceptar solicitudes al menos en días hábiles de 06:00:00 a 17:30:00. Para el Indirecto, el contrato debe cubrir al menos ese horario y, **si el Indirecto es IFPE con al menos 3,000 cuentas FPE, el servicio debe ser 24 horas todos los días del año**. Se pueden aceptar programadas fuera de horario.
- **Texto literal:** "...institución de fondos de pago electrónico y que [...] mantenga, al menos, tres mil cuentas [...] deberá prestar los Servicios de Participación Indirecta las veinticuatro horas de todos los días del año." (9a. Bis 4., fr. IV)
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** Mensajes de horario correctos; las fechas y horas que ve el cliente están en America/Mexico_City.
- **Verificación BE:** Timestamps en UTC con conversión explícita a America/Mexico_City para reglas de negocio (día de operación SPEI, cortes); calendario de días hábiles; lógica de "fuera de horario → programar"; conteo trimestral de cuentas FPE (15a.) para activar 24×7.
- **Evidencia para auditoría:** Configuración de zona horaria; calendario; conteo de cuentas.

### REG-BMX-46 · Comisiones vinculadas a transferencias SPEI
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 88a.; Regla 9a. Bis 4., fr. XVII, inciso a) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** No cobrar al beneficiario por recibir. No cobrar por envíos CoDi ni por Mensajes de Cobro. No cobrar por órdenes eliminadas (solo por un reintento exitoso). **El Indirecto no puede cobrar a sus clientes comisiones en función del monto de la transferencia ni por el abono de lo recibido**; las comisiones por devoluciones instruidas por el cliente deben estar en el contrato con el directo. Además, toda comisión debe registrarse ante Banxico (REG-BMX-72).
- **Aplica a:** BE, FE, Mobile, Legal, Contenido/Marca
- **Verificación FE:** Ninguna pantalla ni tarifario muestra comisiones porcentuales sobre el monto SPEI ni comisión por depósito recibido.
- **Verificación BE:** El motor de comisiones no tiene reglas porcentuales sobre el monto de SPEI ni cargos sobre abonos entrantes, CoDi u órdenes eliminadas.
- **Evidencia para auditoría:** Tarifario; configuración del motor; registro ante Banxico.

### REG-BMX-47 · CLABE: asignación, unicidad y dígito verificador
- **Norma:** Reglas del SPEI, Circular 14/2017; Circular 12/2018 (Banco de México)
- **Artículo:** Regla 9a., párrafos primero a sexto (14/2017); Disposición 38.a y Anexo 4 (12/2018) — **Estado:** ✅ verificado en texto oficial · ⚠️ por validar: para el Indirecto, los conjuntos de CLABE los asigna el directo con dígitos que identifican al Indirecto (sección 6 del Manual), lo que puede diferir de la estructura de 12/2018 Anexo 4 (los 3 primeros dígitos son la clave Banxico de la IFPE)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf · https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Al menos una CLABE distinta por cuenta. La CLABE solo identifica cuentas, **no clientes ni transferencias**. En CoDi, cada CLABE se usa solo una vez. Estructura de 18 dígitos: 3 de institución, 3 de tipo de producto (asignados por Banxico), 11 de cuenta y 1 verificador. Dígito verificador con ponderaciones 3-7-1 y módulo 10.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Validador de CLABE (longitud 18, solo dígitos, dígito verificador con pesos 3,7,1 cíclicos y módulo 10) antes de enviar; muestra el nombre del participante a partir de los 3 primeros dígitos (Guías).
- **Verificación BE:** Restricción única en `clabe`; no reutilizar la CLABE como `customerId` ni como ID de transacción; asignación desde el rango entregado por el directo; misma validación del dígito verificador.
- **Evidencia para auditoría:** Pruebas unitarias del validador; esquema con índice único.

### REG-BMX-48 · Transferencias solo con número celular (DiMo) y asociación de celulares
- **Norma:** Reglas del SPEI, Circular 14/2017; Circular 12/2018 (Banco de México)
- **Artículo:** Regla 12a. Bis (fr. I a III); 9a., párrafo séptimo y siguientes; 83a., fr. I, inciso e); 9a. Bis., fr. IV, inciso a) (consentimiento); Disposición 19.a, inciso b) (12/2018) — **Estado:** ✅ verificado en texto oficial · ⚠️ especificaciones en los Apéndices AR y AP (no públicos)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** DiMo es **opcional** ("en caso de que [...] decida ofrecer"); el Indirecto puede ofrecerlo si el directo lo permite. Si se ofrece: certificarlo (Apéndice O); consultar a Banxico el celular en ≤ 10 s; desplegar en ≤ 10 s solo las **iniciales** del beneficiario; conservar evidencia de cada consulta por **5 años**; mismos plazos si es intra; no ofrecer transferencias solo con celular de otra forma. Asociación de celulares: consentimiento expreso e informado (revocable, sin condicionar la validación); reportar altas, cambios y revocaciones a Banxico en ≤ 5 min. Para IFPE obligadas por 19.a: un número por cuenta para recibir, trámite en ≤ 1 día hábil, aviso el mismo día, sin requisitos inhibitorios, folio y fecha de acuse.
- **Aplica a:** FE, Mobile, BE, Legal
- **Verificación FE:** Flujo DiMo: tras capturar el celular muestra el nombre enmascarado o iniciales, no permite editar el participante y permite corregir el número repitiendo la consulta (Guías VI.B); pantalla de consentimiento y revocación.
- **Verificación BE:** Cliente de consulta a Banxico (o vía el directo) con timeout de 10 s; tabla de evidencias de consulta con retención de 5 años; registro de consentimiento (versión, timestamp, canal); envío a Banxico de altas y bajas en ≤ 5 min.
- **Evidencia para auditoría:** Certificación; bitácora de consultas; registros de consentimiento.

### REG-BMX-49 · CoDi (Cobro Digital)
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 9a. Bis., fr. I a V; 13a. (plazos CoDi); 17a. (4 s); 83a., fr. III; 88a., párrafo segundo — **Estado:** ✅ verificado en texto oficial · ⚠️ requisitos técnicos en los Apéndices AD y AE (no públicos)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** **Obligatorio** para una IFPE que mantenga al menos 3,000 cuentas FPE (conteo de 15a.) y permita enviar desde app móvil: debe permitir a todos sus titulares aceptar Mensajes de Cobro y pagar con CoDi. Como Indirecto, la obligación llega vía el contrato, con plazo hasta el último día del semestre siguiente al trimestre en que se supere el umbral. Implica: apps certificadas (Apéndices AD y O); recibir cobros 24×7 hasta 6,000 UDIS; no modificar datos del cobro; registro de acciones; no condicionarlo a otros servicios; sin comisiones; autenticación en ≤ 5 s, aviso en 1 s y envío en 4 s; leyenda "Operación procesada por CoDi". La generación de cobros (fr. I) es opcional.
- **Aplica a:** Mobile, BE, Legal, Contenido/Marca
- **Verificación FE:** (Mobile) Recepción y aceptación de Mensajes de Cobro sin edición de campos (salvo monto si viene vacío); historial CoDi de 3 meses.
- **Verificación BE:** Conteo trimestral de cuentas que active el proyecto CoDi; integración con el esquema vía el directo; bitácora de acciones por mensaje de cobro.
- **Evidencia para auditoría:** Conteo de cuentas; certificación; contrato con el directo.

### REG-BMX-50 · Homologación de la experiencia de usuario en transferencias móviles (Guías Banxico)
- **Norma:** Circular 9/2026 que modifica las Reglas del SPEI; Guías para la homologación de la experiencia de usuario en transferencias electrónicas de fondos a través de dispositivos móviles v1.1 (Banco de México)
- **Artículo:** Reglas 7a. (primer y último párrafo), 10a. (penúltimo párrafo), 71a., fr. VI y 9a. Bis 10., fr. I; Guías, secciones II, IV, V y VI; Transitoria Segunda de la Circular 9/2026 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BFBF220A3-C5B8-268A-C57B-A00CD109BA63%7D.pdf · https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7B7D40F0A1-70F8-74D8-8F82-D96401557147%7D.pdf
- **Obligación:** **Plazo de cumplimiento: 14-dic-2026**, también para Participantes Indirectos. Alcance: apps móviles que ofrecen transferencias a **personas físicas**, inter e intra institución; no incluye traspasos entre productos del mismo cliente; la plataforma web PM queda fuera de las Guías. Requisitos mínimos:
  - Flujo de máximo 4 etapas: inicio, captura, confirmación y notificación.
  - Elemento con el texto literal "Transferencias" en la pantalla de login y en la principal, visible sin desplazarse.
  - Orden de captura: ordenante (cuenta origen, la predeterminada se preselecciona), beneficiario (manual con copiar y pegar, contactos, cuentas registradas, lectura de QR) y transferencia (monto con saldo visible, concepto, referencia).
  - Generar un QR con la CLABE para recibir (Apéndice AS).
  - Mostrar el participante receptor deducido de la CLABE, sin pedirlo al usuario; en DiMo no es editable.
  - Pantalla de confirmación con los campos literales.
  - Pantalla de notificación con estado, fecha y hora, monto, concepto, referencia, cuenta enmascarada a los últimos 4 dígitos, participante, beneficiario (o "No disponible") y "Folio" en todos los estados; en inter institución, además "Clave de rastreo" y vínculo al CEP.
  - Mensajes de error claros.
- **Texto literal:** Botón: "Transferencias". Confirmación: "Monto", "Beneficiario", "Cuenta", "Institución", "Referencia", "Concepto", "Desde". Notificación: "Monto", "Concepto del pago", "Cuenta", "Participante", "Beneficiario" / "No disponible", "Referencia numérica", "Clave de rastreo", "Folio".
- **Aplica a:** Mobile, Contenido/Marca, BE
- **Verificación FE:** (Mobile) Revisar la navegación: atajo "Transferencias" en login y home; mismos campos para intra e inter; validaciones de saldo, DiMo y registro previo informadas al usuario; reanudar el flujo tras pasos regulatorios intermedios (límites, enrolamiento); labels exactos; enmascaramiento de cuentas a los últimos 4 dígitos; QR de recepción.
- **Verificación BE:** API de resolución CLABE→participante; API de QR (Apéndice AS); la respuesta de envío incluye `folio`, `claveRastreo`, `cepUrl` y timestamp.
- **Evidencia para auditoría:** Capturas de pantalla del flujo contra las figuras de las Guías; checklist por numeral; fecha de liberación anterior al 14-dic-2026.

### REG-BMX-51 · Uso legítimo de transferencias y prevención de recolección de datos de beneficiarios
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 101a. — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Pactar con los clientes que las transferencias tengan propósitos legítimos y no se usen para obtener información de beneficiarios. Monitorear operativas de recolección (p. ej., microtransferencias masivas para obtener nombres vía CEP o DiMo) y, en su caso, cerrar las cuentas.
- **Aplica a:** BE, Legal, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Regla de monitoreo de "penny testing" (muchas transferencias de monto mínimo a beneficiarios distintos) y de consultas DiMo masivas; rate limiting por cliente en consultas de titularidad.
- **Evidencia para auditoría:** Cláusula contractual; regla de monitoreo y casos.

### REG-BMX-52 · Confidencialidad de la información SPEI y del Manual
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 100a.; 9a. Bis 6., penúltimo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** La información recibida con motivo de la operación SPEI (de clientes, de otros participantes y de Banxico) y el contenido del Manual son estrictamente confidenciales, con acceso solo para quien lo necesite.
- **Aplica a:** FE, BE, Operación, Legal
- **Verificación FE:** No exponer en el cliente datos internos del directo o de SPEI (códigos internos, mensajes crudos) más allá de lo exigido por 83a.
- **Verificación BE:** Especificaciones del Manual fuera de repos públicos; control de acceso a la documentación; logs sin datos de terceros innecesarios.
- **Evidencia para auditoría:** Clasificación de información; controles de acceso a repos y documentos.

### REG-BMX-53 · Clientes que operan activos virtuales: identificación y validaciones adicionales
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 58a., fr. V, último párrafo; 71a., fr. I Bis; 72a., fr. I Bis, III y IV; 19a., fr. I, párrafo cuarto — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Identificar las cuentas de clientes no financieros que intercambian o compran y venden activos virtuales (art. 17, fr. XVI, LFPIORPI). Sus cuentas requieren identificación equivalente a nivel 4. No se pueden abrir cuentas "en serie" para sus usuarios salvo con los límites y requisitos de 72a. I Bis (3,000 y 8,000 UDIS, validación INE y biométrica, e.firma). Antes de abonarles transferencias recibidas se hacen validaciones adicionales (antigüedad de la cuenta, patrones inusuales); sin autorización de Banxico, el abono se hace a partir de 24 horas.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** Captura de giro o actividad del cliente en onboarding PM.
- **Verificación BE:** Bandera `actividadActivosVirtuales` en el expediente; regla que retiene y valida abonos entrantes a esas cuentas; bloqueo de cuentas en serie.
- **Evidencia para auditoría:** Listado de clientes identificados; reglas de retención; autorización Banxico si existe.

### REG-BMX-54 · Auditoría bienal y verificación del Participante Indirecto
- **Norma:** Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Regla 74a. (modificada por Circular 2/2025); 9a. Bis 4., fr. XXVI; 9a. Bis 6., último párrafo; 73a., fr. I — **Estado:** ✅ verificado en texto oficial · ⚠️ formato del informe en el Apéndice N del Manual (no público)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-14-2017/%7BA06FBFEE-06BB-F249-32FC-25B334B2A744%7D.pdf
- **Obligación:** Cada 2 años, auditoría interna o auditores externos independientes verifican los requisitos de 58a. (seguridad, riesgo operacional, protección al cliente, riesgos adicionales, interoperabilidad) y el modelo de negocio. La auditoría interna no puede hacer dos revisiones consecutivas y un mismo auditor externo puede contratarse como máximo 3 periodos seguidos (descanso de 5 años). El informe se entrega a Banxico dentro de los 60 días naturales siguientes al cierre del ejercicio e incluye el grado de cumplimiento de los Indirectos. El Indirecto se somete a verificación activa (reportes periódicos de auditores independientes) y debe tener la evidencia a disposición.
- **Aplica a:** Operación, Legal, BE, FE
- **Verificación FE:** Evidencias reproducibles (capturas de pantalla, versiones) de los controles de cara al cliente.
- **Verificación BE:** Repositorio de evidencias por requisito (bitácoras, configuraciones, reportes) con capacidad de extracción por periodo.
- **Evidencia para auditoría:** Informe bienal; plan de remediación de hallazgos (p. ej., REG-BMX-15); calendario de rotación de auditores.

---
### Bloque D — Circular 12/2018 (operaciones de las IFPE)

### REG-BMX-55 · Niveles de cuenta y límites de abonos y saldo
- **Norma:** Disposiciones de carácter general aplicables a las operaciones de las IFPE, Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 9.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Clasificar cada cuenta en nivel 1, 2 o 3 (los criterios de apertura los fija la CNBV). Los límites suman todas las cuentas del mismo cliente en ese nivel. La UDI que se usa es la del último día del mes anterior. Se pueden excluir del cálculo las devoluciones de transferencias FPE y las bonificaciones.
- **Texto literal:** Nivel 1: abonos mensuales ≤ "setecientas cincuenta UDIS" y saldo que "en ningún momento [...] podrá exceder al equivalente en moneda nacional a mil UDIS"; Nivel 2: abonos mensuales ≤ "tres mil UDIS"; Nivel 3: "no tendrá límite, salvo que [...] pacte alguno con su Cliente".
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Mensajes claros de rechazo por límite de nivel y opción de subir de nivel.
- **Verificación BE:** Validación previa a cada abono (SPEI entrante, intra, fondeo con tarjeta) de la suma de abonos del mes calendario y del saldo (N1) a nivel cliente; tabla de UDI con valor de fin de mes anterior; qué hacer con un abono SPEI que excede el límite (devolución con causa); exclusión configurable de devoluciones y bonificaciones.
- **Evidencia para auditoría:** Pruebas de límite por nivel; fuente del valor UDI; reportes de rechazos.

### REG-BMX-56 · Emisión de FPE y abono en ≤ 3 segundos; medios de fondeo
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 10.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Emitir los FPE y abonarlos, disponibles para el cliente, en los 3 segundos siguientes a recibir los recursos, con consentimiento expreso (en el contrato o después). Excepciones: adquirencia con tarjeta (al recibir la autorización) e IFPE del exterior. Se debe permitir fondear por transferencia; tarjetas y cheques son opcionales; efectivo solo con autorización de la CNBV. Los recursos de otros servicios se convierten en FPE solo si el cliente lo pide.
- **Texto literal:** "...en los tres segundos inmediatos posteriores a aquel en que reciba los recursos respectivos".
- **Aplica a:** BE, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Latencia desde la recepción del abono del directo (o liquidación) hasta el saldo disponible ≤ 3 s; sin batch de conciliación previo al abono; flag de consentimiento de emisión en el contrato.
- **Evidencia para auditoría:** Métricas de latencia; cláusula de consentimiento.

### REG-BMX-57 · Medios de disposición; retiro diario gratuito y retiro total el mismo día
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposiciones 11.a y 22.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** El cliente debe poder disponer por transferencia a cuentas propias o de terceros, transferencias FPE, pagos con el medio de disposición y domiciliación. Debe poder hacer **al menos un retiro al día por canal electrónico, sin costo ni comisión**, por transferencia a una cuenta que designe. A solicitud del cliente, se entrega la totalidad de sus recursos el mismo día hábil.
- **Texto literal:** "...como mínimo, un retiro al día [...] a través de un canal electrónico en moneda nacional, sin costo alguno, sin cobro de comisiones o algún otro accesorio."
- **Aplica a:** BE, FE, Mobile, Contenido/Marca
- **Verificación FE:** Opción de retiro total visible; el tarifario no cobra el primer retiro diario.
- **Verificación BE:** Motor de comisiones exenta el primer retiro diario por cliente (día calendario o hábil según política documentada); flujo de "retiro total" que se ejecuta el mismo día hábil.
- **Evidencia para auditoría:** Configuración de comisiones; pruebas.

### REG-BMX-58 · Sobregiro máximo de 15 UDIS
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 16.a; 11.a, último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Solo se permite sobregiro por cargos de transferencias FPE (11.a, fr. II, y 15.a, fr. II) y hasta el equivalente a 15 UDIS. Los cargos por devoluciones, objeciones o cargos no autorizados que excedan el saldo no cuentan para ese límite.
- **Texto literal:** "...siempre y cuando este no supere el equivalente a quince UDIS".
- **Aplica a:** BE
- **Verificación FE:** N/A
- **Verificación BE:** Validación de saldo que no permita saldo negativo salvo en esos supuestos y con un tope de 15 UDIS; los envíos SPEI nunca generan sobregiro.
- **Evidencia para auditoría:** Pruebas de saldo; reporte de cuentas con saldo negativo.

### REG-BMX-59 · Beneficios no monetarios; prohibición de efectos equivalentes a intereses
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 7.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Los beneficios no monetarios (puntos, recompensas) se pactan con paridad en dinero fijada en el contrato, modificable retroactivamente solo en beneficio del cliente y convertibles a FPE. Hay que mantener recursos para cubrirlos. Está prohibido dar beneficios que equivalgan a intereses o rendimientos (calculados sobre saldos o montos operados).
- **Aplica a:** BE, FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Ningún copy promete "rendimientos", "intereses" ni porcentajes sobre saldo.
- **Verificación BE:** El motor de recompensas no calcula premios en función del saldo promedio o del monto operado; conversión de puntos a FPE disponible.
- **Evidencia para auditoría:** Reglas del programa de beneficios; contrato con la paridad.

### REG-BMX-60 · Cierre de cuenta a solicitud del cliente
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 8.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** El cliente puede cerrar su cuenta en cualquier momento, sin condiciones ni justificación. Se le entrega por medios digitales un número de referencia y la fecha y hora de la solicitud (al momento o a más tardar al cierre del día hábil), y se conserva evidencia. El cierre surte efectos al cierre de ese día hábil: no más cargos y el saldo total se transfiere a la cuenta que indique el cliente a más tardar ese mismo día.
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Opción de "cerrar cuenta" sin campo obligatorio de motivo; muestra folio, fecha y hora; pide la CLABE destino del saldo.
- **Verificación BE:** Endpoint de cierre que genera folio con timestamp, bloquea cargos posteriores, transfiere el saldo el mismo día hábil y persiste la evidencia de lo informado al cliente.
- **Evidencia para auditoría:** Bitácora de solicitudes de cierre con folio; pruebas.

### REG-BMX-61 · Transferencias de FPE (entre cuentas de la misma IFPE) y notificación
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 17.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Las transferencias FPE intra se ejecutan por los medios electrónicos pactados, con cargo y abono conforme a 10.a (3 s). Se notifica al emisor y al beneficiario al momento de la ejecución. Se puede usar autenticación reforzada de 2 elementos (según las reglas conjuntas Banxico-CNBV).
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Pantalla de resultado intra con folio (Guías: "Folio").
- **Verificación BE:** Cargo y abono atómicos (una transacción de base de datos); doble notificación inmediata.
- **Evidencia para auditoría:** Pruebas; muestras de notificaciones.

### REG-BMX-62 · Cargos no reconocidos: abono a más tardar el 2.º día hábil
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 18.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Ante un aviso de cargo no reconocido recibido dentro de 90 días posteriores al cargo, se abona el monto a más tardar el segundo día hábil, salvo que se compruebe que se usaron dos elementos independientes de autenticación (o uno al operar y otro en la entrega del bien). No se puede exigir trámite adicional al aviso.
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** Formulario de "no reconozco este cargo" sin requisitos adicionales (no exigir denuncia, copias, etc.).
- **Verificación BE:** Flujo de reclamación con SLA de 2 días hábiles para el abono; consulta de la evidencia de factores (REG-BMX-15) para sustentar la excepción.
- **Evidencia para auditoría:** Casos con tiempos de abono; evidencia de factores usada en rechazos.

### REG-BMX-63 · Obligaciones por umbral de operación (interconexión, celular, identificación unívoca)
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 19.a, fr. I y II, incisos A a F, y a) a c) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Aplica si en 12 meses consecutivos la IFPE supera 1.2 millones de transferencias o 3.6 mil millones de UDIS, o si en cualquier momento tiene más de 100 mil cuentas activas o un saldo total mayor a 300 millones de UDIS. En ese caso debe: recibir y procesar transferencias de sistemas de pagos (de forma directa o a través de un tercero); avisar a Banxico; solicitar participar en un sistema de pagos dentro de 9 meses (y obtener autorización en los 3 siguientes); ejecutar las transferencias de sus clientes por canal electrónico; notificar al concluir la ejecución; identificar las cuentas beneficiarias por CLABE o por los 10 dígitos del celular; asociar celulares (REG-BMX-48); identificar cada orden de forma unívoca en los registros del cliente.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Tablero de umbrales; cada movimiento con ID único y trazable en el estado de cuenta.
- **Evidencia para auditoría:** Cálculo de umbrales; avisos a Banxico.

### REG-BMX-64 · Tarjetas: entrega desactivada, uso y bloqueos configurables
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposiciones 20.a y 21.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Las tarjetas se entregan desactivadas y se activan a solicitud expresa. Con chip, se aplican los estándares de Banxico. Se pone a disposición el número, la vigencia, la marca y el código de seguridad. No se bloquea el procesamiento por tipo de medio de acceso, salvo que el cliente lo pida, y el cliente puede fijar límites o uso solo nacional, por tiempo indefinido.
- **Aplica a:** FE, BE, Mobile
- **Verificación FE:** Activación de tarjeta; switches por canal (e-commerce, POS, ATM, extranjero) y límites.
- **Verificación BE:** Estado inicial `inactive`; las reglas de bloqueo provienen solo de la configuración del cliente y no expiran solas.
- **Evidencia para auditoría:** Flujo de activación; configuraciones.

### REG-BMX-65 · Domiciliación: contratación, cancelación y objeciones
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposiciones 23.a a 31.a; Anexos 1, 2 y 3 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Si se ofrece domiciliación: formatos sustancialmente iguales a los Anexos 1-3 en el portal y la app. Se atiende la cancelación por cualquier medio, con efecto en ≤ 3 días hábiles. El cliente puede objetar cargos dentro de 90 días hábiles: si objeta en los primeros 60, se abona al día hábil siguiente sin trámite; entre el día 61 y el 90, se resuelve en ≤ 20 días hábiles. Una improcedencia se entrega con firma y evidencia. Se acusa recibo por el mismo medio y se avisa al cliente en ≤ 1 día hábil si un cargo supera su límite.
- **Aplica a:** FE, BE, Mobile, Contenido/Marca
- **Verificación FE:** Formularios de alta, cancelación y objeción con los campos de los Anexos; acuse inmediato.
- **Verificación BE:** Estados y SLA (3 días hábiles para cancelación; 1 día hábil para abono de objeción; 20 días hábiles para resolución); bloqueo de cargos tras la cancelación; calendario de días hábiles.
- **Evidencia para auditoría:** Formatos publicados; métricas de SLA.

### REG-BMX-66 · Robo o extravío de tarjeta y reclamaciones: abono y dictamen
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposiciones 33.a a 36.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Recibir avisos cualquier día natural, sin trámites adicionales, y entregar folio, fecha y hora (de inmediato o en ≤ 24 h). Se abona en ≤ 2 días hábiles salvo que el dictamen compruebe 2 factores (conocimiento, posesión dinámica o biometría). En robo o extravío, cubre cargos de las 48 h previas no autenticados con 2 factores. En reclamaciones, el aviso debe ser dentro de 90 días hábiles. El dictamen se entrega en ≤ 45 días hábiles e incluye evidencia de factores, hora, receptor del pago e IP o ubicación del dispositivo. El abono es reversible si se comprueba el uso de los 2 factores.
- **Aplica a:** FE, BE, Mobile, Operación
- **Verificación FE:** Botón "reportar robo/extravío" disponible 24×7 con folio inmediato.
- **Verificación BE:** Persistencia por operación de factores usados, hora, comercio e IP o ubicación (insumo del dictamen); workflow con SLA de 2 y 45 días hábiles.
- **Evidencia para auditoría:** Casos; plantillas de dictamen.

### REG-BMX-67 · Operaciones en moneda extranjera
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposiciones 4.a, 5.a, 12.a, 13.a, 14.a y 15.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Se necesita autorización previa de Banxico y una cuenta en la divisa en una institución de banca múltiple, con separación de fondos. Personas físicas: abonos mensuales ≤ 10,000 USD, saldo ≤ 10,000 USD y cargos limitados. Personas morales nacionales sin límite. El cargo en pesos no puede exceder importe × (FIX × 1.005).
- **Texto literal:** "...el resultado de multiplicar por 1.005 el tipo de cambio aplicable" (FIX); límites de "diez mil Dólares".
- **Aplica a:** BE, Legal
- **Verificación FE:** Si no hay autorización, no se ofrece saldo ni operaciones en divisas.
- **Verificación BE:** Feature flag deshabilitado sin autorización; si existe, límites en USD y cálculo del tipo de cambio con FIX y 1.005.
- **Evidencia para auditoría:** Autorización de Banxico (o constancia de no operar divisas).

### REG-BMX-68 · Activos virtuales
- **Norma:** Circular 12/2018; Circular 4/2019 (Banco de México)
- **Artículo:** Disposición 3.a, párrafos tercero y cuarto (12/2018); Disposición 3.a (4/2019) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-4-2019/%7BACDFD34F-1226-1893-52EE-D87A28645384%7D.pdf
- **Obligación:** Solo se permiten operaciones internas con activos virtuales y con autorización previa de Banxico, sin trasladar riesgo a los clientes. No se autoriza ofrecer a los clientes intercambio, transmisión ni custodia de activos virtuales. Usar tecnologías asociadas a activos virtuales en transferencias requiere autorización.
- **Aplica a:** BE, FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Ninguna funcionalidad ni copy ofrece compra, venta o custodia de cripto a clientes.
- **Verificación BE:** Ningún servicio de custodia o exchange de activos virtuales expuesto a clientes; integraciones blockchain solo con autorización.
- **Evidencia para auditoría:** Inventario de funcionalidades; autorización si existe.

### REG-BMX-69 · Operaciones transfronterizas y FPE del exterior
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposiciones 32.a y 41.a — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Si la IFPE comparte grupo o infraestructura con una IFPE del exterior, debe publicar en su sitio que las operaciones de esta no están sujetas a la Ley Fintech ni a la Circular. Los FPE del exterior que comercialice deben estar separados de forma clara y explícita.
- **Aplica a:** Contenido/Marca, FE, BE
- **Verificación FE:** Aviso publicado en el sitio, si aplica.
- **Verificación BE:** Separación contable y de datos de FPE propios vs. del exterior.
- **Evidencia para auditoría:** URL del aviso; diseño de separación.

### REG-BMX-70 · Reportes a Banxico (información transaccional y número de cuentas)
- **Norma:** Circular 12/2018; Reglas del SPEI, Circular 14/2017 (Banco de México)
- **Artículo:** Disposición 39.a (12/2018); Regla 15a., párrafos segundo y tercero (14/2017) — **Estado:** ✅ verificado en texto oficial · ⚠️ por validar: la obligación trimestral de 15a. está redactada para Participantes que sean IFPE; para el Indirecto el conteo sirve para activar CoDi y 24×7 por la vía del contrato
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Entregar a Banxico la información transaccional de transferencias de fondos y transferencias FPE enviadas y recibidas, en los términos que este determine, y cualquier información que requiera. El número de cuentas FPE se determina al cierre de cada trimestre; las IFPE participantes informan número y monto dentro de los primeros 25 días de enero, abril, julio y octubre.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Extractores reproducibles de transacciones por periodo y conteo de cuentas al cierre de trimestre.
- **Evidencia para auditoría:** Acuses de envío de reportes.

### REG-BMX-71 · Contratación por vía remota
- **Norma:** Circular 12/2018 (Banco de México)
- **Artículo:** Disposición 43.a — **Estado:** ✅ verificado en texto oficial (el contenido de las reglas conjuntas Banxico-CNBV a las que remite corresponde al investigador CNBV)
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-12-2018/%7BA6023AE0-8135-44ED-04DA-2068117ED5FD%7D.pdf
- **Obligación:** Los contratos y operaciones pueden celebrarse por vía remota usando las formas de autenticación de las disposiciones conjuntas Banxico-CNBV (art. 56 Ley Fintech).
- **Aplica a:** FE, BE, Mobile, Legal
- **Verificación FE:** El onboarding digital aplica la autenticación de las reglas conjuntas (referencia cruzada al catálogo CNBV).
- **Verificación BE:** Evidencia de autenticación de la contratación remota persistida.
- **Evidencia para auditoría:** Ver catálogo CNBV.

---
### Bloque E — Comisiones

### REG-BMX-72 · Registro de comisiones ante Banxico
- **Norma:** Disposiciones de carácter general en materia de registro de comisiones, Circular 36/2010 (Banco de México)
- **Artículo:** Numerales 1 (definición de Entidades Financieras: incluye IFPE), 2, 2.1.3, 2.1.5, 2.6, 3 y 4; Transitoria Segunda de la Circular 20/2023 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-36-2010/%7B26C55DE6-CC3A-3368-34FC-1A6C50B11130%7D.pdf
- **Obligación:** Registrar ante Banxico, por el Sistema de Registro de Comisiones, cada comisión y sus modificaciones: acto o hecho, categoría del catálogo de Banxico, importe o método de cálculo, moneda, periodicidad e identificador de producto. Cada año, a más tardar el último día hábil de febrero, confirmar las comisiones vigentes; las no confirmadas se dan de baja el primer día hábil de abril. Conservar evidencia de su cobro. Banxico puede observar o vetar comisiones. Desde el 16-ene-2026 se dieron de baja las comisiones con denominación distinta a las categorías del catálogo.
- **Aplica a:** BE, FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** Las comisiones que muestran el tarifario, la app y el portal coinciden en nombre (categoría Banxico) y monto con las registradas.
- **Verificación BE:** El catálogo de comisiones del sistema tiene, por concepto, `categoriaBanxico`, `idProductoBanxico` y fecha de registro; no se puede activar una comisión sin registro vigente; reporte de cobros por comisión (evidencia).
- **Evidencia para auditoría:** Acuses del Sistema de Registro de Comisiones; confirmación anual; conciliación del catálogo del sistema vs. el registro.
