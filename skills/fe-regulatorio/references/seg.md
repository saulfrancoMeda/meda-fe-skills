# SEG — Seguridad de la información y canales (norma conjunta CNBV-Banxico para IFPE)

## Fuentes
| Norma | Emisor | Publicación DOF | Última reforma considerada | URL oficial |
|---|---|---|---|---|
| Disposiciones aplicables a las instituciones de fondos de pago electrónico a que se refieren los artículos 48, segundo párrafo; 54, primer párrafo, y 56, primer y segundo párrafos de la Ley para Regular las Instituciones de Tecnología Financiera (en adelante **DIFPE**). Es la norma de seguridad, canales, continuidad y terceros **aplicable a IFPE**. | CNBV y Banco de México (conjuntas) | 28-ene-2021 (vigor: 90 días naturales después, ≈28-abr-2021, cálculo propio) | Sin reformas. Texto original DOF 28-ene-2021; el portal de Normatividad de la CNBV no lista resoluciones modificatorias para esta norma (consultado 07-dic-2026) y la compilación CNBV solo indica "Publicadas en el DOF el 28 de enero de 2021" | https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021 · https://www.cnbv.gob.mx/Normatividad/Disposiciones%20aplicables%20a%20las%20instituciones%20de%20fondos%20de%20pago%20electr%C3%B3nico%20a%20que%20se%20refieren%20los%20art%C3%ADculos%2048,%20segundo%20p%C3%A1rrafo;%2054,%20primer%20p%C3%A1rrafo%20y%2056,%20primer.pdf |
| Disposiciones de carácter general aplicables a las instituciones de tecnología financiera (**CUITF**). Sus capítulos de seguridad, medios electrónicos y terceros (Título Tercero, Caps. VI-VIII, arts. 63-88) aplican **solo a instituciones de financiamiento colectivo (IFC)**; para IFPE son relevantes en este dominio los reportes regulatorios (Título Cuarto). | CNBV | 10-sep-2018 | 6-jul-2026 (reformas: 25-mar-2019, 15-dic-2021, 20-ene-2023, 2-sep-2024, 24-jul-2025, 9-sep-2025 y 6-jul-2026, según la compilación CNBV) | https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf |
| Resolución que modifica las Disposiciones de carácter general aplicables a las Instituciones de Tecnología Financiera (1ª reforma). Adiciona seguridad de la información, medios electrónicos (incl. cierre de sesión a 5 min, art. 75) y terceros **para IFC**, y el Título Cuarto de reportes regulatorios (IFC e IFPE). | CNBV | 25-mar-2019 (vigor: día siguiente, 26-mar-2019; Título Cuarto: 1-ene-2020; art. 97: 1-sep-2020) | N/A (es la propia reforma) | https://dof.gob.mx/nota_detalle.php?codigo=5555030&fecha=25/03/2019 |
| Ley para Regular las Instituciones de Tecnología Financiera (**LRITF**), arts. 48, 54 y 56 (fundamento) | Congreso de la Unión | 9-mar-2018 | 14-nov-2025 (compilación CNBV; reformas 20-may-2021, 24-ene-2024, 14-nov-2025) | https://www.cnbv.gob.mx/Normatividad/Ley%20para%20Regular%20las%20Instituciones%20de%20Tecnolog%C3%ADa%20Financiera.pdf |
| Disposiciones de carácter general relativas a las interfaces de programación de aplicaciones informáticas estandarizadas a que hace referencia la LRITF (**DCG APIs**) | CNBV | 4-jun-2020 (vigor: día siguiente) | Sin reformas (el portal CNBV no lista resoluciones modificatorias) | https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20relativas%20a%20las%20interfaces%20de%20programaci%C3%B3n%20de%20aplicaciones%20inform%C3%A1ticas%20estandarizadas%20a%20que%20hace%20referencia%20la%20Ley%20para%20Regular%20las%20Instituciones%20de%20Tecnolog%C3%ADa%20Financiera.pdf |

Las DIFPE definen los términos que usa este catálogo (art. 1): **Canal de Instrucción**, que es la app, la web, el centro de atención telefónica o la TPV mediante los que el Cliente opera. **Identificador de Cliente** es, por ejemplo, el teléfono, el correo o el número de tarjeta. **Factor de Autenticación** abarca las 3 categorías del art. 5. **Información Personal** es la conjunción de nombre, apellidos y otro dato que identifique, como domicilio, teléfono o correo. **Información Sensible** suma a la anterior el Identificador, los números de cuenta y de tarjeta, la información de operaciones previas, la información que permita autenticar y otros datos financieros. **Usuario de la Infraestructura Tecnológica** es el empleado o componente con acceso interno y nunca el Cliente. **Sesión**, **Incidente de Seguridad** y **Contingencia Operativa** también se definen en ese artículo.

## Requisitos

### REG-SEG-01 · Marco aplicable a IFPE: DIFPE, no el Título Tercero de la CUITF
- **Norma:** Ley para Regular las Instituciones de Tecnología Financiera (Congreso de la Unión); DIFPE (CNBV y Banxico); CUITF (CNBV)
- **Artículo:** LRITF art. 48, segundo párrafo; art. 54, primer párrafo; art. 56, primer y segundo párrafos. DIFPE, Transitorios PRIMERO a TERCERO. CUITF, Título Tercero ("De las instituciones de financiamiento colectivo"), Caps. VI-VIII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.cnbv.gob.mx/Normatividad/Ley%20para%20Regular%20las%20Instituciones%20de%20Tecnolog%C3%ADa%20Financiera.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** En una IFPE, la seguridad de la información, los medios electrónicos y la autenticación, la continuidad operativa y la contratación de terceros se rigen por las disposiciones **conjuntas** CNBV-Banxico (DIFPE). Los arts. 63-88 de la CUITF, adicionados el 25-mar-2019, regulan solo a las IFC. Equivalencias para no confundirse: el inicio de sesión es CUITF art. 70 para IFC y DIFPE art. 7 para IFPE. El cierre de sesión es CUITF art. 75 para IFC y DIFPE art. 11 para IFPE. El art. 97 de la CUITF trata de la revelación de información al público de las IFC (en vigor desde el 1-sep-2020) y no tiene relación con la sesión. Plazos de entrada en vigor de las DIFPE: la norma en general a los 90 días naturales de su publicación; el art. 15, 6 meses después; los arts. 16 y 17, 9 meses después. Este archivo cubre las DIFPE salvo la contratación por canal (arts. 2-3) y los terceros, la nube y los comisionistas (Cap. V, arts. 44-55, que incluye el art. 50 de nube y el Anexo 7), que están en otro archivo del catálogo.
- **Texto literal:** LRITF art. 48: "Tratándose de instituciones de fondos de pago electrónico, la CNBV y el Banco de México emitirán conjuntamente disposiciones de carácter general en materia de seguridad de la información, incluyendo las políticas de confidencialidad y registro de cuentas sobre movimientos transaccionales, el uso de medios electrónicos, ópticos o de cualquier otra tecnología, sistemas automatizados de procesamiento de datos y redes de telecomunicaciones, ya sean privados o públicos y continuidad operativa."
- **Aplica a:** Legal, FE, BE, Mobile, Operación
- **Verificación FE:** Si un ticket, ADR, PR o checklist justifica un control de una IFPE con "CUITF art. 70/75/97" o con "Disposiciones Fintech art. X" del Título Tercero, se marca como referencia normativa incorrecta y se remapea a DIFPE. Las constantes de configuración (timeouts, intentos, TTL de OTP) deben trazarse a los artículos de DIFPE.
- **Verificación BE:** Lo mismo aplica a políticas, parámetros de seguridad y matrices de controles del backend. Ningún parámetro puede ser más laxo que DIFPE sin un oficio de autorización conjunta CNBV-Banxico.
- **Evidencia para auditoría:** Matriz de cumplimiento DIFPE por artículo (control, dueño, evidencia) y oficios de autorización vigentes, si los hay.

### REG-SEG-02 · Notificación de cargos (transferencias y retiros) en un máximo de 5 segundos
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 4, primer párrafo y fracción I; tercer párrafo (medios de disposición) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Cuando por un canal se ejecuten transferencias o entregas de dinero con cargo a la cuenta, se notifica al cliente por los medios pactados en un máximo de 5 segundos. Aplica cuando el acumulado diario supera 60 UDI o cuando una operación individual supera 25 UDI. Si la IFPE emite medios de disposición (por ejemplo, tarjetas), se notifica al cliente y también al titular del medio.
- **Texto literal:** "deberán notificar a sus respectivos Clientes, por los medios pactados con ellos y en un periodo no mayor a cinco segundos (...) I. Transferencias y entrega de cantidades de dinero derivado del cargo a la Cuenta del Cliente de que se trate, a partir de que el monto acumulado diario de las Operaciones realizadas supere el equivalente en moneda nacional a 60 UDI's, o bien, cuando cada una en lo individual supere el equivalente en moneda nacional a 25 UDI's."
- **Aplica a:** BE, Mobile, FE, Operación
- **Verificación FE:** La app o web permite registrar y consultar los medios de notificación pactados (push, SMS, correo). Las notificaciones push no se suprimen por configuración local de la app sin el flujo de REG-SEG-05.
- **Verificación BE:** La notificación se dispara por evento al confirmar el cargo en el ledger, no por lote ni cron. Debe haber métrica del tiempo de cargo a entrega al proveedor (p95/p99 ≤ 5 s) con alerta. Un acumulador diario por cliente en UDI usa el valor UDI del día, actualizado de fuente oficial, y los umbrales 25/60 UDI son parametrizables. Notificar todos los cargos sin umbral también cumple. Se requieren reintentos y fallback de canal, y un registro del envío con id de operación, canal, timestamp y estatus.
- **Evidencia para auditoría:** Métricas de latencia de notificación, muestra de operaciones con su notificación y configuración de umbrales y valor UDI.

