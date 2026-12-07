# CDF — CONDUSEF (transparencia y protección al usuario)

## Fuentes
| Norma | Emisor | Publicación DOF | Última reforma considerada | URL oficial |
|---|---|---|---|---|
| Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (en adelante "DCG Transparencia ITF") | CONDUSEF | 09-07-2019 (vigor: 180 días naturales después, Transitorio Primero) | Sin reformas localizadas al 07-12-2026 (verificado en la nota SIDOF 5565233, que no enlaza reformas ni fe de erratas, y en el listado de normas vigentes de CONDUSEF) | https://sidof.segob.gob.mx/notas/docFuente/5565233 · https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf |
| Disposición en materia de Registros ante la CONDUSEF (en adelante "Disposición de Registros"; integra RECA, REUNE, SIPRES, Buró, REUS, IFIT, SIGE) | CONDUSEF | 14-10-2022 (Títulos de SIPRES, REUNE, RECA y Buró en vigor el 01-01-2023; REUS el 01-01-2023, arts. 158 y 161 el 01-04-2023) | DOF 28-09-2023: Acuerdo por el que se modifican los Anexos I, II y IV (reforma arts. 28 fr. I, 64 y 129 fr. I). No se localizaron reformas posteriores | https://sidof.segob.gob.mx/notas/docFuente/5668453 · https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/AcuerdoReformasDR-sep2023.pdf · https://dof.gob.mx/nota_detalle.php?codigo=5703243&fecha=28/09/2023 |
| Disposiciones de carácter general en materia de cláusulas abusivas contenidas en los contratos de adhesión | CONDUSEF | 19-11-2014 | DOF 11-12-2018: Acuerdo por el que se reforman, adicionan y derogan diversas DCG de la CONDUSEF (art. Octavo: la SEGUNDA fr. X remite al art. 2o fr. IV LPDUSF, que incluye a las ITF) | https://www.condusef.gob.mx/documentos/marco_legal/disposiciones-clausulas-abusivas.pdf · https://www.condusef.gob.mx/documentos/marco_legal/acuerdo-radd-17052019.pdf |
| Ley de Protección y Defensa al Usuario de Servicios Financieros (LPDUSF) | Congreso de la Unión | 18-01-1999 | DOF 14-11-2025 (homologación al Código Nacional de Procedimientos Civiles y Familiares; no modifica los arts. 2o, 8o, 8o Bis, 50 Bis ni 56 Bis usados aquí) | https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf |
| Ley para la Transparencia y Ordenamiento de los Servicios Financieros (LTOSF) | Congreso de la Unión | 15-06-2007 | DOF 14-11-2025 (procedimiento sancionador; no modifica los arts. 3, 7, 10 Bis 2, 11, 11 Bis 1, 12, 13, 17, 23 y 23 Bis usados aquí) | https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf |

Notas de alcance (para el lector del catálogo): "Usuario" incluye a personas físicas y morales (DCG Transparencia ITF, art. 2 fr. XXI), así que todo aplica también a la plataforma web de personas morales. "Plataforma" incluye apps, interfaces y páginas de Internet (art. 2 fr. XV). Las ITF registran sus comisiones ante el Banco de México (LTOSF art. 6), no en el RECO de CONDUSEF (Disposición de Registros, art. 3 fr. V). GAT no aplica a las IFPE (LTOSF art. 3 fr. XI). El CAT de publicidad (DCG Transparencia ITF, art. 44 fr. II–IV) solo aplica si se ofrece crédito.

## Requisitos

### REG-CDF-01 · Términos y Condiciones de uso de la Plataforma: contenido mínimo
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 3, fr. I a IV; art. 2, fr. XVIII; art. 6, fr. II — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Los T&C de uso de la Plataforma deben contener: (I) explicación detallada de usos y restricciones; (II) responsabilidad del Usuario sobre sus claves de acceso y el procedimiento a seguir en caso de robo, extravío u olvido; (III) horarios de disponibilidad de operaciones y servicios; (IV) medios por los que se informarán las opciones de continuidad del servicio ante fallas. El contrato debe incluir estos T&C o indicar su nombre y dónde consultarlos.
- **Aplica a:** FE, Mobile, Legal, Contenido/Marca
- **Verificación FE:** La ruta o pantalla de T&C debe ser accesible sin sesión (web pública, login del portal PM y onboarding de la app) y tener secciones que cubran las 4 fracciones. Los flujos que mencionan los T&C deben existir: recuperar contraseña, bloqueo por robo o extravío y horarios (p. ej., ventanas de SPEI).
- **Verificación BE:** Los T&C deben estar versionados (id, versión y fecha de vigencia) y servirse desde una sola fuente (CMS o API). Se registra la versión aceptada por cada usuario.
- **Evidencia para auditoría:** Versión vigente y versiones históricas de los T&C con fechas, matriz que relacione cada fracción con su sección y capturas de su ubicación en web, portal PM y app.

### REG-CDF-02 · Aviso a CONDUSEF de fallas en la Plataforma de 24 horas o más
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 3, párrafos segundo a cuarto (posteriores a la fr. IV) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Si una falla de la Plataforma dura al menos veinticuatro horas, se avisa a CONDUSEF por correo electrónico, generando un acuse de recibo electrónico. El aviso indica la fecha y hora de inicio, si la falla continúa o ya concluyó, el tipo de afectación y el plazo de resolución.
- **Texto literal:** Cuenta de destino: "suptech@condusef.gob.mx"
- **Aplica a:** Operación, BE
- **Verificación FE:** N/A (la comunicación a usuarios se cubre en REG-CDF-01, fr. IV).
- **Verificación BE:** El monitoreo debe medir la duración de cada incidente (inicio y fin). El runbook o alerta se dispara cuando un incidente llega a 24 h y usa una plantilla con los 4 campos.
- **Evidencia para auditoría:** Bitácora de incidentes con duración, correos enviados a suptech@condusef.gob.mx con sus acuses y el runbook vigente.

### REG-CDF-03 · Información institucional obligatoria en la Plataforma y en el sitio web
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 46, fr. I (incisos a y b), II, III, IV y V; art. 51, primer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** La Plataforma debe mostrar:
  - nombre comercial del producto, denominación social y logotipo de la ITF;
  - requisitos de contratación, moneda (incluidos activos virtuales) y cobertura geográfica;
  - información que concuerde con el contrato;
  - aviso de que el Gobierno Federal y las entidades paraestatales no responden ni garantizan los recursos de los Usuarios ni las obligaciones de la ITF o entre Usuarios;
  - aviso de que la ITF está autorizada, regulada y supervisada por las autoridades financieras;
  - T&C de las promociones o el medio para consultarlos.

  El sitio web debe incluir toda la información de los productos ofrecidos al público. La norma no impone una redacción literal para estos avisos.
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** Footer o sección "Información legal" en la web pública, el portal PM y la app con: denominación social completa, logotipo, aviso de no garantía gubernamental, aviso de autorización/regulación/supervisión, requisitos de contratación por producto (PF y PM), moneda y cobertura. Este contenido no debe ocultarse detrás de un login.
- **Verificación BE:** Si el contenido viene de un CMS, los campos obligatorios deben validarse como no vacíos; si no, N/A.
- **Evidencia para auditoría:** Capturas fechadas de la web, el portal PM y la app, y una matriz producto → requisitos de contratación.

### REG-CDF-04 · Información previa a la contratación
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 52, fr. IV y IX; art. 46, fr. I inciso b; art. 8, cuarto párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Se aparta de las sanas prácticas no entregar, a quien lo solicite, la información o los documentos necesarios para conocer el producto antes de contratarlo. También omitir entregar o poner a disposición los T&C de los servicios asociados, incluidos el procedimiento de reclamaciones y las condiciones generales. En ofertas de productos en conjunto, al contratar se entregan al menos los contratos, las carátulas vigentes, la publicidad y la información de comisiones de cada uno.
- **Aplica a:** FE, Mobile, Contenido/Marca, Legal
- **Verificación FE:** En el onboarding de PF (app) y PM (web), antes del paso de firma, hay enlaces visibles al modelo de contrato vigente, la carátula, las comisiones, los T&C y el procedimiento de aclaraciones, consultables sin terminar el registro.
- **Verificación BE:** Un endpoint público sirve los documentos precontractuales vigentes por producto, con su versión y número RECA.
- **Evidencia para auditoría:** Recorrido grabado o capturado del onboarding PF y PM, y lista de documentos servidos con su versión.

### REG-CDF-05 · Contrato de adhesión: requisitos de forma, lenguaje claro y accesibilidad
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 5, fr. I a IV; LTOSF art. 11, penúltimo párrafo (idioma español) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:** El contrato debe cumplir lo siguiente:
  - estar en español y evitar tecnicismos y extranjerismos; si se usan, explicarlos en el mismo documento;
  - usar tipografía de al menos 8 puntos al imprimirse desde la Plataforma;
  - tener contraste de al menos 7:1 en la Plataforma;
  - permitir ampliar el texto hasta 200% sin ayudas técnicas ni pérdida de contenido o funcionalidad;
  - dividirse en capítulos, apartados o incisos;
  - explicar las referencias a otros documentos;
  - transcribir en un anexo, inscrito en el RECA y disponible en la Plataforma, los preceptos legales citados, e indicar en el contrato dónde consultarlo.
- **Aplica a:** FE, Mobile, Legal
- **Verificación FE:** El visor del contrato (HTML o PDF) usa tokens de color con contraste de 7:1 o más y unidades relativas (rem/em). En web no hay `user-scalable=no` ni `maximum-scale=1`; en móvil se respeta Dynamic Type o la escala de fuente. Hay un enlace al anexo de disposiciones legales.
- **Verificación BE:** El generador de PDF del contrato usa cuerpo de 8 pt o más e incluye el anexo legal.
- **Evidencia para auditoría:** PDF del contrato, reporte de contraste (axe/Lighthouse) y prueba de zoom al 200% en web y móvil.

### REG-CDF-06 · Contrato de adhesión: contenido mínimo común
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 6, fr. I a VIII y último párrafo — **Estado:** ✅ verificado en texto oficial (la fr. VIII, inciso b dice "carátula a que se refiere el artículo 6"; la carátula está regulada en el art. 7)
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El contrato debe contener:
  - (I) descripción de la operación, derechos y obligaciones;
  - (II) T&C de la Plataforma o dónde consultarlos;
  - (III) denominación social, domicilio y dirección web de la ITF;
  - (IV) nombre completo del Usuario;
  - (V) concepto, monto o método de cálculo, evento generador y periodicidad de cada comisión;
  - (VI) vigencia, procedimiento de modificación, requisitos de terminación, número de RECA vigente y completo, y fecha y hora de celebración o firma;
  - (VII) requisitos y medios para consultar saldos y movimientos; proceso de aclaraciones y reclamaciones (incluido el del art. 23 LTOSF); contacto de la UNE (correo y, en su caso, teléfono); dónde consultar las redes sociales de la ITF; teléfonos, sitio web y correo de CONDUSEF; medios oficiales de comunicación para fallas, actualización de datos y avisos de movimientos inusuales;
  - (VIII) indicación de que se entrega un ejemplar con todos sus anexos, de que la carátula forma parte del contrato, de que la ITF valida los datos y documentos digitales del Usuario, y de que el Gobierno Federal no garantiza los recursos.

  No puede incluir cláusulas abusivas (ver REG-CDF-55).
- **Aplica a:** Legal, BE, FE
- **Verificación FE:** El contrato renderizado tras la contratación muestra el nombre completo del usuario PF o la denominación de la PM, el número RECA y la fecha y hora de firma.
- **Verificación BE:** El servicio que genera el contrato personalizado inyecta el nombre completo, el número RECA vigente del producto y el timestamp de firma con zona horaria, y persiste el documento final inmutable (hash).
- **Evidencia para auditoría:** Modelo inscrito en RECA, muestra de contratos celebrados (PF y PM) y checklist art. 6 → cláusula.

### REG-CDF-07 · Contrato de cuenta de fondos de pago electrónico: contenido específico
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 21, fr. I a XI; art. 23 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Además del contenido común, el contrato de emisión y depósito mercantil de FPE debe contener:
  - (I) número de cuenta y CLABE;
  - (II) medios de disposición y de depósito, y fecha de acreditación;
  - (III) obligación de reembolsar el saldo cuando el Usuario lo solicite, salvo fondos que formen parte de una orden en ejecución;
  - (IV) designación de beneficiarios y procedimiento para cambiarlos;
  - (V) medio cierto para notificar al emisor y al receptor las transferencias al ejecutarse;
  - (VI) tratamiento de cuentas sin movimientos (art. 28 LRITF);
  - (VII) beneficios no monetarios;
  - (VIII) cancelación sin responsabilidad dentro de 10 días hábiles;
  - (IX) aviso de robo o extravío y momento en que cesa la responsabilidad del Usuario;
  - (X) tarjetas entregadas desactivadas y su activación;
  - (XI) medio para obtener los formatos de domiciliación y de objeción de cargos;
  - (art. 23) términos de los créditos por sobregiro, que no pueden generar intereses ni comisiones.
- **Aplica a:** Legal, FE, Mobile, BE
- **Verificación FE:** La pantalla de cuenta muestra el número de cuenta y la CLABE. Existen flujos para designar y cambiar beneficiarios (PF), para retirar o reembolsar el saldo, para reportar robo o extravío y, si hay tarjetas, para activarlas. Los formatos de domiciliación se pueden descargar.
- **Verificación BE:** No hay lógica que cobre intereses o comisiones sobre saldos negativos o sobregiros. Las tarjetas se crean en estado inactivo. Un saldo disponible se puede retirar salvo que esté comprometido en órdenes en ejecución.
- **Evidencia para auditoría:** Contrato registrado, pruebas funcionales de los flujos y consulta de que no existen cargos por sobregiro.

### REG-CDF-08 · Carátula de la cuenta de FPE (formato del Anexo 3)
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 7, fr. I a IV; Anexo 3 y su guía de llenado; art. 31, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Junto con el contrato se entrega o se pone en la Plataforma una carátula por producto con estas características:
  - máximo una página, al menos 8 pt al imprimir, contraste de 7:1 y texto ampliable al 200%;
  - personalizada y actualizada al contratar;
  - con el formato y orden del Anexo 3, sin agregar ni eliminar información salvo lo que permite la guía.

  Campos:
  - (1) nombre comercial y tipo de operación;
  - (2) medios de abono, CLABE y número de cuenta;
  - (3) comisiones relevantes: apertura, administración, reclamación improcedente, transferencia electrónica y reposición de tarjeta por robo o extravío;
  - (4) medios de disposición;
  - (5) lugares para efectuar retiros;
  - (6) advertencias;
  - (7) seguros y servicios adicionales;
  - (8) periodicidad del estado de cuenta y dónde está disponible;
  - (9) datos de la UNE, que deben coincidir con el Directorio de UNE de CONDUSEF;
  - (10) número RECA completo y vigente, y datos de contacto de CONDUSEF.
- **Texto literal:** "TIPO DE OPERACIÓN: Cuenta de Fondos de Pago Electrónicos" · si hay otras comisiones: "Para otras comisiones consulte ________" (indicando la cláusula) · si no hay comisiones: "Este producto no genera ninguna Comisión" · bloque CONDUSEF del Anexo 3: ver REG-CDF-56.
- **Aplica a:** Legal, BE, FE, Mobile
- **Verificación FE:** La carátula se puede ver y descargar en la Plataforma, la sección de documentos y el onboarding. Verificar el orden de los campos y que contraste y zoom cumplan.
- **Verificación BE:** La plantilla de la carátula se llena con datos del usuario (CLABE, número de cuenta) y con el catálogo vigente de comisiones y de datos de la UNE. Los campos 1–10 están en orden. La carátula ocupa una sola página.
- **Evidencia para auditoría:** Carátula personalizada de muestra (PF y PM), carátula inscrita en RECA y comparación con el Anexo 3.

### REG-CDF-09 · Leyendas de advertencia obligatorias para FPE
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 7, fr. IV incisos a, d y e; art. 39, fr. X; art. 45, fr. III inciso a; Anexo 3, guía punto 6 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Las leyendas aplicables se incluyen en la carátula y en los estados de cuenta y, si existen, en los folletos informativos. Las de activos virtuales solo aplican si se operan.
- **Texto literal:** (a) "Los recursos de los Usuarios en las operaciones realizadas con (nombre de la Institución de Tecnología Financiera) no se encuentran garantizados por ninguna autoridad" · (d) "Los fondos de pago electrónico no generan rendimientos o beneficios monetarios por los saldos acumulados en los mismos" · (e, solo activos virtuales) "El activo virtual no es moneda de curso legal y no está respaldado por el Gobierno Federal, ni por el Banco de México." "El valor del activo virtual está sujeto a volatilidad." "Recuerda que existen riesgos tecnológicos, cibernéticos y de fraude inherentes a los activos virtuales."
- **Aplica a:** Legal, BE, FE, Contenido/Marca
- **Verificación FE:** Buscar las cadenas exactas (con el nombre de la ITF sustituido) en los componentes de carátula, estado de cuenta y folletos. No deben aparecer parafraseadas.
- **Verificación BE:** Las plantillas PDF de carátula y estado de cuenta contienen las leyendas (a) y (d).
- **Evidencia para auditoría:** PDFs generados con las leyendas visibles y resultado del grep de las cadenas.

### REG-CDF-10 · Consentimiento expreso para contratar; prohibición del consentimiento tácito
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 8, párrafos primero y segundo; art. 22, fr. II; LTOSF art. 11, penúltimo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:** El contrato se formaliza con el consentimiento expreso del Usuario, mediante firma electrónica avanzada, firma autógrafa digitalizada u otra forma de autenticación que cumpla el art. 56 de la LRITF y sus disposiciones (los requisitos técnicos corresponden al catálogo CNBV). Está prohibido aceptar el contrato por consentimiento tácito.
- **Aplica a:** FE, Mobile, BE, Legal
- **Verificación FE:** La aceptación requiere un acto afirmativo: casilla no premarcada más una firma o autenticación explícita (OTP, biometría o trazo de firma). No hay textos del tipo "al continuar aceptas" ni aceptación por scroll o por tiempo.
- **Verificación BE:** Se guarda la evidencia de consentimiento por contrato: usuario, método de autenticación, timestamp, IP o dispositivo, versión y hash del documento aceptado. No se activa la cuenta sin esa evidencia.
- **Evidencia para auditoría:** Registros de consentimiento por contrato y descripción técnica del mecanismo de firma o autenticación.

### REG-CDF-11 · Formulario de contratación digital de la cuenta de FPE
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 22, fr. I, III y IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El formulario de contratación debe dejar constancia de que se dio a conocer el clausulado al Usuario, e indicar el número de inscripción en RECA, la fecha y hora de contratación y el medio de entrega del contrato. El contrato válido es el registrado y vigente ante CONDUSEF.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** La pantalla final de contratación muestra el número RECA, la fecha y hora y el medio de entrega (p. ej., "Te enviaremos tu contrato a [correo]"). El clausulado se despliega o enlaza antes de aceptar.
- **Verificación BE:** El registro de contratación guarda el número RECA de la versión usada y el timestamp. La versión configurada corresponde a la vigente en RECA.
- **Evidencia para auditoría:** Capturas del formulario y registro de contratación con número RECA y timestamp.