### REG-SEG-03 · Notificación de cambios de medio de notificación, contratación de servicios y cambios en factores
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 4, fracciones II, III y IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se notifica en un máximo de 5 segundos: (II) el alta o modificación del medio de notificación, enviando el aviso **al medio anterior y al nuevo**; (III) la contratación de otro servicio por canales; (IV) la desactivación, bloqueo, reactivación y modificación de Factores de Autenticación.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Tras cambiar teléfono, correo o push token, o tras cambiar contraseña o NIP, reiniciar o vincular dispositivo, la UI confirma que se notificó y no ofrece opción de omitir el aviso.
- **Verificación BE:** El cambio de medio de notificación envía dos notificaciones, una al valor anterior y otra al nuevo, ambas antes de dar por cerrado el cambio. Los eventos de bloqueo temporal y permanente por intentos (REG-SEG-18), desbloqueo, reset y cambio de factor generan notificación. Hay pruebas de integración que verifican el disparo para cada evento.
- **Evidencia para auditoría:** Bitácora de notificaciones por tipo de evento con timestamps.

### REG-SEG-04 · Las notificaciones no incluyen Información Personal ni Sensible
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 4, segundo párrafo; art. 1 (definiciones de Información Personal e Información Sensible) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Las notificaciones del art. 4 no deben contener Información Personal ni Información Sensible del cliente. El cliente puede elegir recibir el saldo.
- **Aplica a:** BE, Contenido/Marca, Mobile
- **Verificación FE:** Las plantillas de push y SMS mostradas en app o web no incluyen nombre completo, CLABE, número de cuenta o tarjeta completos, nombre del receptor ni datos de autenticación. El saldo solo aparece si el cliente lo activó. ⚠️ No está validado si mostrar los últimos 4 dígitos enmascarados se considera "número de cuenta/tarjeta"; hay que validarlo con Cumplimiento.
- **Verificación BE:** Las plantillas de notificación (SMS, push, email) se revisan contra una lista de campos prohibidos y hay tests que fallan si se interpolan `fullName`, `clabe`, `accountNumber`, `cardNumber`, `beneficiaryName`, OTP o contraseñas. La preferencia "incluir saldo" es opt-in por cliente.
- **Evidencia para auditoría:** Catálogo de plantillas aprobadas por Cumplimiento y pruebas automatizadas.

### REG-SEG-05 · Deshabilitar notificaciones solo con solicitud autenticada y aviso previo de riesgos
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 4, cuarto párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Las notificaciones de las fracciones I a IV pueden deshabilitarse solo por solicitud expresa del cliente, obtenida mediante la autenticación del art. 7, y después de informarle los riesgos.
- **Aplica a:** FE, Mobile, BE, Contenido/Marca
- **Verificación FE:** El interruptor para desactivar notificaciones muestra antes un texto de riesgos y pide autenticación. No existen notificaciones desactivadas por defecto.
- **Verificación BE:** El endpoint de preferencias rechaza la desactivación sin una autenticación reciente y registra la evidencia de consentimiento y de riesgos mostrados (versión del texto). Las notificaciones de seguridad no pueden apagarse por defaults del backend.
- **Evidencia para auditoría:** Registros de solicitudes de deshabilitación con evidencia de autenticación y del texto de riesgos.

### REG-SEG-06 · Contraseñas como Factor de Autenticación: composición mínima
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 5, fracción I, inciso a), numerales 1 y 2 (el texto oficial numera los sub-incisos "i), i)., ii)., iv)") y penúltimo párrafo de la fracción I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La contraseña tiene al menos 6 caracteres y debe incluir caracteres alfanuméricos. No puede ser el Identificador de Cliente ni la denominación o marca de la IFPE, y no puede tener más de 3 caracteres idénticos consecutivos ni más de 3 caracteres numéricos o alfabéticos secuenciales. El cliente debe poder cambiarla cuando quiera.
- **Texto literal:** "1. Deberá estar compuesta, al menos, por seis caracteres consecutivos e incluir caracteres alfanuméricos. 2. En ningún caso, se podrá utilizar como contraseñas, la información siguiente: i) El Identificador de Cliente. i). La denominación o marca comercial de la institución de fondos de pago electrónico. ii). Más de tres caracteres idénticos en forma consecutiva. iv) Más de tres caracteres numéricos o alfabéticos en forma secuencial."
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** La validación en cliente (web y móvil) aplica `minLength >= 6`, exige letras y dígitos, rechaza 4 o más caracteres iguales seguidos (p. ej. `aaaa`, `1111`), rechaza 4 o más secuenciales (p. ej. `1234`, `abcd`, `4321`), rechaza contraseñas que contengan el identificador del usuario (teléfono o correo) y rechaza la marca de la IFPE. Los mensajes de error deben ser claros. ⚠️ Un NIP de app solo numérico (p. ej. 6 dígitos) probablemente no cumple "incluir caracteres alfanuméricos"; hay que validar con Cumplimiento o tramitar autorización (art. 6).
- **Verificación BE:** El servidor repite **las mismas reglas** y no confía solo en el FE. Hay tests unitarios por regla (secuencias ascendentes y descendentes, repetidos, identificador, marca) y un endpoint de cambio de contraseña disponible para el cliente.
- **Evidencia para auditoría:** Código del validador, casos de prueba y política de contraseñas aprobada.

### REG-SEG-07 · Cuestionarios como factor (centro de atención, chat, agentes automatizados)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 5, fracción I, inciso b), numerales 1-3, y último párrafo de la fracción I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Los cuestionarios tienen al menos 3 preguntas abiertas, con una adicional permitida si una respuesta es incorrecta. Cada medio usa un conjunto distinto, con solo una pregunta repetida entre medios, y las preguntas se presentan en orden aleatorio. Las respuestas no pueden ser datos visibles en el canal, y las respuestas de 2 o más preguntas no pueden enviarse al cliente por el mismo canal. La validación es automatizada, sin que el operador vea las respuestas. Un cuestionario solo sirve para desbloquear factores si se combina con un segundo factor distinto.
- **Aplica a:** BE, Operación (call center), FE (chatbot)
- **Verificación FE:** Un chatbot o IVR que autentique no muestra al agente humano las respuestas esperadas y no muestra en pantalla datos que sean respuesta de preguntas.
- **Verificación BE:** El servicio de cuestionarios almacena el banco de preguntas por medio, selecciona al azar, compara respuestas en el servidor (idealmente contra hashes) y no expone respuestas por API al CRM. El desbloqueo por cuestionario exige además un segundo factor (p. ej. OTP).
- **Evidencia para auditoría:** Configuración de bancos de preguntas por medio y logs de validación.

### REG-SEG-08 · OTP y factores de posesión (dispositivo)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 5, fracción II, incisos a), b) y c), y su último párrafo; art. 5, párrafo final (independencia de factores) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La información generada o recibida en un dispositivo que solo posee el cliente (OTP, token, app autenticadora, llaves criptográficas de vinculación de dispositivo) no debe poder duplicarse ni alterarse. Debe ser dinámica, de un solo uso y con **vigencia máxima de 2 minutos**, salvo un OTP ligado a los datos de la operación, que solo sirve para esa operación. Nadie de la IFPE ni terceros pueden conocerla antes de generarse. Dos factores son independientes si vulnerar uno no compromete al otro.
- **Texto literal:** "b) Sea información dinámica que no pueda ser utilizada en más de una ocasión con una vigencia que no podrá ser mayor a dos minutos"
- **Aplica a:** BE, Mobile, FE
- **Verificación FE:** El input de OTP no persiste el valor (sin autocompletado de historial, sin guardar en storage) y la UI muestra la expiración en 2 minutos o menos. Para vincular dispositivo, el móvil genera el par de llaves en Secure Enclave o Android Keystore, marcado como no exportable.
- **Verificación BE:** El TTL del OTP es de 120 s o menos (revisar constantes `OTP_TTL`, `expiresIn`). El OTP se invalida tras usarse o validarse una vez (marca atómica de consumido) y se genera con CSPRNG. Su valor no se registra en logs ni se expone a operadores o CRM. En TOTP, la ventana de tolerancia no extiende la vigencia efectiva por encima de 2 min. En OTP transaccional, el OTP se liga al hash de los datos de la operación (monto, destino) y se rechaza si cambian.
- **Evidencia para auditoría:** Configuración de TTL, pruebas de reutilización y expiración, y diseño criptográfico de la vinculación de dispositivo.

### REG-SEG-09 · Biometría como Factor de Autenticación: requiere autorización previa CNBV-Banxico
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 5, fracción III; art. 6 (todos sus párrafos) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Usar características biométricas del cliente (huella, rostro, iris, voz) como Factor de Autenticación requiere **autorización previa de la CNBV y del Banco de México**. La solicitud incluye el proceso aprobado por el Órgano de Administración, los medios de transmisión y resguardo, y evidencia de pruebas controladas. La información transmitida debe ser distinta en cada autenticación (estampas de tiempo, números aleatorios, contadores) para impedir reúso. Las variantes de los factores de las fracciones I y II también pueden autorizarse por esta vía.
- **Aplica a:** Mobile, BE, Legal
- **Verificación FE:** Si la app usa Face ID, Touch ID o BiometricPrompt **como factor ante la IFPE**, debe existir oficio de autorización. ⚠️ Hay que validar con Cumplimiento si el uso de la biometría local del SO solo para desbloquear una llave criptográfica del dispositivo (factor de posesión, fr. II) también requiere autorización. Sin oficio, la biometría no debe sustituir a otro factor en los conteos de REG-SEG-10 y REG-SEG-11.
- **Verificación BE:** Si el servidor recibe aserciones biométricas, valida nonce o desafío del servidor, timestamp y contador, y rechaza repeticiones (anti-replay).
- **Evidencia para auditoría:** Oficio de autorización conjunta, evidencia de pruebas controladas y aprobación del Órgano de Administración.

### REG-SEG-10 · Acceso al canal: Identificador de Cliente único + 1 factor, con evidencia de la autenticación
- **Norma:** DIFPE (CNBV y Banxico); LRITF (Congreso de la Unión)
- **Artículo:** DIFPE art. 7 (fracciones I-II, segundo y tercer párrafos); art. 29, fracción IV; LRITF art. 56, tercer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Para acceder a un canal se validan, como mínimo, el Identificador de Cliente y un Factor de Autenticación. El Identificador es único por cliente y se asocia a todas sus operaciones. La IFPE guarda evidencia de la autenticación. Las formas de autenticación que cumplen la norma tienen el mismo valor probatorio que la firma autógrafa (LRITF art. 56), lo que vuelve crítica esa evidencia.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** No hay rutas de operación accesibles sin autenticación (guards o middleware de rutas). El deep linking a pantallas transaccionales exige sesión válida.
- **Verificación BE:** Hay una restricción de unicidad del identificador (índice único) y cada operación persiste `customerId` o identificador, `sessionId`, canal y tipo de factor usado. Se guarda un registro de autenticación (resultado, factor, timestamp, IP o dispositivo) con retención de al menos 180 días (REG-SEG-40). Ningún endpoint transaccional acepta llamadas sin sesión autenticada.
- **Evidencia para auditoría:** Esquema de datos, logs de autenticación ligados a operaciones y pruebas de acceso no autenticado.

### REG-SEG-11 · Operaciones que exigen dos factores independientes (step-up)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 8, fracciones I a IV, segundo y tercer párrafos; LRITF art. 29, séptimo párrafo (beneficiarios) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se piden **dos factores independientes** cada vez que el cliente: (I) da de alta, baja o modifica a los **beneficiarios de la cuenta**, es decir, las personas designadas para el caso de fallecimiento según LRITF art. 29 y **no** cuentas destino; (II) cambia Factores de Autenticación; (III) solicita estados de cuenta; (IV) da de alta o modifica el medio de notificación. El factor usado al iniciar sesión puede contar como uno de los dos. Las DIFPE **no** exigen 2 factores por transferencia ni regulan el registro de cuentas destino o periodos de espera; esos temas pueden estar en la normativa de Banxico (Circular 12/2018), fuera de este dominio.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Los flujos de beneficiarios, cambio de contraseña, NIP o dispositivo, descarga o solicitud de estado de cuenta y cambio de teléfono o correo de notificación piden un segundo factor (p. ej. OTP) distinto e independiente del primero. Si el login usó un OTP por SMS, el step-up no puede ser otro OTP al mismo SMS sin evaluar su independencia.
- **Verificación BE:** El middleware de step-up se aplica a esos endpoints (p. ej. `PUT /beneficiaries`, `POST /auth/factors`, `GET /statements/*`, `PUT /notification-channel`) y verifica la frescura del segundo factor y que su tipo sea distinto al primero. Se registran ambos factores en la bitácora (REG-SEG-40). Los endpoints de descarga de estados de cuenta no deben ser accesibles solo con el token de sesión.
- **Evidencia para auditoría:** Matriz endpoint-nivel de autenticación, pruebas negativas y logs con ambos factores.

### REG-SEG-12 · Ciclo de vida de factores: entrega, desbloqueo, restablecimiento y contraseñas temporales
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 9, primer y segundo párrafos; art. 12, fracción III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Solo el cliente recibe, activa, conoce, desbloquea y restablece sus factores. Si la IFPE genera una contraseña en un restablecimiento, el cliente debe cambiarla inmediatamente después de iniciar sesión y antes de cualquier operación, y la nueva debe ser distinta de la generada. Los restablecimientos no deben comprometer Información Personal o Sensible.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:** Tras entrar con una contraseña temporal, la app fuerza la pantalla de cambio y bloquea cualquier otra navegación. El flujo de "olvidé mi contraseña" no revela si el identificador existe ni muestra datos personales.
- **Verificación BE:** La bandera `mustChangePassword` se aplica en el servidor y rechaza operaciones hasta el cambio. Se valida que la nueva contraseña sea distinta de la temporal. Los enlaces o códigos de reset son de un solo uso y expiran. El personal de soporte no tiene endpoint para fijar o ver la contraseña de un cliente.
- **Evidencia para auditoría:** Procedimiento de restablecimiento, pruebas del bloqueo hasta el cambio y logs.

### REG-SEG-13 · Reconocimiento de la institución antes de autenticarse (anti-phishing)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 10, fracción I, incisos a) y b) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Antes de que el cliente ingrese su factor, se le muestra información personalizada que le permita verificar que es la IFPE real. Puede ser información que el cliente conoce o convino (nombre, alias, imagen) o verificable por un medio pactado.
- **Aplica a:** FE, Mobile, BE, Contenido/Marca
- **Verificación FE:** El login es de dos pasos: primero el identificador y luego la imagen o frase de seguridad o alias elegido por el cliente; la contraseña se pide después. En la app vinculada, se muestra el alias del cliente antes de pedir NIP o contraseña. La UI permite configurar la imagen o frase.
- **Verificación BE:** Hay un endpoint que devuelve el elemento anti-phishing por identificador, con rate limiting y sin revelar existencia de cuentas más allá de lo necesario. El elemento se almacena por cliente.
- **Evidencia para auditoría:** Capturas del flujo y configuración del elemento personalizado.

### REG-SEG-14 · Mostrar fecha y hora del último acceso y nombre del cliente al entrar
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 10, fracción II, incisos a) y b), y último párrafo (excepción TPV) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Al acceder al canal se muestra, como mínimo, la fecha y hora del último acceso a **ese** canal, así como el nombre y apellido del cliente. No aplica a canales sin interacción previa, como las terminales punto de venta.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** El home o dashboard posterior al login muestra "Último acceso: dd/mm/aaaa hh:mm" y el nombre y apellido.
- **Verificación BE:** Se persiste `lastAccessAt` **por canal** (web y app por separado) y se devuelve el acceso **anterior** al actual, no el que acaba de ocurrir.
- **Evidencia para auditoría:** Capturas y modelo de datos del último acceso por canal.

### REG-SEG-15 · Cierre automático de sesión por inactividad de más de 5 minutos, informando el motivo
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 11, fracción I, inciso a), y último párrafo del art. 11 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La sesión termina inmediata y automáticamente cuando hay inactividad de **más de 5 minutos** y se informa al cliente el motivo. Para usar parámetros distintos hace falta autorización previa de Banxico y CNBV. Para IFPE este es el artículo aplicable. El art. 75, fr. I, a) de la CUITF (DOF 25-mar-2019, en vigor el 26-mar-2019) es el equivalente para IFC. Los arts. 70 y 97 de la CUITF no regulan el cierre por inactividad. La norma exige informar el motivo; no exige un aviso previo de expiración.
- **Texto literal:** "I. Dar por terminada inmediatamente la Sesión en forma automática e informar al Cliente el motivo en cualquiera de los siguientes casos: a) Cuando exista inactividad por más de 5 minutos." / "En el caso en que la institución de fondos de pago electrónico pretenda establecer parámetros distintos a los establecidos en este artículo, deberá obtener previamente la autorización del Banco de México y de la CNBV."
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** El timer de inactividad es de 300 000 ms o menos (buscar `idleTimeout`, `SESSION_TIMEOUT`, `inactivity`) y se reinicia solo con interacción real del usuario (tecla, click, touch, scroll), nunca con polling, websockets ni refresh silencioso. Al expirar se invoca logout, se limpian tokens y storage y se redirige mostrando un mensaje visible del motivo (p. ej. "Tu sesión se cerró por inactividad"). En móvil, el tiempo en background cuenta como inactividad: se calcula con timestamps al volver a foreground, no con `setTimeout`. En web, las pestañas se sincronizan (BroadcastChannel o evento `storage`). Un modal de "¿sigues ahí?" es opcional y no debe extender la sesión sin acción del usuario.
- **Verificación BE:** El idle timeout se aplica **en el servidor**: expiración deslizante de 5 min o menos en el store de sesión o refresh token, o access token con TTL de 5 min o menos sin renovación automática por llamadas de fondo. Las peticiones de heartbeat, polling o notificaciones no renuevan la actividad (marcar endpoints "no-touch"). Tras expirar, el servidor responde con un código de motivo (p. ej. `SESSION_EXPIRED_INACTIVITY`) para que el FE lo comunique, y registra el cierre con su motivo.
- **Evidencia para auditoría:** Constantes de configuración FE y BE, pruebas automatizadas (inactividad de 5 min 1 s implica sesión cerrada) y logs de cierre por motivo.

### REG-SEG-16 · Cierre de sesión por cambios en parámetros de comunicación (posible robo de sesión)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 11, fracción I, inciso b) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Si durante una sesión cambian parámetros relevantes que hagan inferir un robo de sesión (identificación del canal o dispositivo, rango de IP, ubicación geográfica, etc.), la sesión termina de inmediato y se informa el motivo al cliente.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Ante el código de motivo correspondiente se cierra la sesión y se muestra el mensaje. Se envía un identificador estable de dispositivo o instalación en cada petición.
- **Verificación BE:** La sesión queda ligada a la huella de dispositivo o instalación, al rango de IP o ASN y a la geolocalización aproximada. Un cambio relevante a mitad de sesión la invalida (revocar token) y registra el evento. Las reglas son parametrizables y están documentadas (qué cambio de rango o país dispara el cierre).
- **Evidencia para auditoría:** Reglas configuradas, pruebas y logs de sesiones terminadas por este motivo.

### REG-SEG-17 · Prohibición de sesiones simultáneas en el mismo canal
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 11, fracción II, primer enunciado — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se impide el acceso simultáneo en un mismo Canal de Instrucción con el mismo Identificador de Cliente y se avisa al cliente.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** Si ya existe una sesión activa, la UI informa al usuario ("Ya tienes una sesión activa…") según la estrategia elegida: rechazar la nueva o cerrar la anterior. La norma dice "impedir el acceso"; ⚠️ hay que validar con Cumplimiento si cerrar la sesión anterior y permitir la nueva satisface el requisito.
- **Verificación BE:** El store de sesiones permite una sola sesión activa por `(identificador, canal)`, verificada en el login de forma atómica, y emite una notificación al cliente por los medios pactados. Web y app son canales distintos.
- **Evidencia para auditoría:** Pruebas de doble login, logs y notificaciones emitidas.