### REG-CDF-12 · Envío del contrato y la carátula al correo el mismo día de la contratación
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 22, fr. V; art. 6, fr. VIII inciso a; art. 10, segundo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El contrato y su carátula se envían al correo del Usuario el mismo día en que contrató, junto con todos sus anexos. Un ejemplar también se entrega o queda disponible en la Plataforma.
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** Sección "Mis documentos" o "Contrato" con el contrato, la carátula y los anexos descargables.
- **Verificación BE:** Un job o evento envía el correo con los adjuntos o enlaces el mismo día natural de la firma, con reintentos y alerta si falla. Se registra la entrega (message-id, timestamp, estado).
- **Evidencia para auditoría:** Bitácora de envíos frente a fecha de contratación (muestra) y métrica de envíos fallidos o tardíos.

### REG-CDF-13 · Modelos de contrato vigentes disponibles en la Plataforma
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 10, primer párrafo; art. 22, fr. VI; art. 5, fr. IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Los ejemplares vigentes de los modelos de contrato registrados en RECA, con sus anexos y el anexo de transcripción legal, están disponibles en la Plataforma para consultarse e imprimirse.
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** Página pública "Contratos" con un PDF imprimible por producto (cuenta PF, cuenta PM, etc.) y sus anexos. El número RECA visible coincide con el del registro.
- **Verificación BE:** Los documentos se sirven desde un repositorio versionado y la versión publicada es la vigente.
- **Evidencia para auditoría:** Capturas de la página y comparación de PDFs contra los descargados de RECA.

### REG-CDF-14 · Registro previo en RECA y número de registro visible y vigente
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF arts. 31 y 32, art. 6 fr. VI inciso d; Disposición de Registros arts. 3 fr. III, 75, 76, 77, 78, 79, 80 y 82; LTOSF art. 11 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - Todos los modelos de contrato, con anexos y carátula, se inscriben en RECA antes de usarse. Está prohibido publicitar, promocionar, ofrecer o celebrar contratos sin registro RECA.
  - El número de registro completo y vigente (6 series, p. ej. "0003-001-000055/01-00001-0416") debe aparecer en contratos y carátulas y coincidir con el RECA.
  - El contenido usado o publicitado debe coincidir con el registrado.
  - El registro no implica revisión ni evaluación por parte de CONDUSEF.
- **Aplica a:** Legal, Operación, FE, BE
- **Verificación FE:** El número RECA aparece en contrato, carátula, página de comisiones (REG-CDF-26) y avisos de modificación (REG-CDF-21). Debe tener formato válido (regex `\d{4}-\d{3}-\d{6}/\d{2}-\d{5}-\d{4}`), sin números distintos entre canales y sin hardcodes obsoletos.
- **Verificación BE:** Una sola fuente de configuración producto → versión → número RECA. Cambiar la versión del contrato obliga a actualizar el número.
- **Evidencia para auditoría:** Acuses de inscripción o actualización en RECA y comparación del número en cada canal.

### REG-CDF-15 · Información gratuita para prevenir riesgos tecnológicos, cibernéticos y de fraude
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 9; art. 6, fr. VII inciso f — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El contrato indica cómo la ITF dará gratuitamente información para evitar riesgos tecnológicos, cibernéticos y de fraude, por ejemplo con avisos de operaciones inusuales por teléfono, SMS o correo. También indica los medios oficiales de comunicación para fallas, actualización de datos y avisos de movimientos inusuales. Los controles técnicos de seguridad corresponden al catálogo CNBV.
- **Aplica a:** BE, FE, Mobile, Legal
- **Verificación FE:** Sección de recomendaciones de seguridad y prevención de fraude en app y portal. Si se ofrece configuración de alertas, no se cobra.
- **Verificación BE:** Un servicio de alertas de operaciones inusuales envía por el canal pactado sin generar comisión. Los canales oficiales declarados en el contrato están configurados.
- **Evidencia para auditoría:** Muestras de alertas enviadas, catálogo de comisiones sin cargo por alertas y cláusula contractual.

### REG-CDF-16 · Notificación de transferencias al emisor y al receptor al ejecutarse
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 21, fr. V — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El contrato debe indicar un medio cierto para notificar al emisor y al receptor las transferencias de fondos y de FPE al momento de ejecutarse la orden de pago, y ese medio debe operar.
- **Aplica a:** BE, Mobile, FE
- **Verificación FE:** Centro de notificaciones o push en app y portal con el evento de envío y de recepción.
- **Verificación BE:** Los eventos de SPEI enviado o liquidado y de abono recibido disparan una notificación por el canal pactado (push o correo) con timestamp cercano a la ejecución. Se registra el envío.
- **Evidencia para auditoría:** Bitácora de notificaciones correlacionada con los timestamps de las operaciones.

### REG-CDF-17 · Productos o servicios adicionales y ligados: información y no condicionamiento
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 8, párrafos tercero y cuarto; art. 46, fr. VIII; LTOSF arts. 23 Bis y 23 Bis 2 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:** No se puede obligar a contratar otro producto. Cada servicio adicional requiere consentimiento expreso propio. Se informan sus T&C, costos y comisiones (concepto, monto y periodicidad) y la forma de no aceptarlo. Contratarlo con un tercero independiente es un derecho innegable del Usuario. La oferta debe ser clara, sin provocar consentimiento engañoso o sorpresivo.
- **Aplica a:** FE, Mobile, BE, Legal
- **Verificación FE:** Las casillas de servicios adicionales (seguros, tarjetas, etc.) son opcionales, no premarcadas y separadas de la aceptación del contrato. Muestran costo, comisiones y T&C y tienen una opción clara de "No contratar".
- **Verificación BE:** La apertura de cuenta no depende de aceptar servicios adicionales y se guarda un consentimiento independiente por cada uno.
- **Evidencia para auditoría:** Capturas del flujo y registro de consentimientos separados.

### REG-CDF-18 · Consentimiento independiente para publicidad y uso mercadotécnico de datos
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** DCG Transparencia ITF art. 11, párrafos primero, segundo y cuarto; Disposición de Registros art. 163 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:** Enviar publicidad o usar la información del Usuario con fines mercadotécnicos o publicitarios requiere su consentimiento expreso, distinto del de contratación. No se puede condicionar el contrato a ese consentimiento ni a no inscribirse o darse de baja del REUS. El tratamiento de datos personales sigue la LFPDPPP (catálogo de datos personales).
- **Aplica a:** FE, Mobile, BE, Legal
- **Verificación FE:** Casilla de publicidad separada, opcional y no premarcada. La contratación funciona sin marcarla y se puede revocar desde ajustes.
- **Verificación BE:** Campo de consentimiento de publicidad con valor por defecto falso, timestamp y canal. Las campañas filtran por ese campo y la revocación se aplica de inmediato.
- **Evidencia para auditoría:** Registros de consentimiento y revocación, y configuración de segmentos de campañas.

### REG-CDF-19 · Consulta del REUS antes de enviar publicidad y prohibiciones de contacto
- **Norma:** Ley de Protección y Defensa al Usuario de Servicios Financieros (Congreso de la Unión); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF); Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** LPDUSF art. 8o, párrafos tercero a sexto; Disposición de Registros arts. 149, 156, 159 y 162; DCG Transparencia ITF art. 11, tercer párrafo; LTOSF art. 10 Bis 2 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:** Antes de enviar publicidad se consulta la base del REUS (descarga cifrada en XML desde el PUR). No se envía publicidad a inscritos en el REUS ni a quien la rechazó directamente, salvo autorización posterior a la inscripción. Además está prohibido:
  - no identificar plenamente a la ITF anunciante;
  - realizar más de dos actividades publicitarias personalizadas del mismo producto, por el mismo medio y al mismo Usuario en 30 días naturales.

  En telemarketing, además:
  - llamar solo entre las 9:00 y las 19:00 horas;
  - no usar números ocultos, "privados" ni distintos de los registrados ante CONDUSEF;
  - anunciar al inicio que es una llamada publicitaria.

  Las restricciones cubren llamadas, correo, mensajería, RCS y cualquier otro medio, incluso a través de terceros.
- **Aplica a:** BE, Operación, Contenido/Marca
- **Verificación FE:** N/A, salvo que el envío de campañas se configure desde un backoffice: debe impedir seleccionar audiencias sin el filtro REUS.
- **Verificación BE:** El pipeline de campañas suprime a los inscritos en el REUS (última descarga vigente) y las bajas internas, limita a 2 envíos cada 30 días por usuario, producto y canal, restringe el horario 9–19 en telemarketing e identifica al remitente.
- **Evidencia para auditoría:** Bitácora de descargas y consultas del REUS (fecha y versión), reglas de supresión y frecuencia, y muestras de campañas con la lista suprimida.

### REG-CDF-20 · Reportes mensuales de actividades publicitarias al REUS
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** Arts. 12, fr. VIII; 158; 160 y 161 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:** Dentro de los primeros 5 días hábiles de cada mes se informa o valida en el REUS:
  - clientes que no aceptaron el uso de sus datos con fines publicitarios: nombre, CURP si se tiene, teléfonos y correos;
  - si la publicidad se hace directamente o con terceros;
  - medios de contacto que se usan;
  - base de números telefónicos usados, con datos del tercero;
  - todas las actividades publicitarias personalizadas: tercero o área interna, fecha, medio, nombre del cliente y CURP.