### REG-SEG-18 · Bloqueo por intentos fallidos: 3 intentos, 10 minutos, 1 intento más y luego bloqueo permanente
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 11, fracción II (primer y segundo párrafos) y último párrafo; art. 9 (desbloqueo); art. 4, fracción IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se detectan los intentos con factores incorrectos. Al exceder 3 intentos fallidos consecutivos, el factor se bloquea 10 minutos y se notifica al cliente. Pasado ese tiempo hay un intento más; si falla, el bloqueo es permanente hasta el proceso de desbloqueo del art. 9, también notificado. Usar otros parámetros requiere autorización previa de Banxico y CNBV.
- **Texto literal:** "en caso de exceder tres intentos de acceso fallidos consecutivos, se deberá restringir temporalmente el acceso al Canal de Instrucción de que se trate, bloqueando el Factor de Autenticación del Cliente por un lapso de diez minutos, debiendo notificar al Cliente sobre dicho bloqueo por los medios pactados previamente con este." / "Transcurridos los diez minutos indicados en el párrafo anterior, el Cliente podrá tener un intento más para acceder al Canal de Instrucción y, en caso de que se ingrese un Factor de Autenticación incorrecto, dicho Factor de Autenticación se bloqueará de manera permanente hasta que el Cliente realice el proceso de desbloqueo al que hace referencia el artículo 9 de estas Disposiciones."
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** El FE muestra el estado (temporal o permanente) y la ruta de desbloqueo, pero no implementa el conteo solo en cliente. No muestra cuántos intentos quedan si eso facilita ataques; esto es opcional.
- **Verificación BE:** El contador se lleva en el servidor por cliente y factor, de intentos **consecutivos** (se reinicia con un éxito). Hay estados `TEMP_LOCKED` con `lockedUntil = now + 10 min` y `PERM_LOCKED`, y tras el temporal se permite exactamente 1 intento. Cada bloqueo emite una notificación (REG-SEG-03). ⚠️ "Exceder tres" puede leerse como bloqueo en el 4.º fallo; si se elige bloquear en el 3.º, hay que documentar el criterio con Cumplimiento, porque cualquier "parámetro distinto" requiere autorización. Los valores se parametrizan con 3 intentos y 10 min. El bloqueo también aplica a los endpoints de OTP y step-up.
- **Evidencia para auditoría:** Pruebas de la secuencia completa, configuración y notificaciones de bloqueo.

### REG-SEG-19 · Aviso al salir hacia servicios de terceros mediante enlaces
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 11, fracción III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Si se ofrecen servicios de terceros mediante enlaces, se comunica al cliente que entrará a otro enlace cuya seguridad no depende de la IFPE ni es su responsabilidad.
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** Los enlaces externos dentro de la sesión (marketplace, pagos de servicios de terceros, webviews de partners) muestran un intersticial con la leyenda antes de abrir. Hay que buscar `target="_blank"`, `Linking.openURL` y webviews hacia dominios no propios.
- **Verificación BE:** N/A (salvo un catálogo de dominios aliados configurado en el backend).
- **Evidencia para auditoría:** Capturas del aviso e inventario de enlaces a terceros.

### REG-SEG-20 · Ocultamiento de credenciales, independencia de factores e invalidación al cancelar
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 12, fracciones I a IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se impide la lectura o presentación en el canal de la información de identificación y autenticación que proporciona el cliente. Cuando haya 2 o más factores, deben ser independientes. Los factores se restablecen sin comprometer Información Personal o Sensible y se invalidan cuando se cancela el servicio o el cliente deja de serlo.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Contraseña, NIP, OTP y respuestas usan inputs enmascarados (`type="password"`, `secureTextEntry`) y no se reflejan en URL, analytics ni logs de consola. En Android, las pantallas de autenticación usan `FLAG_SECURE`; en iOS se protege el snapshot del app switcher. No se guardan en `localStorage`. ⚠️ Hay que validar si el Identificador también debe enmascararse.
- **Verificación BE:** Los logs, APM y trazas redactan campos de credenciales (`password`, `pin`, `otp`, `answer`). Existe un proceso de baja que revoca todos los factores, sesiones y tokens de dispositivo del cliente y del servicio cancelado.
- **Evidencia para auditoría:** Revisión de logs (muestra sin credenciales), pruebas de baja y configuración de redacción.

### REG-SEG-21 · Almacenamiento irreversible de factores de autenticación
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 13, fracciones I y II — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La información de los factores solo puede almacenarse con protocolos criptográficamente seguros que impidan obtener el original a partir de lo almacenado y que distintos datos produzcan el mismo resultado almacenado.
- **Texto literal:** "únicamente podrán almacenar información relativa a los Factores de Autenticación (...) cuando dicho almacenamiento se realice bajo protocolos criptográficamente seguros y no sea posible que: I. Se obtenga la información original de los Factores de Autenticación a partir de la información almacenada. II. Distintos conjuntos de datos generen la misma información almacenada."
- **Aplica a:** BE, Mobile
- **Verificación FE:** El móvil no guarda contraseñas ni NIP en claro; usa Keychain o Keystore solo para llaves o tokens, nunca para la contraseña del usuario.
- **Verificación BE:** Contraseñas, NIP y respuestas de cuestionario se guardan con hash fuerte con sal (Argon2id, bcrypt, scrypt o PBKDF2 con parámetros actuales). No se usa cifrado reversible, MD5, SHA-1 ni SHA-256 sin sal. Los OTP se almacenan como hash o se validan sin persistirlos. ⚠️ Los secretos compartidos (semillas TOTP) necesitan almacenamiento recuperable, lo que choca con la fr. I; hay que validar con Cumplimiento (alternativas: HSM o vinculación con llave pública del dispositivo).
- **Evidencia para auditoría:** Esquema de BD, código de hashing y parámetros.

### REG-SEG-22 · Desactivación y reactivación temporal de operaciones por el propio cliente
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 14, párrafos primero a tercero — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** El cliente puede desactivar temporalmente, en cualquier momento, la realización de operaciones o servicios por los canales pactados, con al menos un factor, y reactivarlos con al menos un factor. Tras reactivar, el acceso sigue el art. 7.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Hay una opción visible tipo "Bloquear operaciones" o "Pausar cuenta" que pide un factor, y una opción equivalente para reactivar.
- **Verificación BE:** La bandera `operationsDisabled` por cliente o servicio se valida en **todos** los endpoints transaccionales y de medios de disposición. Los cambios de estado quedan auditados y notificados.
- **Evidencia para auditoría:** Pruebas de operación rechazada con el servicio desactivado y logs.

### REG-SEG-23 · Segregación de redes y de ambientes productivos, de desarrollo y de pruebas
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 15, fracción I; Transitorio SEGUNDO (6 meses) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Las redes se segregan de forma lógica o lógica y física por función o tipo de dato, **incluyendo la separación de ambientes productivos de los de desarrollo y pruebas**. Se usan controles perimetrales que solo permitan tráfico autorizado, y zonas seguras o DMZ para los servicios críticos con enlaces externos (pagos, cifrado, autorizadores).
- **Aplica a:** BE, Operación
- **Verificación FE:** El build de producción no apunta a endpoints de dev o QA. Las variables de entorno (`.env.production`) están separadas y no contienen secretos.
- **Verificación BE:** El IaC (Terraform, CloudFormation, Helm) tiene cuentas, proyectos o VPC separados por ambiente. No hay peering abierto entre prod y no-prod, ni datos de producción en ambientes no productivos (o se usan datos enmascarados). Los security groups y NACL son de mínimo tráfico. Los servicios de pagos (conector SPEI, autorizador, HSM) están en subredes privadas.
- **Evidencia para auditoría:** Diagramas de red, IaC y reglas de firewall.

### REG-SEG-24 · Configuración segura y principio de mínimo privilegio
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 15, fracción II — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Cada componente tiene una configuración segura que cubre puertos y servicios, conexiones entrantes y salientes, permisos de mínimo privilegio, medios extraíbles, listas de acceso, actualizaciones del fabricante y cambio de parámetros de fábrica.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A (salvo cabeceras y configuración del servidor web: sin listado de directorios ni banners de versión).
- **Verificación BE:** Hay hardening de contenedores (usuario no root, imagen mínima, sin puertos de debug). Los roles IAM y de BD son de mínimo privilegio, sin `*:*` ni credenciales por defecto. Las dependencias y las imágenes base están actualizadas y escaneadas.
- **Evidencia para auditoría:** Baselines de configuración segura (relacionadas con los indicadores KRI0003 y KRI0004 del Anexo 1), reportes de cumplimiento de configuración y políticas IAM.

### REG-SEG-25 · Protección de aplicaciones contra ataques (inyección, manipulación de sesión, fuga de información, escalamiento)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 15, fracción III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Las aplicaciones, propias y de terceros, tienen mecanismos que las protegen durante su ejecución contra inyección de código, manipulación de la sesión, fuga de información y alteración de privilegios de acceso, entre otros.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Se previene XSS (no usar `dangerouslySetInnerHTML` ni `innerHTML` con datos de usuario) y hay CSP, cookies `HttpOnly`/`Secure`/`SameSite` y protección CSRF. No hay tokens en URL. En móvil se aplican detección de root o jailbreak, anti-tampering y certificate pinning según el riesgo, y no se guardan datos sensibles en logs ni en caché.
- **Verificación BE:** Se usan queries parametrizadas o un ORM sin concatenación. La autorización se hace a nivel de objeto (validar que el `accountId` pertenece al usuario, contra BOLA/IDOR). Los mensajes de error no exponen stack traces. Hay rate limiting y la rotación del id de sesión ocurre en el login.
- **Evidencia para auditoría:** Resultados de SAST y DAST y del pentest (REG-SEG-46), y checklist OWASP ASVS/MASVS como referencia técnica (no normativa).

### REG-SEG-26 · Cifrado de Información Personal y Sensible, imágenes de identificaciones y biometría
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 16, primer párrafo; Transitorio TERCERO (9 meses); art. 51, fracción V, inciso b) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se cifra la Información Personal y la Sensible recibida, generada, almacenada o transmitida, en infraestructura propia **o de terceros**, junto con las imágenes de identificaciones oficiales y la información biométrica del onboarding KYC. Los datos de operaciones pueden quedar sin cifrar solo si están en tablas o repositorios separados del resto de la PI/SI y con mecanismos que impidan su disociación o acceso no autorizado.
- **Texto literal:** "En el caso de la Información Sensible, se exceptúa del cifrado la información relativa a las Operaciones, siempre y cuando dicha información esté almacenada en tablas o repositorios distintos a los utilizados para almacenar el resto de la Información Personal e Información Sensible, y se cuente con mecanismos de seguridad que permitan su disociación y eviten el acceso a dicha información, en caso de no estar autorizado para ello."
- **Aplica a:** BE, Mobile, FE, Operación
- **Verificación FE:** Las imágenes de INE o pasaporte y las selfies o pruebas de vida del onboarding no se guardan en galería, caché ni storage del dispositivo y se envían solo por TLS (REG-SEG-34). Los SDK de analytics o crash reporting no capturan pantallas con PI.
- **Verificación BE:** Hay cifrado en reposo en BD, buckets y backups, y cifrado a nivel de campo o columna para PI/SI (CURP, RFC, teléfono, correo, domicilio, cuenta/CLABE, tarjeta). Los buckets de documentos KYC están cifrados con KMS y son privados. Las colas, caches y logs con PI también están cifrados. Las tablas de operaciones sin cifrar están separadas de las de PI.
- **Evidencia para auditoría:** Inventario de datos (dónde vive cada PI/SI), configuración de cifrado y diagrama de datos.

### REG-SEG-27 · Llaves criptográficas y descifrado bajo control exclusivo del CISO
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 16, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Los mecanismos y procedimientos para descifrar la PI/SI y las llaves criptográficas necesarias deben estar **bajo control exclusivo del oficial en jefe de seguridad de la información (CISO)**.
- **Aplica a:** BE, Operación
- **Verificación FE:** No hay llaves ni secretos embebidos en bundles web o móviles (buscar `PRIVATE KEY`, `secret`, `apiKey` de cifrado).
- **Verificación BE:** No hay llaves ni secretos en el repositorio ni en `.env` versionados. Las llaves viven en KMS o HSM, con una política que define al CISO o su rol como administrador y otorga los permisos de uso (decrypt) solo con su aprobación. La rotación está documentada y CloudTrail o los audit logs de uso de llaves están activos.
- **Evidencia para auditoría:** Políticas de llaves, matriz de quién puede descifrar, aprobaciones del CISO y logs de uso de KMS.

### REG-SEG-28 · Disociación entre datos personales y datos de operaciones
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 17; Transitorio TERCERO (9 meses) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La PI/SI almacenada se estructura de modo que los datos personales del cliente no puedan relacionarse con sus operaciones (montos, nombres de receptores o emisores). La relación solo se construye mediante procedimientos o aplicaciones de consulta diseñados por la IFPE y ejecutados a demanda.
- **Aplica a:** BE
- **Verificación FE:** N/A (las vistas que combinan nombre del cliente y movimientos se sirven por endpoints autorizados, no por un join en el cliente sobre datos crudos).
- **Verificación BE:** Las tablas de transacciones usan un id seudónimo (surrogate) sin nombre, CURP ni teléfono del cliente. No hay vistas, ETL o exports a data warehouse que materialicen PI y montos juntos sin el procedimiento autorizado. El acceso al servicio de re-identificación queda registrado.
- **Evidencia para auditoría:** Modelo de datos, inventario de joins y pipelines, y logs del servicio de vinculación.

### REG-SEG-29 · Confidencialidad de factores frente a personal y terceros; nunca pedirlos al cliente
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 18, fracciones I a III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Hay procedimientos para custodiar, distribuir y asignar factores. Ningún funcionario, empleado, representante o tercero puede conocer la información de los factores ni solicitar al cliente, total o parcialmente, esa información.
- **Aplica a:** BE, FE, Contenido/Marca, Operación
- **Verificación FE:** Los textos de la app, el sitio y el soporte dicen que la IFPE nunca pedirá contraseña, NIP ni OTP. Los formularios de soporte o chat no tienen campos que los soliciten.
- **Verificación BE:** El backoffice o CRM no muestra ni permite consultar factores, y los OTP no son visibles para agentes. Las plantillas de SMS con OTP incluyen "no lo compartas".
- **Evidencia para auditoría:** Revisión de pantallas del backoffice, guiones de call center y plantillas.

### REG-SEG-30 · Controles de infraestructura: antimalware, lista blanca de software, puertos físicos y borrado seguro
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Arts. 19, 20, 22 (fracciones I-II) y 23 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La información de clientes es irrecuperable al desechar hardware. Hay herramientas antimalware actualizadas. Solo se instala software necesario y autorizado por el CISO en cada componente. Se restringe el acceso a puertos físicos, periféricos e infraestructura, y si la infraestructura es de un tercero, se asegura que este tenga esos controles.
- **Aplica a:** Operación, BE
- **Verificación FE:** N/A
- **Verificación BE:** Las imágenes de contenedor y AMIs se construyen solo desde un pipeline aprobado (sin `apt install` en runtime ni paquetes no inventariados), con escaneo de malware o imagen y un inventario de software (SBOM). Los proveedores cloud o colocation cuentan con certificaciones o evidencias de control físico.
- **Evidencia para auditoría:** Inventario y SBOM, autorizaciones del CISO, consola antimalware (KRI0017-KRI0020) y certificados de destrucción.

### REG-SEG-31 · Escaneo de vulnerabilidades cada 2 meses y antes de pasar cambios a producción
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 21, párrafos primero a tercero — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se escanean vulnerabilidades de **todos** los componentes (propios, de terceros y de comisionistas) antes de iniciar operaciones y **al menos cada dos meses**. Además, cada componente modificado o actualizado se escanea **antes de producción**, y se subsanan al menos las vulnerabilidades críticas y altas. El plan de remediación se documenta en un máximo de 10 días hábiles, priorizado por criticidad y validado por el CISO. El director general vigila que se cumpla.
- **Texto literal:** "deberán realizar, previo al inicio de su operación y al menos cada dos meses, pruebas de escaneo de vulnerabilidades de la totalidad de los componentes de la Infraestructura Tecnológica propia, o de terceros y comisionistas contratados"
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** El pipeline de CI de web y móvil incluye escaneo de dependencias (SCA) y bloquea el release con hallazgos críticos o altos sin excepción aprobada.
- **Verificación BE:** El pipeline incluye un gate de vulnerabilidades (SCA, escaneo de imágenes e IaC) antes del deploy a producción que bloquea con hallazgos críticos o altos. Hay escaneos programados al menos bimestrales de toda la infraestructura, con evidencia por fecha.
- **Evidencia para auditoría:** Reportes de escaneo por fecha (bimestrales y por release), planes de remediación con firma del CISO y fecha (≤ 10 días hábiles) y KRI0011, KRI0015 y KRI0014.

### REG-SEG-32 · Control de acceso lógico y auditoría automática de accesos a datos de clientes
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 24, fracciones I a III y último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Hay controles de acceso lógico a la infraestructura, incluidas bases de datos, sistemas operativos y contenedores, y gestión de usuarios internos y contraseñas. El acceso a los sistemas que almacenan información de clientes se monitorea con **auditorías automáticas**: acceso individual a datos de clientes, acciones posteriores, intentos inválidos, cambios de identificación o autenticación y todos los cambios al sistema de almacenamiento. Usar otros estándares requiere autorización.
- **Aplica a:** BE, Operación, FE (backoffice)
- **Verificación FE:** El backoffice exige SSO y MFA para empleados, ocultamiento por rol y no permite descargas masivas de PI sin permiso.
- **Verificación BE:** El backoffice y la BD registran **qué empleado consultó qué cliente** y qué hizo, incluidos los intentos fallidos. Está activa la auditoría de BD (p. ej. pgAudit, CloudTrail Data Events), con alertas sobre cambios de esquema o permisos. No hay cuentas compartidas.
- **Evidencia para auditoría:** Muestras de logs de acceso a datos de clientes, configuración de auditoría y revisiones de accesos.

### REG-SEG-33 · Políticas de seguridad para el personal
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 25 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Las políticas de seguridad son obligatorias para el personal y cubren el uso correcto de los recursos que almacenan datos de clientes, la revisión previa a la contratación de perfiles y la evaluación de riesgos **al menos anual**.
- **Aplica a:** Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** N/A (relación: el acceso de nuevos ingresos a producción está condicionado al alta formal; ver REG-SEG-43).
- **Evidencia para auditoría:** Políticas firmadas, expedientes de revisión previa y evaluación anual de riesgos.

### REG-SEG-34 · Protocolos de comunicación cifrados punto a punto
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 26, primer y segundo párrafos — **Estado:** ⚠️ por validar (el texto del artículo está verificado; no localicé en sitios oficiales el listado de "mejores prácticas y estándares" que el artículo prevé que la CNBV y Banxico publiquen)
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Los Canales de Instrucción usan solo protocolos que garanticen confidencialidad punto a punto, según las mejores prácticas internacionales que publiquen la CNBV y Banxico. Los mecanismos de cifrado deben estar vigentes, sin vulnerabilidades conocidas y con longitud de clave robusta. Usar otros estándares requiere autorización.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:** Solo HTTPS, con HSTS y sin contenido mixto. En móvil, ATS (iOS) sin excepciones `NSAllowsArbitraryLoads` y `cleartextTrafficPermitted=false` (Android). Pinning según el riesgo.
- **Verificación BE:** Terminación TLS 1.2 o superior (preferible 1.3) con suites sin RC4, 3DES ni CBC débiles; certificados RSA de 2048 bits o más, o ECDSA P-256 o superior. TLS también entre servicios internos y hacia terceros (proveedores SMS, KYC, conector SPEI). Escaneo periódico de la configuración TLS.
- **Evidencia para auditoría:** Configuración de balanceadores y gateways, reporte de escaneo TLS y política documentada de protocolos.