- **Aplica a:** BE, Operación
- **Verificación FE:** N/A
- **Verificación BE:** El registro de campañas guarda por contacto: tercero o área, fecha de envío, medio, identificador del cliente y CURP si se tiene. Existe un export para el reporte mensual y un export de clientes que no aceptaron publicidad.
- **Evidencia para auditoría:** Acuses mensuales del REUS en el PUR y archivos fuente de cada reporte.

### REG-CDF-21 · Modificaciones al contrato: aviso con 30 días, pop-up en app y anuncio en el sitio web
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 24 (todos sus párrafos y fr. I a IV); LTOSF art. 11, fr. IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - Avisar con 30 días naturales de anticipación por la Plataforma y, además, por los medios oficiales que existe una modificación y dónde consultarla.
  - En apps, avisar por correo electrónico o con pantallas emergentes en la app.
  - Publicar en el sitio web un anuncio con: (I) nombre del producto y número de registro ante CONDUSEF; (II) resumen de todas las modificaciones (en comisiones, las anteriores y las nuevas); (III) fecha de entrada en vigor; (IV) derecho del Usuario a terminar el contrato.
  - El Usuario puede pedir por medio digital la terminación dentro de los 30 días posteriores al aviso, sin penalización y con las condiciones originales. La Plataforma debe tener un mecanismo para esa solicitud.
- **Aplica a:** FE, Mobile, BE, Legal, Contenido/Marca
- **Verificación FE:** Componente de modal o pantalla emergente en la app con enlace al detalle. Página o banner en el sitio con los 4 campos. Enlace directo desde el aviso al flujo de terminación.
- **Verificación BE:** Al programar un cambio de contrato, se valida que la fecha de vigencia sea al menos 30 días naturales después de la fecha de aviso. Se registra el envío del aviso por usuario. Las solicitudes de terminación dentro de la ventana no generan penalización.
- **Evidencia para auditoría:** Anuncio publicado con fecha, registro de avisos enviados (correo o pop-up) y solicitudes de terminación atendidas en la ventana.

### REG-CDF-22 · Nuevas comisiones o incrementos: aviso con 30 días y derecho a terminar
- **Norma:** Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión); Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** LTOSF art. 7, segundo y tercer párrafos; DCG Transparencia ITF art. 26, fr. I y art. 6, fr. VI inciso b — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Los incrementos y las comisiones nuevas se dan a conocer por los medios pactados al menos 30 días naturales antes de aplicarse. El cliente puede terminar el servicio sin cargo adicional, salvo adeudos ya generados. Si no se avisa, la comisión es nula. El registro previo ante Banxico (LTOSF art. 6) corresponde al catálogo Banxico.
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** Aviso visible en app y portal con la comisión anterior, la nueva y la fecha de vigencia.
- **Verificación BE:** El catálogo de comisiones está versionado con fecha de vigencia. El motor de cobro no aplica una comisión nueva o incrementada antes de su vigencia ni sin un aviso registrado al menos 30 días antes.
- **Evidencia para auditoría:** Historial del catálogo de comisiones, registro de avisos y pruebas del motor de cobro.

### REG-CDF-23 · Cancelación sin responsabilidad dentro de 10 días hábiles
- **Norma:** Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión); Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** LTOSF art. 11 Bis 1; DCG Transparencia ITF art. 21, fr. VIII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El Usuario puede cancelar el contrato dentro de los 10 días hábiles posteriores a su firma sin responsabilidad y sin que se le cobre comisión alguna, siempre que no haya usado u operado el producto.
- **Aplica a:** BE, FE, Mobile, Legal
- **Verificación FE:** La opción de cancelar está disponible y es visible desde la contratación (no solo en soporte).
- **Verificación BE:** Se calculan los días hábiles con el calendario oficial. Si la cuenta no tuvo operaciones dentro del periodo, la cancelación no genera comisiones y se revierten las ya cobradas, como la de apertura.
- **Evidencia para auditoría:** Pruebas con fechas límite (día 10 y día 11 hábil) y cancelaciones reales sin cargos.

### REG-CDF-24 · Terminación anticipada por medios digitales: folio, fecha y hora, sin condicionamientos
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 27 (párrafos primero a tercero, fr. I a IV); art. 24, último párrafo; LTOSF art. 11, fr. V — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - El Usuario puede pedir la terminación en cualquier momento por los medios digitales pactados.
  - La ITF entrega por medios digitales un número de referencia, con fecha y hora de recepción, en ese momento o a más tardar al cierre del día hábil bancario, y verifica la identidad del solicitante.
  - La ITF no puede: cobrar comisión o penalización; pedir motivos; dejar de cancelar en esa fecha los productos asociados; condicionar la terminación a actos no previstos ni a la entrega del contrato.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Flujo "Cancelar cuenta" en la app (PF) y el portal (PM) sin campo obligatorio de motivo (puede ser opcional). Al enviar, muestra el folio con la fecha y hora y lo envía por correo.
- **Verificación BE:** El endpoint de terminación exige reautenticación, genera un folio único con timestamp y lo persiste. No crea cargos de comisión por la terminación y cancela los servicios asociados en la fecha de la solicitud.
- **Evidencia para auditoría:** Registro de solicitudes con folio y timestamp, y pruebas de que no se cobran cargos.

### REG-CDF-25 · Terminación de cuenta de FPE: saldos, entrega del saldo y cancelación de medios y domiciliaciones
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 30, fr. I a V — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - (I) Informar el saldo al momento de la solicitud.
  - (II) Entregar el saldo a favor por el medio pactado en la fecha de terminación.
  - (III) Cancelar las tarjetas en la fecha de la solicitud, con manifestación del Usuario, bajo protesta de decir verdad, de que fueron destruidas o no las tiene.
  - (IV) Rechazar disposiciones posteriores a la cancelación, salvo cargos previos aún no reflejados.
  - (V) Cancelar en esa fecha los servicios asociados y las domiciliaciones, sin importar quién conserve la autorización.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** El flujo muestra el saldo vigente, pide la cuenta o CLABE destino para la devolución y captura la manifestación sobre las tarjetas.
- **Verificación BE:** Se bloquean los medios de disposición al registrar la solicitud y se rechazan autorizaciones posteriores. Se dan de baja las domiciliaciones. La transferencia del saldo se ejecuta en la fecha de terminación.
- **Evidencia para auditoría:** Casos de terminación con secuencia de eventos (solicitud, bloqueo, transferencia de saldo, cierre).

### REG-CDF-26 · Liga "Consulta los Costos y las Comisiones de nuestros productos" en la página principal
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 33, párrafos primero y segundo, fr. I a VI, y último párrafo; LTOSF art. 7, primer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Los conceptos, montos y periodicidad de las comisiones están en la Plataforma y en una liga de la página principal del sitio que cumpla lo siguiente:
  - (I) ubicada en el extremo inferior derecho;
  - (II) con la denominación literal indicada abajo;
  - (III) con todas las comisiones de todos los productos, o la leyenda literal si un producto no tiene comisiones;
  - (IV) con la denominación social;
  - (V) con el nombre comercial y el número RECA de cada producto;
  - (VI) con concepto, monto o método de cálculo sin rangos, y periodicidad.

  La información debe estar vigente y ser congruente en todos los medios.
- **Texto literal:** Nombre de la liga: "Consulta los Costos y las Comisiones de nuestros productos" · Producto sin comisiones: "Este producto no genera ninguna Comisión"
- **Aplica a:** FE, Contenido/Marca, BE
- **Verificación FE:** En el footer de la home del sitio público, alineada a la derecha, hay una liga con el texto exacto (buscar la cadena con grep). La página destino lista por producto: denominación social, nombre comercial, número RECA, concepto, monto o fórmula (sin "desde/hasta") y periodicidad.
- **Verificación BE:** El catálogo de comisiones es la fuente única que alimenta el sitio, la app, la carátula y el motor de cobro.
- **Evidencia para auditoría:** Captura de la home con la ubicación de la liga, contenido de la página y comparación con carátula y contrato.

### REG-CDF-27 · Apartado en la app "Consulta los Costos y Comisiones de nuestros productos"
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 33, primer y tercer párrafos — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Las ITF que operan solo con apps deben tener en la app un apartado con esta denominación y el contenido de las fr. III a VI del art. 33. Si la ITF también opera por web, el primer párrafo del art. 33 exige igualmente que las comisiones estén en la Plataforma, que incluye la app. Se recomienda usar la denominación literal también en ese caso.
- **Texto literal:** "Consulta los Costos y Comisiones de nuestros productos" (no lleva el artículo "las", a diferencia de la liga web)
- **Aplica a:** Mobile, Contenido/Marca
- **Verificación FE:** El menú o los ajustes de la app tienen un apartado con el texto exacto, accesible incluso sin sesión (antes de contratar), con comisiones por producto, número RECA y denominación social.
- **Verificación BE:** Se consume el mismo catálogo de comisiones que el sitio.
- **Evidencia para auditoría:** Capturas de la app (iOS y Android).

### REG-CDF-28 · Monto de la comisión informado antes de cada operación; prohibición de cobrar comisiones no consentidas
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 33, cuarto párrafo; art. 34; LTOSF art. 11, último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:** Antes de cada operación se informa el monto de la comisión para obtener el consentimiento. Está prohibido cobrar comisiones no consentidas expresamente o no previstas en el contrato.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** La pantalla de confirmación de SPEI u otras operaciones muestra "Comisión: $X.XX" (o $0.00) antes del botón de confirmar, tanto en PF como en PM.
- **Verificación BE:** La comisión cobrada es igual a la cotizada y confirmada (quote id o idempotencia) y pertenece al catálogo contractual. No hay cargos fuera de catálogo.
- **Evidencia para auditoría:** Pruebas que comparen comisión cotizada con comisión cobrada, y reporte de cargos frente al catálogo.