### REG-SEG-35 · Integridad y autenticidad de procesos y de la comunicación entre componentes
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 27, fracciones I a V y último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Hay validaciones de autenticidad de los procesos, incluidas las operaciones de clientes, que cubren: integridad de datos en reposo y en tránsito; autenticación entre componentes para ejecutar solo solicitudes legítimas desde el origen hasta el registro; protocolos de mensajería y cifrado; detección de procesos atípicos con monitoreo o alertas automáticas; y mantenimiento de certificados digitales y componentes de proveedores. Todo proporcional al riesgo.
- **Aplica a:** BE, Operación
- **Verificación FE:** Las peticiones transaccionales llevan idempotency key y, si aplica, firma o nonce para evitar replay.
- **Verificación BE:** Hay mTLS o tokens de servicio (JWT firmados con audiencia) entre microservicios y no se confía en la red interna. Los mensajes de colas y webhooks se firman con HMAC o firma y se validan. Se monitorean anomalías (picos, montos o horarios atípicos) con alertas. Existe inventario de certificados con alertas de expiración.
- **Evidencia para auditoría:** Diagrama de autenticación entre servicios, reglas de alertas e inventario de certificados.

### REG-SEG-36 · Ciclo de desarrollo seguro (SDLC) y análisis estático en cada actualización
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 28, fracción I (incisos a-i) y fracción III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se documentan procesos, funcionalidades, configuraciones, metodología, cambios e inventario. La seguridad se integra en requerimientos, diseño, desarrollo, validación, **pruebas de vulnerabilidades y análisis de código antes de liberar**, liberación, control de cambios y destrucción segura. El software de terceros trae mecanismos de integridad y autenticidad para instalarlo. Se hace **revisión estática automatizada en cada actualización**.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:** El CI de web y móvil incluye SAST y linters de seguridad, y los PR tienen revisión obligatoria. Los builds móviles van firmados y los releases se trazan a un commit.
- **Verificación BE:** El CI incluye SAST obligatorio en cada merge o release (gate), DAST antes de producción y protección de ramas. Los cambios se registran (tickets ligados a deploys) y los artefactos de terceros se verifican con checksum o firma. Hay inventario de componentes.
- **Evidencia para auditoría:** Configuración del pipeline, reportes de SAST por release, registro de cambios e inventario.

### REG-SEG-37 · Funcionalidades de seguridad obligatorias en los sistemas
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 28, fracción II, incisos a) a d) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Durante toda su operación, los sistemas deben tener: autenticación entre componentes; **firmas electrónicas** que garanticen integridad y no repudio de la información operativa, estática o en tránsito; gestión de usuarios internos y privilegios; y comunicaciones cifradas entre sistemas.
- **Aplica a:** BE
- **Verificación FE:** N/A
- **Verificación BE:** Los registros operativos críticos (asientos del ledger, órdenes de transferencia, bitácoras) llevan firma digital o MAC con llave en KMS, o encadenamiento hash verificable, para no repudio. Hay RBAC de usuarios internos en cada sistema y comunicación cifrada entre servicios y BD (TLS a la BD).
- **Evidencia para auditoría:** Diseño de firma o integridad de registros, pruebas de verificación y matriz de roles.

### REG-SEG-38 · Vigencia de componentes de seguridad y detección de alteraciones
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 29, fracciones I y II — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Al menos una vez al año se revisa que los componentes de seguridad estén vigentes y se actualizan los obsoletos. Hay procedimientos y herramientas para detectar alteración o falsificación de la información de la infraestructura.
- **Aplica a:** BE, Operación
- **Verificación FE:** Las dependencias de seguridad (librerías de criptografía, SDK de autenticación) no están en versiones sin soporte.
- **Verificación BE:** Hay monitoreo de integridad (FIM, checksums de configuración, verificación de cadenas hash del ledger) y un inventario con fechas de fin de soporte (KRI0008, KRI0016, KRI0022, KRI0024, KRI0025).
- **Evidencia para auditoría:** Revisión anual documentada y alertas de integridad.

### REG-SEG-39 · Bitácora de Usuarios de la Infraestructura Tecnológica (personal interno y componentes)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 29, fracción III, incisos a) a d) y párrafo final — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se registran los accesos y actividades de los usuarios internos, sin importar su privilegio ni el protocolo de acceso. Cada registro incluye fecha, hora, minuto y segundo; identificación del usuario; punto de acceso; e IP. Se conservan de forma segura **al menos 180 días naturales**, protegidos contra alteración y con control de acceso.
- **Texto literal:** "La información generada deberá ser almacenada de forma segura por un periodo mínimo de ciento ochenta días naturales y contemplar mecanismos para evitar su alteración"
- **Aplica a:** BE, Operación, FE (backoffice)
- **Verificación FE:** Las acciones del backoffice (consultar cliente, cambiar límites, desbloquear, aprobar) emiten eventos de auditoría con usuario e IP.
- **Verificación BE:** El esquema de log incluye `timestamp` (con segundos y zona), `actorId`, `accessPoint` (host, consola, VPN) e `ip`. El almacenamiento es inmutable (WORM u Object Lock, o cadena hash) con retención de 180 días o más. Cubre accesos a SO, BD, consolas cloud y Kubernetes.
- **Evidencia para auditoría:** Muestra de logs, configuración de retención e inmutabilidad y prueba de integridad.

### REG-SEG-40 · Bitácora de actividad de Clientes y entrega al cliente en 10 días hábiles
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 29, fracción IV, incisos a) a d) y párrafos segundo y tercero — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se registran los accesos y actividades de los clientes. Cada registro incluye fecha, hora, minuto y segundo; las cuentas involucradas (de origen y receptoras) y datos que identifiquen la operación; el canal y **los Factores de Autenticación usados**; e IP, línea telefónica u otros datos del canal. Se conservan al menos 180 días naturales desde su generación, sin posibilidad de alteración. Si el cliente lo pide por los canales de atención, se le entregan en un máximo de **10 días hábiles** los de sus cuentas de los 180 días previos.
- **Texto literal:** "La información generada deberá ser almacenada de forma segura por un periodo mínimo de ciento ochenta días naturales a partir de su generación, mediante mecanismos previamente determinados para evitar su alteración"
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** La app y la web envían en cada petición datos del canal (versión de app, id de dispositivo o instalación). El canal de atención ofrece una forma de solicitar la bitácora.
- **Verificación BE:** El evento de auditoría por login u operación incluye `timestamp` (con segundos), `originAccount`, `destinationAccount`, `operationId`, `channel`, `authFactorsUsed` (**tipo** de factor, nunca su valor), `ip` y `deviceId` o `phone`. El almacenamiento es inmutable con retención de 180 días o más. Hay un job o reporte para exportar la bitácora por cliente y rango de fechas y entregarla en 10 días hábiles o menos.
- **Evidencia para auditoría:** Esquema del evento, muestras, retención y SLA de atención de solicitudes.

### REG-SEG-41 · Bitácora de operaciones de sistemas y bloqueo de transmisiones que no cumplan criterios de seguridad
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 29, fracción V, incisos a) a c) y párrafo final — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Se registran todas las operaciones hechas por los sistemas (procesos automáticos, integraciones), con fecha, hora, minuto y segundo, punto de acceso e IP. Se bloquean las transmisiones que no cumplan los criterios de seguridad. La retención es de al menos 180 días, con protección contra alteración.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Jobs, workers, webhooks y llamadas a terceros o al conector SPEI registran el evento con origen e IP. El gateway, el WAF o la validación de firma rechazan y registran los mensajes no conformes (sin firma, TLS débil, esquema inválido).
- **Evidencia para auditoría:** Logs de sistema, reglas de rechazo y retención.

### REG-SEG-42 · Gobierno de seguridad: Política Estratégica, Plan Director de Seguridad, CISO e indicadores
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Arts. 30, 31, 35 y 36 (fracciones I, II, V a XII y penúltimo y último párrafos); Anexo 1 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** El Órgano de Administración aprueba la Política Estratégica de Continuidad y Seguridad. El director general aprueba el Plan Director de Seguridad, que el CISO elabora y actualiza al menos cada año. El CISO es designado por el director general, sin conflicto con auditoría ni TI, y no puede operar la seguridad. El director general puede fungir como CISO a lo sumo 12 meses desde la autorización. El CISO gestiona alertas e incidentes, preside el equipo de respuesta, informa mensualmente al director general, verifica la capacitación anual de personal y la concientización de clientes y evalúa los indicadores (KRI) del Anexo 1. Debe tener a su disposición el registro de personas con acceso a la información de operaciones, incluidas las que están en el extranjero, y de los usuarios con altos privilegios.
- **Aplica a:** Operación, Legal, BE
- **Verificación FE:** El contenido de concientización de seguridad para clientes (art. 36 fr. IX) existe en la app o el sitio.
- **Verificación BE:** Los sistemas soportan roles y perfiles (KRI0006: aplicaciones sin roles) y permiten extraer métricas para los KRI: usuarios con perfiles inadecuados, vulnerabilidades pendientes y disponibilidad. Existe inventario de usuarios con privilegios altos, incluidos los de proveedores.
- **Evidencia para auditoría:** Actas de aprobación, nombramiento del CISO, Plan Director, informes mensuales y tablero de KRI del Anexo 1.

### REG-SEG-43 · Perfiles de acceso, segregación funcional y accesos privilegiados por excepción
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 36, fracciones III y IV (incluido su segundo párrafo); art. 24, fracción II; art. 28, fracción II, inciso c) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Los perfiles de acceso siguen los perfiles de puesto (segregación funcional), incluidos los de alto privilegio, y su asignación se verifica al menos cada año o tras un incidente. El CISO autoriza temporalmente los accesos por excepción, como desarrolladores en producción o accesos de contingencia, y lleva un registro con usuario, aplicación, ambiente, motivo y fechas de inicio y fin.
- **Aplica a:** BE, Operación, FE (backoffice)
- **Verificación FE:** El backoffice tiene RBAC granular. Si hay funciones de aprobación interna (alta de límites, devoluciones), quien captura no puede ser quien aprueba.
- **Verificación BE:** Los desarrolladores no tienen acceso permanente a producción. Hay un mecanismo just-in-time o break-glass con aprobación, expiración automática y registro de los campos exigidos. Existe un reporte de revisión de accesos.
- **Evidencia para auditoría:** Matriz de perfiles, recertificaciones anuales y registro de accesos por excepción.

### REG-SEG-44 · Procedimiento de atención de incidentes con preservación de evidencia
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 32; art. 36, fracciones VI a VIII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Hay procedimientos y mecanismos para atender incidentes que comprenden la identificación, la contención y la recolección y resguardo adecuados de la evidencia. El CISO preside el equipo de respuesta e informa al Órgano de Administración o a los comités en la sesión siguiente.
- **Aplica a:** Operación, BE
- **Verificación FE:** N/A
- **Verificación BE:** Existen capacidades técnicas de contención: kill switches por feature, revocación masiva de sesiones y tokens, rotación de llaves y bloqueo de cuentas. Los logs quedan preservados (REG-SEG-39 a REG-SEG-41) para su uso forense.
- **Evidencia para auditoría:** Playbooks, registro de simulacros y actas de reporte al consejo o comités.

### REG-SEG-45 · Evaluación o auditoría anual de seguridad informática (también de terceros)
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 33, párrafos primero a sexto — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** La seguridad de la infraestructura se evalúa o audita al menos cada año y antes de iniciar operaciones. Se presentan al Órgano de Administración el reporte de nivel de riesgo, el plan de remediación de hallazgos altos y muy altos y la evidencia de implementación y mitigación. Con infraestructura de terceros, se obtienen sus resultados, planes y evidencias. Todo queda disponible para la CNBV y Banxico.
- **Aplica a:** Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** N/A (técnicamente, los hallazgos se trazan a tickets con fechas de cierre).
- **Evidencia para auditoría:** Informes anuales, planes de remediación, evidencia de cierre y reportes de terceros (SOC 2, ISO 27001, etc.).

### REG-SEG-46 · Pruebas de penetración al menos cada 2 años por un tercero con personal certificado
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 34, párrafos primero a quinto — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Una persona moral con personal certificado realiza pruebas de penetración **al menos cada 2 años** sobre los sistemas y aplicativos. El informe se envía a Banxico y CNBV en un máximo de 20 días hábiles tras terminar, firmado digitalmente por el director general y cifrado (art. 59). Si hay hallazgos altos o muy altos, se envía también en un máximo de 20 días hábiles un plan de remediación firmado y cifrado, y se repite el pentest en un máximo de 2 meses después de concluir la remediación. Las metodologías de clasificación de criticidad se documentan.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:** El alcance del pentest incluye web, app móvil (iOS y Android) y APIs públicas.
- **Verificación BE:** Los hallazgos están en un backlog trazable con criticidad y fechas, y hay evidencia del retest.
- **Evidencia para auditoría:** Contrato y certificaciones del proveedor, informe, acuses de envío y plan y retest.

### REG-SEG-47 · Plan de Continuidad de Negocio: RTO de 2 horas o menos para procesos críticos y RPO sin pérdida de operaciones
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Arts. 37, 38, 39 y 40 (fracciones I-VI y último párrafo); Anexo 2, fracciones I a IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** El BCP se alinea con la Política Estratégica y lo aprueba el director general. Se basa en un análisis de riesgos y un análisis de impacto al negocio (BIA) con escenarios que incluyen ataques cibernéticos y fallas de terceros. El **RTO de los procesos críticos no puede exceder 2 horas**. El RPO se fija sin pérdida de operaciones ya efectuadas y conociendo el estado de cada una al momento de la contingencia. Se prueba al menos cada año. Hay un responsable de contingencias designado. Si un tercero soporta la operación, se exige su certificación vigente de continuidad.
- **Texto literal:** "En el caso de los procesos considerados como críticos, el plazo de recuperación no deberá exceder de dos horas." / "considerando que la información de aquellas operaciones ya efectuadas no pueda perderse en ningún escenario y que se conozca, de forma oportuna, el estado que tenía cada operación celebrada al momento en que se presentó la Contingencia Operativa."
- **Aplica a:** BE, Operación, FE
- **Verificación FE:** La app y la web manejan la degradación: mensajes de indisponibilidad (ver REG-SEG-51) y reintentos idempotentes que no duplican operaciones.
- **Verificación BE:** La arquitectura multi-AZ o multi-región o el DR soporta RTO ≤ 2 h. La replicación síncrona o el diseño del ledger aseguran RPO = 0 para operaciones confirmadas. Las operaciones son idempotentes con estados finales consultables tras la recuperación y hay conciliación posterior. Los runbooks de failover están probados.
- **Evidencia para auditoría:** BIA, BCP aprobado, resultados de pruebas anuales con tiempos medidos y certificaciones de terceros.

### REG-SEG-48 · Registro de eventos, incidentes, contingencias y vulnerabilidades, conservado 10 años
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 41, primer y segundo párrafos — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Una base de datos registra los eventos relevantes, incidentes, contingencias, fallas y vulnerabilidades, con fecha, descripción, duración, servicio o componente afectado, **clientes afectados y montos** y medidas correctivas. Los eventos relevantes, incidentes y contingencias se respaldan y conservan **al menos 10 años**.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** Existe una herramienta o tabla de incidentes con esos campos y su política de retención y respaldo a 10 años. Debe poder vincular los clientes afectados (ids) y los montos.
- **Evidencia para auditoría:** Esquema y registros, y política de retención.

### REG-SEG-49 · Reporte de incidentes de seguridad a Banxico y CNBV
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 42, fracciones I y II; Anexos 3 y 4 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** El director general notifica **de forma inmediata** a ifpe@banxico.org.mx y a Ciberseguridad-CNBV@cnbv.gob.mx, o por los medios que se indiquen, la fecha y hora de inicio, si el incidente continúa, su duración, una descripción y una evaluación inicial del impacto. En un máximo de **5 días hábiles** desde la identificación se envía la información de los Anexos 3 y 4. Los eventos relevantes se reportan con fecha, hora y descripción, entre ellos los que involucran PI/SI, imágenes de identificaciones o biometría. Se investiga de inmediato y se envía un plan de trabajo en un máximo de **15 días hábiles** después de concluido el incidente.
- **Aplica a:** Operación, Legal, BE
- **Verificación FE:** N/A
- **Verificación BE:** La telemetría y los logs permiten reconstruir línea de tiempo, alcance (tipo de dato comprometido según las tablas del Anexo 3) y clientes afectados en horas, no en semanas.
- **Evidencia para auditoría:** Correos y acuses, reportes Anexo 3 y 4 y planes de trabajo.

### REG-SEG-50 · Aviso a clientes por vulneración de sus datos en un máximo de 24 horas
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 42, fracción III (primer y segundo párrafos) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Si la PI/SI bajo custodia de la IFPE o de sus terceros fue extraída, extraviada, eliminada o alterada, o se sospecha de un acceso no autorizado, se notifica a los clientes **dentro de las 24 horas** siguientes al incidente o a su conocimiento, por sus medios de notificación. El aviso incluye la naturaleza del evento, la fecha y hora de inicio, la duración, las afectaciones individuales, las medidas que debe tomar el cliente y, en su caso, la reposición de medios de disposición o factores.
- **Texto literal:** "dentro de las siguientes veinticuatro horas a que ocurrió el Incidente de Seguridad de la Información o a que se tuvo conocimiento de este"
- **Aplica a:** BE, FE, Mobile, Contenido/Marca, Operación
- **Verificación FE:** Hay un canal in-app de avisos o un banner que puede activarse sin release.
- **Verificación BE:** Una capacidad de notificación masiva segmentada por lista de clientes afectados con plantillas preaprobadas. Funciones para forzar el reseteo masivo de factores y reemitir tarjetas o tokens, y evidencia del envío por cliente.
- **Evidencia para auditoría:** Evidencia de envío por cliente, anexada a la investigación (art. 42 fr. II).

### REG-SEG-51 · Contingencias operativas: aviso a autoridades, a clientes y en el sitio web
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 43, párrafos primero a sexto; Anexo 5 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Una interrupción de **30 minutos o más** se notifica a ifpe@banxico.org.mx, contingencias@cnbv.gob.mx y supervisionfintech@cnbv.gob.mx **dentro de los 60 minutos** siguientes, con acuse. La investigación se envía en un máximo de 5 días hábiles según el Anexo 5. Si se afectan Canales de Instrucción, se informa a los clientes o usuarios en un máximo de **5 segundos** desde que se presenta la contingencia. En el sitio de Internet se publican, en un máximo de **60 minutos**, la naturaleza, inicio, duración y afectaciones. Las afectaciones individuales se comunican en un máximo de **24 horas**.
- **Texto literal:** "en un plazo no mayor a cinco segundos contados a partir de que se presente la Contingencia Operativa" / "en un plazo máximo de sesenta minutos contados a partir de la materialización del evento" / "en un plazo máximo de veinticuatro horas, contadas a partir de la materialización del evento."
- **Aplica a:** FE, Mobile, BE, Contenido/Marca, Operación
- **Verificación FE:** La app y la web muestran un banner o estado de servicio alimentado por feature flag o endpoint de estatus. El sitio público tiene una página de estatus o avisos de contingencia actualizable sin deploy.
- **Verificación BE:** El monitoreo sintético de canales detecta la caída y dispara automáticamente el aviso a clientes (push o in-app) en segundos. Hay un registro de inicio y fin de la contingencia para los reportes y la identificación de clientes afectados individualmente.
- **Evidencia para auditoría:** Acuses de correo, historial de la página de estatus, evidencia de notificaciones y reportes Anexo 5.