### REG-CDF-29 · Comprobantes de operación: entrega inmediata y disponibilidad para consulta y descarga
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 35; art. 2, fr. IV; LTOSF art. 13, tercer párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Se emite un comprobante de toda operación por cualquier medio, incluidas consultas de saldo y movimientos. Se entrega al momento por medios electrónicos (correo o ventana emergente en la Plataforma) y queda disponible para consulta y descarga posterior. En operaciones telefónicas se da un folio o clave de confirmación. El CEP de SPEI de Banxico corresponde al catálogo Banxico.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** Al terminar una operación se muestra la pantalla o modal del comprobante con opción de descargar o compartir (PDF). El historial permite volver a descargarlo.
- **Verificación BE:** Se genera y guarda el comprobante por operación y se envía por correo si está configurado. El endpoint de descarga funciona para operaciones históricas.
- **Evidencia para auditoría:** Comprobantes de muestra, prueba de descarga posterior y política de retención.

### REG-CDF-30 · Comprobantes de operación: contenido mínimo y texto ampliable
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 36, fr. I a VII y último párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El comprobante contiene:
  - (I) identificación de la ITF y, si se usó tarjeta, del establecimiento o cajero;
  - (II) certificación electrónica o folio interno de la operación;
  - (III) monto, fecha y hora;
  - (IV) tipo de operación;
  - (V) datos para identificar la cuenta;
  - (VI) concepto y monto de las comisiones cobradas;
  - (VII) en órdenes no originadas y liquidadas en moneda nacional, monto en moneda de origen y tipo de cambio.

  El texto debe poder ampliarse al 200% sin ayudas técnicas.
- **Aplica a:** BE, FE, Mobile
- **Verificación FE:** El componente del comprobante muestra todos los campos, incluida la comisión aunque sea $0.00, y no bloquea el zoom.
- **Verificación BE:** El DTO o plantilla del comprobante incluye ITF, folio, monto, fecha y hora con zona, tipo de operación, cuenta enmascarada o identificable, comisiones y tipo de cambio cuando aplique.
- **Evidencia para auditoría:** Comprobantes de muestra por tipo de operación con checklist de campos.

### REG-CDF-31 · Estados de cuenta: emisión gratuita, periodicidad y envío
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 37, fr. I a III; LTOSF art. 13 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:**
  - Los estados de cuenta son gratuitos y se envían al correo del Usuario mensualmente o con la periodicidad pactada (máximo 3 meses), dentro de los 10 días naturales siguientes al corte, y nunca se dejan de generar.
  - Con consentimiento se puede sustituir el envío por consulta en la Plataforma, pero el Usuario puede pedir en cualquier momento el envío por correo.
  - Deben ser claros, no inducir a error, permitir ampliar el texto al 200% y explicar las abreviaturas poco comunes.
- **Aplica a:** BE, FE, Mobile, Operación
- **Verificación FE:** Preferencia "Recibir estado de cuenta por correo / consultar en la plataforma" con registro del consentimiento. Un cambio a correo se aplica sin restricciones.
- **Verificación BE:** El job de corte genera el estado de cada cuenta aunque no tenga movimientos. El envío se hace dentro de los 10 días naturales posteriores al corte. Se registra el envío y no se cobra comisión por estado de cuenta.
- **Evidencia para auditoría:** Calendario de cortes, registro de generación y envío con fechas y consentimientos de cambio de modalidad.

### REG-CDF-32 · Estados de cuenta y movimientos: histórico disponible y saldo en tiempo real
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 38; art. 46, fr. VI — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - En la Plataforma están disponibles los estados de cuenta de los 3 periodos inmediatos anteriores y la relación de saldos y movimientos de los 6 meses anteriores.
  - Los estados de periodos anteriores se entregan gratis a petición, según el procedimiento del contrato.
  - Los saldos y movimientos de periodos anteriores se entregan gratis en menos de 5 días hábiles a petición.
  - La consulta de saldos y movimientos es en tiempo real.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** La sección "Estados de cuenta" lista al menos los 3 últimos y el historial permite filtrar al menos 6 meses. Hay un formulario o canal para pedir periodos anteriores. El saldo no depende de un caché diario.
- **Verificación BE:** La retención y los endpoints soportan esos rangos. Las solicitudes de periodos anteriores se registran y se mide el tiempo de atención.
- **Evidencia para auditoría:** Capturas, consultas de retención y bitácora de solicitudes con tiempos de respuesta.

### REG-CDF-33 · Estados de cuenta: contenido mínimo general y aviso UNE/CONDUSEF
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 39, fr. I a X — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** El estado de cuenta contiene:
  - (I) denominación social, domicilio, teléfono, logotipo y sitio web de la ITF;
  - (II) nombre del Usuario y número de cuenta o contrato;
  - (III) periodo, igual a la periodicidad pactada;
  - (IV) movimientos con monto, fecha, moneda, tipo de cambio y concepto;
  - (V) comisiones cobradas con monto, concepto, fecha y moneda;
  - (VI) un recuadro con el total de comisiones;
  - (VII) cargos objetados, con su folio de aclaración, en el estado siguiente a la objeción;
  - (VIII) el aviso literal UNE/CONDUSEF;
  - (IX) impuestos retenidos e información fiscal;
  - (X) las leyendas del art. 7, fr. IV (ver REG-CDF-09).
- **Texto literal:** "(nombre de la Institución de Tecnología Financiera) recibe las consultas, reclamaciones o aclaraciones, en su Unidad Especializada de Atención a Usuarios, a través de la Plataforma (señalar nombre de la plataforma) y por correo electrónico (dirección) o teléfono (número). En el caso de no obtener una respuesta satisfactoria, podrá acudir a la Comisión Nacional para la Protección y Defensa de los Usuarios de Servicios Financieros (página electrónica y número telefónico)"
- **Aplica a:** BE, Legal, Contenido/Marca
- **Verificación FE:** Si hay una vista HTML del estado de cuenta, muestra los mismos campos. N/A si solo hay PDF.
- **Verificación BE:** La plantilla tiene todos los campos, el recuadro de total de comisiones y el aviso literal con los marcadores llenos, sin parafrasear. Los cargos objetados se ligan al folio de aclaración (REG-CDF-44).
- **Evidencia para auditoría:** Estados de cuenta de muestra PF y PM con checklist art. 39.

### REG-CDF-34 · Estados de cuenta de FPE: contenido adicional
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 43, fr. I a V — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Además del art. 39, el estado de cuenta de FPE incluye:
  - (I) saldo inicial y saldo al corte;
  - (II) promedio de los saldos diarios del periodo;
  - (III) CLABE o la referencia que la sustituya;
  - (IV) beneficios no monetarios generados;
  - (V) si se usó tarjeta, nombre del establecimiento y lugar donde se usó.
- **Aplica a:** BE
- **Verificación FE:** N/A
- **Verificación BE:** El cálculo del saldo promedio diario usa el saldo de cierre de cada día del periodo. La plantilla incluye CLABE, saldos inicial y final, beneficios no monetarios y datos del comercio en operaciones con tarjeta.
- **Evidencia para auditoría:** Estado de cuenta de muestra y prueba unitaria del promedio de saldos diarios.

### REG-CDF-35 · Publicidad: requisitos generales y promociones
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 44, fr. I, V, VI y VII (las fr. II a IV sobre CAT solo aplican a crédito); art. 46, fr. V; art. 47; LTOSF art. 12 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:** La publicidad debe concordar con el contrato, indicar los T&C de las promociones o el medio para consultarlos y usar tipografía de tamaño y color legibles. Son promociones: mejores rendimientos o plazos, menores comisiones, descuentos o bonificaciones, productos gratuitos o a precio reducido y sorteos o concursos. CONDUSEF puede suspender publicidad inexacta o que induzca a error.
- **Aplica a:** Contenido/Marca, FE, Mobile
- **Verificación FE:** Los banners, landings y pantallas promocionales enlazan a los T&C de la promoción. No usan texto legal en tamaños o colores ilegibles: aplicar los mismos umbrales de contraste de REG-CDF-49. No mencionan rendimientos de la cuenta de FPE.
- **Verificación BE:** Las promociones en el CMS tienen el campo de enlace a T&C obligatorio.
- **Evidencia para auditoría:** Inventario de piezas publicitarias vigentes con su enlace a T&C y aprobación de Legal.

### REG-CDF-36 · Promociones sujetas a requisitos: leyenda obligatoria
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 52, fr. I — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Si una promoción está sujeta a requisitos no previstos en la oferta, debe incluir la frase literal. Si no, el Usuario puede exigir la operación en los términos ofrecidos o terminar el contrato.
- **Texto literal:** "aplican restricciones o consultar en… (Plataforma de la Institución de Tecnología Financiera)"
- **Aplica a:** Contenido/Marca, FE, Mobile
- **Verificación FE:** Buscar en los componentes de promociones la frase con la Plataforma concreta (p. ej., "aplican restricciones o consultar en [URL/app]").
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Piezas promocionales con la leyenda.

### REG-CDF-37 · Prohibición de información engañosa, falsa u omisa (incluido el uso del nombre de CONDUSEF)
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** DCG Transparencia ITF art. 48, fr. I a III; art. 52, fr. II, III, VII y X; Disposición de Registros arts. 44 y 80 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:** La Plataforma no debe contener información engañosa, falsa u omisa, como inducir a error, hacer comparaciones falsas o comparar con otras ITF sin citar la fuente y la fecha. Tampoco puede presentar como beneficio algo que no lo es ni omitir el medio, monto y frecuencia de cobro. La inscripción en RECA no implica que CONDUSEF haya revisado el contrato, y el alta en SIPRES no certifica solvencia ni cumplimiento. No se encontró una regla específica sobre el uso del logotipo de CONDUSEF, así que no se debe sugerir aval, aprobación ni certificación de CONDUSEF.
- **Aplica a:** Contenido/Marca, FE, Mobile, Legal
- **Verificación FE:** Buscar "CONDUSEF", "aprobado", "certificado" y "avalado" en los textos de marketing y onboarding. Las comparativas con competidores deben citar fuente y fecha.
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Revisión legal de copys vigentes y resultado del grep.