### REG-SEG-52 · Evaluación de cumplimiento cada 2 años por un Tercero Independiente
- **Norma:** LRITF (Congreso de la Unión); DIFPE (CNBV y Banxico)
- **Artículo:** LRITF art. 48, cuarto y quinto párrafos; DIFPE arts. 56, 57 (párrafos primero a quinto) y 58; Anexo 6 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Un Tercero Independiente evalúa **cada 2 años** el cumplimiento de los capítulos II a V de las DIFPE: seguridad, canales, continuidad y terceros. El mismo evaluador puede repetir como máximo 2 periodos consecutivos, con 5 años de separación antes de volver. Si hay violaciones graves, el informe va al consejo en un máximo de 20 días hábiles (5 si hay administrador único), a Banxico y CNBV en un máximo de 5 días hábiles después, y el plan de remediación se envía en un máximo de 20 días hábiles, firmado y cifrado.
- **Aplica a:** Operación, Legal
- **Verificación FE:** N/A (los controles de FE de este catálogo serán evaluados).
- **Verificación BE:** N/A (lo mismo para los controles de BE).
- **Evidencia para auditoría:** Contrato con el evaluador y evidencia de su independencia, informe bienal y planes de remediación.

### REG-SEG-53 · Envío de documentos a las autoridades con firma electrónica y cifrado
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 59, fracciones I a III y párrafos siguientes; Anexo 8 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** Las solicitudes, informes y planes de los arts. 6, 11, 24, 26, 33, 34, 43, 44, 45, 46 y 57 se presentan en el sitio que designen la CNBV y Banxico. Llevan firma electrónica con llaves asimétricas (sin compartir la llave privada) y certificado de una agencia reconocida y, cuando se indique, se cifran con las llaves públicas publicadas, usando WebSec de Banxico o un sistema conforme al Anexo 8. La alternativa es el MAE de Banxico.
- **Aplica a:** Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** N/A (si se automatiza, las llaves privadas de firma van en HSM o token y no en repositorios).
- **Evidencia para auditoría:** Acuses de envío y custodia de certificados de firma.

### REG-SEG-54 · Conservación de comprobantes de operaciones por 10 años
- **Norma:** LRITF (Congreso de la Unión)
- **Artículo:** Art. 48, tercer párrafo — **Estado:** ✅ verificado en texto oficial (el número de la NOM no se menciona en la ley; ver la verificación BE)
- **Fuente:** https://www.cnbv.gob.mx/Normatividad/Ley%20para%20Regular%20las%20Instituciones%20de%20Tecnolog%C3%ADa%20Financiera.pdf
- **Obligación:** Los comprobantes originales de las operaciones se conservan al menos **10 años**, en papel o en medios electrónicos. Si son electrónicos, deben cumplir la norma oficial mexicana sobre digitalización y conservación de mensajes de datos aplicable, de modo que puedan relacionarse con las operaciones y con su registro.
- **Texto literal:** "Las ITF deberán conservar por un plazo mínimo de diez años los comprobantes originales de sus Operaciones, debidamente archivados y, en formato impreso, o en medios electrónicos, ópticos o de cualquier otra tecnología, siempre y cuando, en estos últimos medios, se observe lo establecido en la norma oficial mexicana sobre digitalización y conservación de mensajes de datos aplicable"
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** El comprobante que se muestra o descarga en app o web se genera desde el registro del backend (con id de operación o folio interno) y no se arma solo en el cliente.
- **Verificación BE:** El comprobante por operación queda vinculado de forma inequívoca al registro de la operación mediante un identificador. El almacenamiento es inmutable con retención de 10 años o más y respaldos. ⚠️ Falta validar si se exige constancia de conservación conforme a la NOM aplicable (comúnmente NOM-151-SCFI-2016; ese número no está verificado en fuente oficial en esta investigación) y el formato de folio o CEP de SPEI, que corresponde al dominio Banxico.
- **Evidencia para auditoría:** Política de retención documental, muestra de comprobantes recuperables de periodos antiguos y constancias de conservación, si aplican.

### REG-SEG-55 · Reportes regulatorios IFPE a la CNBV (R24 operativo, R26 comisionistas, R27 reclamaciones) vía SITI
- **Norma:** Disposiciones de carácter general aplicables a las instituciones de tecnología financiera (CNBV)
- **Artículo:** Arts. 100, 101 (fracciones I y II), 102 y 103; Transitorio SEGUNDO de la reforma del 2-sep-2024 (R24 G-2470 a partir del 1-ene-2025) — **Estado:** ✅ verificado en texto oficial (no revisé el layout de campos del Anexo 19)
- **Fuente:** https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20aplicables%20a%20las%20instituciones%20de%20tecnolog%C3%ADa%20financiera.pdf
- **Obligación:** La IFPE envía a la CNBV por SITI, entre otros, el **R24 G-2470 "Información relativa a Clientes y Operaciones"** cada mes, dentro de los primeros 10 días hábiles. Incluye información transaccional de las cuentas de fondos de pago electrónico, cuentas propias y de clientes, sobregiros y comisiones. El R26 de comisionistas es mensual y el R27 de reclamaciones es trimestral. Los envíos vacíos son obligatorios cuando no hay información y los reportes deben ser consistentes entre sí.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** El modelo de datos debe poder extraer cada mes, de forma reproducible y conciliable con la contabilidad, las operaciones por cliente y cuenta, las comisiones y los sobregiros. También debe registrar reclamaciones con los campos necesarios para el R27. Hay jobs de generación con validaciones previas que siguen el layout del Anexo 19 (pendiente de revisar contra el Anexo 19 vigente) y bitácora de envíos.
- **Evidencia para auditoría:** Acuses del SITI, scripts o jobs versionados y conciliaciones.

### REG-SEG-56 · APIs de datos abiertos: seguridad (si la IFPE es "Proveedor de Datos")
- **Norma:** Disposiciones de carácter general relativas a las interfaces de programación de aplicaciones informáticas estandarizadas a que hace referencia la LRITF (CNBV)
- **Artículo:** Art. 1, fracción VIII; arts. 3, 4 (fracciones I a VIII), 5 (fracciones I a IV) y 6 — **Estado:** ⚠️ por validar (el texto de los artículos está verificado, pero los Anexos 1-3 no están en el PDF revisado y solo hay diccionario estandarizado para datos de cajeros automáticos, así que la aplicabilidad práctica a una IFPE sin cajeros está por confirmar)
- **Fuente:** https://www.cnbv.gob.mx/Normatividad/Disposiciones%20de%20car%C3%A1cter%20general%20relativas%20a%20las%20interfaces%20de%20programaci%C3%B3n%20de%20aplicaciones%20inform%C3%A1ticas%20estandarizadas%20a%20que%20hace%20referencia%20la%20Ley%20para%20Regular%20las%20Instituciones%20de%20Tecnolog%C3%ADa%20Financiera.pdf
- **Obligación:** Una ITF obligada a exponer APIs de datos abiertos debe cumplir lo siguiente. Configuración segura, mínimo privilegio y cifrado. Escaneo de vulnerabilidades **cada 3 meses** o antes. **Dos pentests al año** por un tercero independiente certificado. Bitácoras íntegras conservadas **al menos 1 año**. Acceso **solo de lectura** e infraestructura de APIs segregada de la operativa. Reporte inmediato de incidentes a ciberseguridad-cnbv@cnbv.gob.mx.
- **Aplica a:** BE, Operación, Legal
- **Verificación FE:** N/A
- **Verificación BE:** Si existen APIs de datos abiertos, se verifica que sean read-only, que estén desplegadas aparte del core, que tengan autenticación de solicitantes, logs de 1 año o más y que formen parte del programa trimestral de escaneo y del semestral de pentest.
- **Evidencia para auditoría:** Dictamen de aplicabilidad y, si aplica, evidencias del art. 4.

### REG-SEG-57 · Plataforma de persona moral: identificador y factores propios por usuario autorizado
- **Norma:** DIFPE (CNBV y Banxico)
- **Artículo:** Art. 7, segundo párrafo; art. 11, fracción II; art. 12, fracción II — **Estado:** ⚠️ por validar (la regla de unicidad del Identificador está verificada; aplicarla a cada operador de una persona moral y el esquema maker-checker son interpretación, porque las DIFPE no regulan expresamente usuarios múltiples por cliente ni flujos de aprobación dual)
- **Fuente:** https://dof.gob.mx/nota_detalle.php?codigo=5610487&fecha=28/01/2021
- **Obligación:** El Identificador debe ser único y asociarse a todas las operaciones, y la sesión no puede ser compartida ni simultánea. Por eso, cada persona física que opere a nombre de una persona moral debe tener su propio identificador y sus propios factores, y la bitácora debe atribuir cada captura y cada autorización a esa persona.
- **Aplica a:** FE, BE, Legal
- **Verificación FE:** En la web de persona moral no hay credenciales compartidas por empresa. Cada rol (capturista, autorizador, administrador) entra con su usuario. La autorización (checker) pide un factor propio del autorizador, que aplica también a REG-SEG-11 cuando corresponda, y la UI impide que quien captura apruebe su propia operación.
- **Verificación BE:** El modelo de datos es `company` → `users` con un identificador único global por usuario. El registro de cada operación incluye `makerUserId`, `checkerUserId` y los factores de cada uno. Las reglas de sesión (REG-SEG-15 a REG-SEG-18) y de bitácora (REG-SEG-40) se aplican por usuario.
- **Evidencia para auditoría:** Modelo de usuarios, bitácoras con maker y checker y dictamen de Cumplimiento sobre la interpretación.