### REG-CDF-38 · Folletos informativos digitales para cuentas asociadas a tarjeta
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 45, fr. I a III y último párrafo — **Estado:** ✅ verificado en texto oficial (solo aplica a cuentas de FPE asociadas a tarjeta)
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Si la cuenta tiene tarjeta, se usan folletos informativos digitales disponibles en la Plataforma con:
  - nombre comercial, denominación y logotipo;
  - requisitos de contratación, moneda y cobertura;
  - productos ligados y cómo rechazarlos;
  - listado vigente de comisiones;
  - leyendas del art. 7, fr. IV;
  - aviso de que el Gobierno Federal no garantiza los recursos;
  - correo y teléfono de la UNE y teléfonos y sitio de CONDUSEF.
- **Aplica a:** Contenido/Marca, FE, Mobile
- **Verificación FE:** El folleto (PDF o HTML) se puede descargar desde la Plataforma con todos los elementos.
- **Verificación BE:** N/A, o el folleto se sirve desde el repositorio de documentos versionado.
- **Evidencia para auditoría:** Folleto vigente con checklist art. 45.

### REG-CDF-39 · Contactos de la UNE y de CONDUSEF visibles en la Plataforma
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley de Protección y Defensa al Usuario de Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 46, fr. VII; art. 6, fr. VII incisos c y e; LPDUSF art. 50 Bis, penúltimo párrafo — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf
- **Obligación:** La Plataforma muestra el correo y, en su caso, el teléfono de la UNE, y los teléfonos y el sitio web de CONDUSEF. Las ITF sin sucursales deben poner los datos de contacto de su UNE en un lugar visible y de fácil acceso en el medio electrónico donde ofrecen sus servicios.
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** El footer de la web y del portal PM, y la sección de Ayuda o Contacto de la app, muestran el correo y teléfono de la UNE y el teléfono y sitio de CONDUSEF. Los datos coinciden con los del REUNE y la carátula.
- **Verificación BE:** Los datos de la UNE vienen de una sola fuente de configuración.
- **Evidencia para auditoría:** Capturas de cada canal y comparación con el registro REUNE.

### REG-CDF-40 · "Aviso de Datos de la UNE" del REUNE publicado sin alteraciones en la página principal o pantalla de inicio
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** Art. 65, primer a tercer párrafos; art. 2, fr. VI — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:**
  - El Aviso de Datos de la UNE que descarga el REUNE se coloca en un lugar visible de la página principal, pantalla de inicio o acceso inicial de la app, interfaz o sitio, con fácil acceso para el público.
  - El aviso contiene nombre y logotipo de la ITF; plazos máximos de 30 días hábiles para consultas y reclamaciones y de 45 o 180 días naturales para aclaraciones; y medios, niveles, sitio y datos del titular de la UNE.
  - Su presentación debe tener contraste de 7:1 y poder ampliarse al 200% sin distorsión.
  - No puede modificarse, alterarse ni recibir adiciones, y conserva la calidad y resolución de origen.
- **Aplica a:** FE, Mobile, Contenido/Marca, Operación
- **Verificación FE:** El archivo original del REUNE se usa sin recortes ni recompresión, y se enlaza o incrusta en la home pública, el login del portal PM y la pantalla de inicio o login de la app. Para el zoom al 200%, usar la resolución original o un PDF vectorial.
- **Verificación BE:** El asset se versiona y su hash coincide con el descargado del REUNE.
- **Evidencia para auditoría:** Aviso descargado del REUNE (con fecha), capturas de su ubicación y comparación de hashes.

### REG-CDF-41 · Registro, validación mensual y actualización de los datos de la UNE en el REUNE
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF), reformada DOF 28-09-2023
- **Artículo:** Arts. 64 (texto reformado 28-09-2023), 66, 67 y 12, fr. III — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/AcuerdoReformasDR-sep2023.pdf
- **Obligación:** A más tardar al tercer día hábil siguiente a la activación de la CICI, se registran en el REUNE: medios de recepción, niveles de atención, sitio web, apps e interfaces, y datos del titular de la UNE (nombre, días y horarios, teléfonos en su caso, correos). La vigencia se valida en los primeros 5 días hábiles de cada mes. Los cambios se actualizan dentro de los 5 días hábiles siguientes al evento, con evidencia.
- **Aplica a:** Operación, Contenido/Marca
- **Verificación FE:** Los datos de la UNE en las pantallas coinciden con el REUNE (ver REG-CDF-39).
- **Verificación BE:** N/A, salvo que la configuración de datos de la UNE se use como fuente para el REUNE.
- **Evidencia para auditoría:** Acuses de validación mensual y de actualizaciones en el PUR.

### REG-CDF-42 · Atención de la UNE: acuse, folio consecutivo, plazos de respuesta y respuesta razonada
- **Norma:** Ley de Protección y Defensa al Usuario de Servicios Financieros (Congreso de la Unión); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** LPDUSF art. 50 Bis, fr. I y IV, y párrafo posterior a la fr. V (suspensión de la prescripción); Disposición de Registros arts. 68 y 69 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:**
  - La UNE recibe consultas, reclamaciones y aclaraciones por cualquier medio que facilite su recepción.
  - Acusa recibo, asigna un folio consecutivo que se entrega al Usuario al presentar su solicitud e indica el plazo de respuesta.
  - Plazos máximos: 30 días hábiles para consultas y reclamaciones; 45 días naturales para aclaraciones, o 180 si se trata de operaciones en el extranjero.
  - Responde por escrito, por el canal indicado o por el de presentación, de forma razonada y con la documentación que la sustenta.
  - En atención telefónica, lleva una bitácora de llamadas clasificada, con folio, fechas y horas, motivo y sentido de la respuesta.
  - Las reclamaciones que llegan por CONDUSEF conservan también el folio de CONDUSEF.
  - Presentar una reclamación ante la UNE suspende la prescripción de acciones.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:** Formulario de "Aclaraciones y reclamaciones" en la app y el portal PM. Al enviar muestra el folio, el tipo (consulta, reclamación o aclaración) y la fecha máxima de respuesta. Hay una vista de seguimiento.
- **Verificación BE:** Secuencia de folio consecutivo única, clasificación por tipo, cálculo del SLA (días hábiles o naturales según el tipo; 180 para operaciones en el extranjero), alertas de vencimiento, respuesta enviada por el canal de origen con adjuntos, y campo para el folio de CONDUSEF.
- **Evidencia para auditoría:** Reporte de casos con folio, fechas de recepción y respuesta y cumplimiento del SLA; muestra de respuestas razonadas.

### REG-CDF-43 · Conservación de expedientes por 6 años e Informe Trimestral al REUNE vía API
- **Norma:** Ley de Protección y Defensa al Usuario de Servicios Financieros (Congreso de la Unión); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** LPDUSF art. 50 Bis, fr. V; Disposición de Registros arts. 12 (último párrafo), 63, 70 y 71; Transitorio Décimo Quinto — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf
- **Obligación:** Los antecedentes y resoluciones de consultas, reclamaciones y aclaraciones se conservan 6 años. El titular de la UNE presenta un informe trimestral dentro de los primeros 10 días hábiles de enero, abril, julio y octubre por la API del REUNE. Las ITF debían habilitar la API dentro de los 90 días naturales posteriores a que CONDUSEF la pusiera a disposición. El informe incluye:
  - folio de la ITF y, en su caso, de CONDUSEF; fecha; medio de recepción; nivel de atención; producto; causa (según el catálogo del REUNE); posible robo de identidad; estado (pendiente o concluido) y fecha de atención;
  - entidad, municipio o alcaldía, localidad y código postal de presentación;
  - en reclamaciones y aclaraciones: persona física o moral y, si es física, sexo y edad; fechas de resolución y notificación; sentido de la resolución; monto reclamado; importe abonado y su fecha.

  Los asuntos pendientes se concluyen antes del cierre del siguiente trimestre, salvo operaciones en el extranjero.
- **Aplica a:** BE, Operación
- **Verificación FE:** El formulario de reclamación captura o deriva los datos que exige el informe, como el código postal o la ubicación. Sexo y edad pueden venir del expediente KYC.
- **Verificación BE:** El modelo de datos del caso tiene todos los campos del art. 71 y los catálogos del REUNE. Existe integración con la API del REUNE, la retención es de al menos 6 años y hay un job trimestral.
- **Evidencia para auditoría:** Acuses trimestrales del REUNE, diccionario de datos del caso y política de retención.

### REG-CDF-44 · Procedimiento de aclaraciones del art. 23 LTOSF
- **Norma:** Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión); Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** LTOSF art. 23, fr. I a V y último párrafo; DCG Transparencia ITF art. 4, segundo párrafo; art. 6, fr. VII inciso b; art. 39, fr. VII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - En cuentas de FPE con monto reclamado de hasta 900,000 UDIS, el Usuario puede pedir una aclaración dentro de los 90 días naturales siguientes al corte o a la operación, por escrito, correo o cualquier medio que compruebe la recepción.
  - La ITF acusa recibo y entrega, dentro de 45 días (180 naturales si la operación fue en el extranjero), un dictamen por escrito firmado por personal facultado, con copia de la evidencia y un informe detallado.
  - Dentro de los 45 días naturales siguientes al dictamen, pone el expediente a disposición del Usuario.
  - Mientras la aclaración no se resuelva, no reporta las cantidades como vencidas a las sociedades de información crediticia.
  - El cargo objetado aparece con su folio en el siguiente estado de cuenta.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:** Desde el detalle de un movimiento se puede iniciar la aclaración, y la opción se deshabilita o advierte cuando pasan 90 días naturales. Muestra el acuse con folio.
- **Verificación BE:** El caso vincula la operación, calcula los plazos de 45 y 180 días y del expediente, guarda el dictamen firmado y la evidencia, y relaciona el folio con el estado de cuenta.
- **Evidencia para auditoría:** Expedientes de aclaración de muestra con fechas y dictámenes, y estados de cuenta con cargos objetados.

### REG-CDF-45 · Atención de controversias presentadas ante CONDUSEF (Plataforma de Usuarios Fintech / SIGE)
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** Arts. 4, 164 y 165; Transitorio Noveno, fr. II, incisos a) a e); Anexo I (Plataforma de Usuarios Fintech) — **Estado:** ⚠️ por validar. El art. 4 indica que las ITF atienden las reclamaciones ante CONDUSEF por la plataforma de usuarios de ITF, y los plazos del SIGE están en un transitorio vigente "hasta en tanto la CONDUSEF emita las disposiciones de carácter general en materia de atención a Usuarios". No se localizaron esas DCG, así que falta confirmar qué plazos aplican a las ITF en esa plataforma.
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://fintech.condusef.gob.mx/index.html (localización del canal)
- **Obligación:** Las ITF atienden en el canal electrónico designado por CONDUSEF las controversias que los Usuarios presentan ante ella. Régimen transitorio del SIGE:
  - aviso de que el asunto no le corresponde: 3 días hábiles;
  - solicitud única de información adicional: dentro de 10 días hábiles;
  - respuesta: máximo 20 días hábiles (10 si es posible robo de identidad), fundada y soportada;
  - complemento cuando CONDUSEF lo pide: 5 días hábiles;
  - una sola prórroga: 10 días hábiles adicionales.
- **Aplica a:** Operación, BE
- **Verificación FE:** N/A
- **Verificación BE:** Hay un flujo interno (backoffice) para casos con folio de CONDUSEF, con SLA configurables por tipo y la bandera de robo de identidad.
- **Evidencia para auditoría:** Bitácora de controversias recibidas y respondidas con fechas, y confirmación escrita de CONDUSEF o del área legal sobre el canal y los plazos aplicables.

### REG-CDF-46 · Buró de Entidades Financieras: publicación en el sitio y en las Plataformas
- **Norma:** Ley de Protección y Defensa al Usuario de Servicios Financieros (Congreso de la Unión); Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** LPDUSF art. 8o Bis, último párrafo; DCG Transparencia ITF art. 51, segundo párrafo; Disposición de Registros arts. 146, 147 y 148 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf
- **Obligación:** En el portal, de forma permanente y visible, se publica:
  - (I) el logotipo del Buró;
  - (II) su descripción y alcances, en los mismos términos que el sitio oficial del Buró;
  - (III) la información de la ITF que consta en el Buró;
  - (IV) la indicación de que esa información es solo de la ITF, con la liga https://www.buro.gob.mx/ para ver todo el sector;
  - la leyenda literal del art. 148.

  La DCG Transparencia ITF exige dar a conocer el Buró también en las Plataformas, incluida la app.
- **Texto literal:** "El Buró de Entidades Financieras contiene información de (Nombre de la Institución Financiera) sobre las características de nuestros productos y nuestro desempeño frente a los Usuarios en la prestación de servicios. Te invitamos a consultarlo en la página https://www.buro.gob.mx/ o en nuestra página de internet (Página de la Institución Financiera donde se encuentre su información)".
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** Hay una sección "Buró de Entidades Financieras" en el sitio, accesible de forma permanente (p. ej., desde el footer), con el logo del Buró, la descripción copiada de buro.gob.mx, los datos de la ITF, la indicación y la liga. La leyenda literal (buscar con grep) está en el sitio y la mención o enlace en app y portal PM.
- **Verificación BE:** N/A, o el contenido del CMS se actualiza cuando cambia el Buró.
- **Evidencia para auditoría:** Capturas fechadas y comparación con la ficha de la ITF en buro.gob.mx.

### REG-CDF-47 · Fichas técnicas de productos (IFIT) para el Buró: alta, actualización y validación
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** Arts. 136, 142, 143 y 12, fr. VII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:** Se reporta en el IFIT una ficha técnica por producto con: tipo, nombre comercial, número RECA, características, requisitos de contratación, alcance, exclusiones, costos y comisiones, y programas de educación financiera. Cualquier cambio se actualiza dentro de 3 días hábiles y las fichas se validan en los primeros 5 días hábiles de cada mes.
- **Aplica a:** Operación, Contenido/Marca
- **Verificación FE:** Lo publicado en el sitio (requisitos y comisiones) es congruente con la ficha IFIT.
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Acuses de validación mensual del IFIT y registro de cambios de producto frente a la fecha de actualización de la ficha.

### REG-CDF-48 · SIPRES: validación mensual y actualización de datos corporativos y de localización
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** Arts. 12, fr. I; 47; 49 y 50 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:**
  - Validar la información del SIPRES en los primeros 5 días hábiles de cada mes.
  - Informar los actos corporativos en un máximo de 10 días hábiles, en ciertos casos contados desde su inscripción en el Registro Público de Comercio.
  - Actualizar los cambios de domicilio, teléfono, correo o página web dentro de 3 días hábiles; los de domicilio fiscal o para notificaciones se avisan con 3 días hábiles de anticipación.
- **Aplica a:** Operación
- **Verificación FE:** El dominio y los datos de contacto publicados coinciden con el SIPRES.
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Acuses de validación mensual y de actualizaciones del SIPRES.

### REG-CDF-49 · Accesibilidad de la Plataforma (contraste, ampliación de texto y teclado)
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 46, fr. XI (incisos a a c y párrafos finales) — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:**
  - El texto y las imágenes de texto tienen contraste de al menos 7:1. Las excepciones son: texto grande, que requiere 4.5:1; componentes inactivos o decorativos, que no tienen requisito; y logotipos.
  - Todo el texto, salvo subtítulos e imágenes de texto, se puede ampliar al 200% sin ayudas técnicas y sin perder contenido ni funcionalidad.
  - En páginas de Internet, toda la funcionalidad se puede operar con teclado sin exigir una velocidad de pulsación.
- **Aplica a:** FE, Mobile
- **Verificación FE:**
  - Revisar los tokens de color del design system: texto normal con 7:1 o más (más estricto que WCAG AA) y texto grande con 4.5:1 o más.
  - En web no debe haber `maximum-scale`/`user-scalable=no`, y el diseño debe resistir zoom al 200% sin cortes.
  - En móvil se debe soportar la escala de fuente del sistema.
  - En web, todos los controles se operan con teclado: foco visible, sin trampas de foco y sin depender solo de `onMouse*`; `div` con `onClick` necesitan `role` y `tabIndex`. No hay temporizadores que exijan velocidad de tecleo.
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Reportes axe o Lighthouse ajustados a 7:1, prueba manual de zoom al 200% y navegación por teclado (checklist por pantalla crítica).

### REG-CDF-50 · Aviso del límite de inactividad y de la caducidad de sesión
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 46, fr. XII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** La Plataforma indica el tiempo de inactividad tras el cual se cierra la sesión. Si una sesión autenticada caduca, advierte al Usuario sobre la inactividad y sobre el tiempo que debe pasar para volver a iniciar sesión. Los parámetros de seguridad de sesión corresponden al catálogo CNBV.
- **Aplica a:** FE, Mobile, BE
- **Verificación FE:** En la app y el portal PM, el límite de inactividad se informa antes de que ocurra (en el login, en ayuda o con un aviso previo de cuenta regresiva). Al caducar se muestra una pantalla o modal que dice que la sesión terminó por inactividad y cuándo se puede volver a entrar. Debe haber un componente de "session timeout" con ese texto y la redirección al login no debe ser silenciosa.
- **Verificación BE:** El timeout está configurado del lado servidor y es congruente con el valor que muestra el FE. La API responde con un código o motivo distinguible ("expired_inactivity") para que el FE muestre el aviso. Si hay un periodo de espera para reingresar, lo devuelve.
- **Evidencia para auditoría:** Video o capturas del aviso previo y del aviso de caducidad, y configuración del timeout.

### REG-CDF-51 · Preguntas frecuentes, idioma español y glosario
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 46, fr. IX y X — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** La Plataforma tiene una sección de preguntas frecuentes sobre cómo opera la ITF y los métodos para resolver controversias y aclaraciones. La información está en español, evita tecnicismos y extranjerismos y, si los usa, los explica en un glosario dentro de la Plataforma.
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** Hay secciones de FAQ (con preguntas sobre aclaraciones y reclamaciones) y de glosario en el sitio, el portal PM y la app. Las cadenas de UI no tienen anglicismos sin explicar ("token", "CLABE", "SPEI", "OTP" deben estar en el glosario). El i18n por defecto es es-MX.
- **Verificación BE:** Los mensajes de error que devuelve la API y se muestran al usuario están en español.
- **Evidencia para auditoría:** Capturas de FAQ y glosario, e inventario de términos técnicos con su definición.

### REG-CDF-52 · Simuladores (si existen)
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 49 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Si la Plataforma tiene simuladores, incluyen la tasa de interés, rendimiento o descuento, indicando que son estimados, y calculan el esquema. En operaciones de financiamiento generan la tabla de amortización. Como los FPE no generan rendimientos, un simulador de cuenta de FPE no debe proyectar rendimientos.
- **Aplica a:** FE, Mobile, Contenido/Marca
- **Verificación FE:** Si existe un componente de simulador o calculadora, muestra la etiqueta "estimado" y no proyecta rendimientos sobre saldos de FPE.
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Capturas del simulador o declaración de que no existe.

### REG-CDF-53 · Cookies, avisos y ventanas emergentes
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** Art. 52, fr. XV, XVI, XVII y XVIII — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf
- **Obligación:** Se apartan de las sanas prácticas:
  - usar cookies sin consentimiento expreso;
  - dar por aceptado un aviso o notificación porque el Usuario siguió navegando, por tiempo o por pulsaciones;
  - impedir el acceso al Aviso de Privacidad, a los T&C de uso de la Plataforma o a la Política de Cookies;
  - tapar con ventanas emergentes información relevante, ligas, T&C, aviso de privacidad o política de cookies.

  El contenido del aviso de privacidad corresponde al catálogo de datos personales.
- **Aplica a:** FE, Mobile, Legal
- **Verificación FE:**
  - El banner de cookies tiene botones de aceptar y rechazar, y no se cargan scripts de analítica o marketing (GA, pixels, etc.) antes del consentimiento.
  - No hay lógica de "consentimiento implícito" por scroll, timeout o clic en cualquier parte.
  - El footer siempre enlaza a Aviso de Privacidad, T&C y Política de Cookies, también mientras el banner está visible.
  - Los modales no bloquean el acceso a esos enlaces.
- **Verificación BE:** El consentimiento de cookies se guarda con timestamp y versión de la política, si se persiste del lado servidor.
- **Evidencia para auditoría:** Prueba en navegador limpio que muestre que no hay cookies o requests de terceros antes de consentir, y capturas del banner y del footer.

### REG-CDF-54 · Sanas prácticas operativas: horarios, cancelación de tarjetas, no discriminación y contacto por actualización de datos
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Ley para la Transparencia y Ordenamiento de los Servicios Financieros (Congreso de la Unión)
- **Artículo:** DCG Transparencia ITF art. 52, fr. V, VI, XI y XII; art. 3, fr. III; LTOSF art. 17, fr. IV — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.diputados.gob.mx/LeyesBiblio/pdf/LTOSF.pdf
- **Obligación:** Se apartan de las sanas prácticas:
  - negar atención o contratación por género, raza, etnia, discapacidad, preferencias sexuales, creencias religiosas u otra discriminación, salvo causas de seguridad o normativas;
  - negar la cancelación por la Plataforma, por teléfono u otro medio pactado de tarjetas robadas, extraviadas o clonadas;
  - no informar en la Plataforma los horarios para cada tipo de operación;
  - contactar a los Usuarios para actualizar datos como pretexto para vender otros productos.
- **Aplica a:** FE, Mobile, BE, Operación
- **Verificación FE:**
  - Hay un botón de "Bloquear o cancelar tarjeta" por robo, extravío o clonación en la app, además del teléfono.
  - Los horarios por tipo de operación son visibles (p. ej., SPEI 24/7 y horarios de soporte).
  - Los flujos de actualización de datos (KYC) no incluyen ofertas comerciales.
- **Verificación BE:** El endpoint de cancelación de tarjeta tiene efecto inmediato. Las reglas de rechazo de onboarding no usan atributos protegidos (género, etc.) salvo exigencia normativa, y lo que usen está documentado.
- **Evidencia para auditoría:** Capturas, matriz de reglas de rechazo de onboarding y guiones de contacto de actualización de datos.

### REG-CDF-55 · Prohibición de cláusulas abusivas en contratos de adhesión
- **Norma:** Ley de Protección y Defensa al Usuario de Servicios Financieros (Congreso de la Unión); Disposiciones de carácter general en materia de cláusulas abusivas contenidas en los contratos de adhesión (CONDUSEF); Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF)
- **Artículo:** LPDUSF art. 56 Bis; DCG Cláusulas Abusivas SEGUNDA fr. I y X (reformada DOF 11-12-2018), TERCERA fr. I incisos a) a g); DCG Transparencia ITF art. 6 último párrafo y art. 52 fr. VIII — **Estado:** ✅ verificado en texto oficial (fr. I de la TERCERA). ⚠️ por validar la aplicación de la TERCERA fr. V (depósito a la vista y cuentas de ahorro) a cuentas de FPE: la definición de la norma no menciona FPE.
- **Fuente:** https://www.diputados.gob.mx/LeyesBiblio/pdf/LPDUSF.pdf · https://www.condusef.gob.mx/documentos/marco_legal/disposiciones-clausulas-abusivas.pdf · https://www.condusef.gob.mx/documentos/marco_legal/acuerdo-radd-17052019.pdf
- **Obligación:** El contrato no puede contener cláusulas que:
  - a) limiten injustificadamente los derechos del Usuario;
  - b) le impongan probar operaciones que constan en los registros de la ITF;
  - c) fijen obligaciones indeterminables por incumplimiento;
  - d) permitan terminar el contrato sin notificación previa;
  - e) lo terminen por la conclusión de otra relación o por actos no vinculados;
  - f) impliquen renunciar al reembolso de erogaciones que corresponden a la ITF;
  - g) permitan modificarlo sin consentimiento, salvo en beneficio del Usuario.

  Tampoco puede liberar a la ITF de responsabilidad por incumplimientos que le sean imputables. CONDUSEF puede ordenar la supresión de una cláusula, y la ITF debe acreditar la modificación del formato en 15 días hábiles.
- **Aplica a:** Legal
- **Verificación FE:** N/A
- **Verificación BE:** N/A, salvo que exista lógica que termine cuentas sin notificación previa: debe haber un aviso previo registrado antes de cerrar unilateralmente.
- **Evidencia para auditoría:** Dictamen legal del contrato frente a la TERCERA y registro de notificaciones previas a terminaciones unilaterales.

### REG-CDF-56 · Datos de contacto de CONDUSEF en carátula, contrato, folletos y Plataforma
- **Norma:** Disposiciones de carácter general de la CONDUSEF en materia de transparencia y sanas prácticas aplicables a las instituciones de tecnología financiera (CONDUSEF); Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** DCG Transparencia ITF art. 6 fr. VII inciso e; art. 39 fr. VIII; art. 45 fr. III inciso c; art. 46 fr. VII; Anexo 3 (campo 10 y guía punto 10); Disposición de Registros art. 73 — **Estado:** ⚠️ por validar. El Anexo 3 (2019) dice "01 800 999 8080 y 53400999" y "www.gob.mx/condusef", con el formato de marcación previo a 2019. La Disposición de Registros (2022), art. 73, dice "555340 0999 y 800 999 8080" y "asesoria@condusef.gob.mx". El sitio de CONDUSEF consultado el 07-12-2026 solo muestra "55 53 400 999" y "www.condusef.gob.mx". Falta confirmar con CONDUSEF qué datos usar, ya que el art. 6 fr. VII e dice que CONDUSEF notificará los cambios.
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DCG-FINTECH-072019.pdf · https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf · https://www.condusef.gob.mx/?p=contacto
- **Obligación:** El contrato, la carátula, los estados de cuenta, los folletos y la Plataforma incluyen los teléfonos, el sitio web y, en el contrato, el correo de CONDUSEF. Se deben actualizar cuando CONDUSEF notifique cambios.
- **Texto literal:** Bloque del Anexo 3 (carátula): "Comisión Nacional para la Protección y Defensa de los Usuarios de Servicios Financieros (CONDUSEF):" / "Teléfono: 01 800 999 8080 y 53400999. Página de Internet. www.gob.mx/condusef". El encabezado es literal. Los números y la URL deben ajustarse a los datos vigentes notificados por CONDUSEF; ver Estado.
- **Aplica a:** Contenido/Marca, Legal, FE, BE
- **Verificación FE:** Buscar teléfonos y URL de CONDUSEF con grep en todo el código. Deben salir de una sola constante o configuración, sin variantes inconsistentes (p. ej., "01 800" junto a "800").
- **Verificación BE:** Las plantillas PDF de carátula, estados de cuenta y contrato usan la misma constante.
- **Evidencia para auditoría:** Inventario de dónde aparecen los datos de CONDUSEF y la comunicación de CONDUSEF o validación legal que respalda los datos usados.

### REG-CDF-57 · Distintivo del Sistema Arbitral (solo si la ITF se adhiere)
- **Norma:** Disposición en materia de Registros ante la CONDUSEF (CONDUSEF)
- **Artículo:** Arts. 167, 168, 169 y 170 — **Estado:** ✅ verificado en texto oficial
- **Fuente:** https://www.condusef.gob.mx/documentos/marco_legal/DispRegistrosAnte-CONDUSEF.pdf
- **Obligación:** Si la ITF se inscribe en el Registro de Ofertas Públicas del Sistema Arbitral, debe:
  - usar el Distintivo en la publicidad, la documentación o el sitio de los productos inscritos;
  - poner su Oferta Pública a disposición de los Usuarios;
  - respetar la forma, el diseño y los colores del Distintivo;
  - no usarlo en productos no incluidos.
- **Aplica a:** Contenido/Marca, FE, Legal
- **Verificación FE:** El asset del Distintivo solo aparece en las páginas de productos inscritos y sin alteraciones de color ni proporción.
- **Verificación BE:** N/A
- **Evidencia para auditoría:** Constancia de inscripción de CONDUSEF y capturas de uso del Distintivo (o declaración de no adhesión).
