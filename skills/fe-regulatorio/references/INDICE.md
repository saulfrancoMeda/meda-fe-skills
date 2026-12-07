# Catálogo regulatorio IFPE — Índice

**Versión:** 1.0.0 · **Fecha de corte:** 2026-12-07 · **Requisitos:** 309 · **Con algún punto ⚠️ por validar:** 57

> Pre-revisión técnica para equipos de desarrollo. No es un dictamen legal. Todo reporte generado con este catálogo requiere visto bueno de Cumplimiento antes de declararse conforme.

## Dominios

| Archivo | Prefijo | Dominio | Requisitos | Con ⚠️ |
|---|---|---|---|---|
| [fin.md](fin.md) | REG-FIN | Ley Fintech y Disposiciones CNBV (operación, leyendas, publicidad, reportes) | 44 | 5 |
| [seg.md](seg.md) | REG-SEG | Seguridad de la información y canales (norma conjunta CNBV-Banxico para IFPE) | 57 | 3 |
| [bmx.md](bmx.md) | REG-BMX | Banco de México (Circular 12/2018, SPEI, comisiones, activos virtuales) | 72 | 19 |
| [cdf.md](cdf.md) | REG-CDF | CONDUSEF (transparencia, contratos, UNE, registros, publicidad) | 57 | 3 |
| [pld.md](pld.md) | REG-PLD | Prevención de lavado de dinero (Disposiciones art. 58 LRITF) | 42 | 2 |
| [dat.md](dat.md) | REG-DAT | Datos personales, contratación electrónica, open finance y transversales | 37 | 25 |

Otros archivos: [decisiones-clave.md](decisiones-clave.md) · [pendientes-cumplimiento.md](pendientes-cumplimiento.md) · [fuentes-monitoreadas.md](fuentes-monitoreadas.md) · [CHANGELOG.md](CHANGELOG.md)

## Matriz requisito × capa

Leyenda: ● aplica · ⚠️ = el requisito tiene algún punto por validar con Cumplimiento.

| ID | Requisito | FE | Mobile | BE | Contenido/Marca | Legal | Operación | Estado |
|---|---|---|---|---|---|---|---|---|
| [REG-FIN-01](fin.md) | Catálogo cerrado de operaciones permitidas a la IFPE | ● | ● | ● |  | ● | ● | ✅ |
| [REG-FIN-02](fin.md) | Nuevas operaciones solo con autorización específica | ● | ● | ● |  | ● | ● | ✅ |
| [REG-FIN-03](fin.md) | Moneda extranjera y activos virtuales solo con autorización previa de Banco de México | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-04](fin.md) | Divulgación de riesgos de activos virtuales (solo si se operan) | ● | ● |  | ● | ● |  | ✅ |
| [REG-FIN-05](fin.md) | Custodia y entrega de activos virtuales (solo si se operan) |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-06](fin.md) | Sobregiros: única forma de crédito y sin intereses ni comisiones | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-07](fin.md) | Prohibición de pagar intereses, rendimientos o beneficios monetarios por el saldo | ● | ● | ● | ● | ● |  | ✅ |
| [REG-FIN-08](fin.md) | Los recursos no son depósitos bancarios; emisión de FPE contra recepción | ● | ● | ● | ● | ● |  | ✅ |
| [REG-FIN-09](fin.md) | Programas de lealtad y prepagos no convertibles a dinero | ● | ● | ● | ● | ● |  | ✅ |
| [REG-FIN-10](fin.md) | Reembolso del saldo a solicitud del cliente | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-11](fin.md) | Designación de beneficiarios | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-12](fin.md) | Cuentas sin movimiento: cuenta global y beneficencia pública | ● | ● | ● |  | ● | ● | ✅ |
| [REG-FIN-13](fin.md) | Origen y destino de recursos; efectivo y transferencias con el exterior solo con autorización | ● | ● | ● |  | ● | ● | ✅ |
| [REG-FIN-14](fin.md) | Segregación de recursos de clientes y límite en cuentas a la vista |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-15](fin.md) | Registro de cuentas transaccional |  |  | ● |  |  | ● | ✅ |
| [REG-FIN-16](fin.md) | Comprobantes de operación o estados de cuenta electrónicos | ● | ● | ● |  |  |  | ✅ |
| [REG-FIN-17](fin.md) | Conservación de comprobantes por 10 años |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-18](fin.md) | Leyenda "Ni el Gobierno Federal…" en web, app, publicidad y contratos | ● | ● | ● | ● | ● |  | ✅ |
| [REG-FIN-19](fin.md) | Difusión notoria de que la IFPE está autorizada, regulada y supervisada | ● | ● |  | ● | ● |  | ✅ |
| [REG-FIN-20](fin.md) | Denominación social con "institución de fondos de pago electrónico" | ● | ● | ● | ● | ● |  | ✅ |
| [REG-FIN-21](fin.md) | Uso exclusivo de las expresiones ITF/IFPE: socios, co-branding y comisionistas | ● | ● |  | ● | ● |  | ✅ |
| [REG-FIN-22](fin.md) | No usar "banco", "crédito", "ahorro", "fiduciario" ni presentar el saldo como depósito | ● | ● |  | ● | ● |  | ✅ |
| [REG-FIN-23](fin.md) | Prohibición de información falsa o engañosa y reglas de promoción | ● | ● |  | ● | ● |  | ✅ |
| [REG-FIN-24](fin.md) | Información al cliente sobre riesgos y responsabilidades | ● | ● |  | ● | ● |  | ✅ |
| [REG-FIN-25](fin.md) | Uso de logotipos o emblemas de autoridades | ● | ● |  | ● | ● |  | ⚠️ |
| [REG-FIN-26](fin.md) | Comisiones: transparencia y prohibiciones expresas de la LRITF | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-27](fin.md) | Contratación por canales digitales: consentimiento expreso y contenido mínimo | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-28](fin.md) | Secreto financiero: solo cliente, representantes y apoderados | ● | ● | ● |  | ● | ● | ✅ |
| [REG-FIN-29](fin.md) | Uso de información de clientes para fines distintos a las Operaciones | ● | ● | ● |  | ● |  | ✅ |
| [REG-FIN-30](fin.md) | Atención de requerimientos de autoridades vía CNBV (aseguramiento, desbloqueo, transferencia) |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-31](fin.md) | Contratación de servicios con terceros (outsourcing): autorización, aviso, cláusulas y padrón |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-32](fin.md) | Comisionistas: operaciones, límites, identificación y listado público | ● | ● | ● |  | ● | ● | ✅ |
| [REG-FIN-33](fin.md) | Reportes regulatorios IFPE a la CNBV (Anexo 19 vía SITI) |  |  | ● |  |  | ● | ✅ |
| [REG-FIN-34](fin.md) | Entrega de información a CNBV/Banxico e inspección |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-35](fin.md) | Criterios contables IFPE (Anexo 7) |  |  | ● |  | ● | ● | ✅ |
| [REG-FIN-36](fin.md) | Publicación de estados financieros en la página de Internet con leyendas obligatorias | ● |  | ● | ● |  | ● | ✅ |
| [REG-FIN-37](fin.md) | Auditoría externa de estados financieros |  |  |  |  | ● | ● | ✅ |
| [REG-FIN-38](fin.md) | Capital mínimo suscrito y pagado |  |  |  |  | ● | ● | ✅ |
| [REG-FIN-39](fin.md) | Capital neto (índice de capitalización) |  |  |  |  | ● | ● | ⚠️ |
| [REG-FIN-40](fin.md) | Gobierno corporativo: consejo, consejeros independientes, director general y comité de auditoría |  |  |  |  | ● | ● | ⚠️ |
| [REG-FIN-41](fin.md) | Control interno, administración de riesgos y conflictos de interés | ● |  | ● |  | ● | ● | ⚠️ |
| [REG-FIN-42](fin.md) | Cambios en la tenencia accionaria |  |  |  |  | ● |  | ✅ |
| [REG-FIN-43](fin.md) | Inicio de operaciones y continuidad de la autorización |  |  |  |  | ● | ● | ✅ |
| [REG-FIN-44](fin.md) | Interfaces de programación (APIs) estandarizadas — finanzas abiertas | ● |  | ● |  | ● |  | ⚠️ |
| [REG-SEG-01](seg.md) | Marco aplicable a IFPE: DIFPE, no el Título Tercero de la CUITF | ● | ● | ● |  | ● | ● | ✅ |
| [REG-SEG-02](seg.md) | Notificación de cargos (transferencias y retiros) en un máximo de 5 segundos | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-03](seg.md) | Notificación de cambios de medio de notificación, contratación de servicios y cambios en factores | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-04](seg.md) | Las notificaciones no incluyen Información Personal ni Sensible |  | ● | ● | ● |  |  | ✅ |
| [REG-SEG-05](seg.md) | Deshabilitar notificaciones solo con solicitud autenticada y aviso previo de riesgos | ● | ● | ● | ● |  |  | ✅ |
| [REG-SEG-06](seg.md) | Contraseñas como Factor de Autenticación: composición mínima | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-07](seg.md) | Cuestionarios como factor (centro de atención, chat, agentes automatizados) | ● |  | ● |  |  | ● | ✅ |
| [REG-SEG-08](seg.md) | OTP y factores de posesión (dispositivo) | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-09](seg.md) | Biometría como Factor de Autenticación: requiere autorización previa CNBV-Banxico |  | ● | ● |  | ● |  | ✅ |
| [REG-SEG-10](seg.md) | Acceso al canal: Identificador de Cliente único + 1 factor, con evidencia de la autenticación | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-11](seg.md) | Operaciones que exigen dos factores independientes (step-up) | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-12](seg.md) | Ciclo de vida de factores: entrega, desbloqueo, restablecimiento y contraseñas temporales | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-13](seg.md) | Reconocimiento de la institución antes de autenticarse (anti-phishing) | ● | ● | ● | ● |  |  | ✅ |
| [REG-SEG-14](seg.md) | Mostrar fecha y hora del último acceso y nombre del cliente al entrar | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-15](seg.md) | Cierre automático de sesión por inactividad de más de 5 minutos, informando el motivo | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-16](seg.md) | Cierre de sesión por cambios en parámetros de comunicación (posible robo de sesión) | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-17](seg.md) | Prohibición de sesiones simultáneas en el mismo canal | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-18](seg.md) | Bloqueo por intentos fallidos: 3 intentos, 10 minutos, 1 intento más y luego bloqueo permanente | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-19](seg.md) | Aviso al salir hacia servicios de terceros mediante enlaces | ● | ● |  | ● |  |  | ✅ |
| [REG-SEG-20](seg.md) | Ocultamiento de credenciales, independencia de factores e invalidación al cancelar | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-21](seg.md) | Almacenamiento irreversible de factores de autenticación |  | ● | ● |  |  |  | ✅ |
| [REG-SEG-22](seg.md) | Desactivación y reactivación temporal de operaciones por el propio cliente | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-23](seg.md) | Segregación de redes y de ambientes productivos, de desarrollo y de pruebas |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-24](seg.md) | Configuración segura y principio de mínimo privilegio |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-25](seg.md) | Protección de aplicaciones contra ataques (inyección, manipulación de sesión, fuga de información, escalamiento) | ● | ● | ● |  |  |  | ✅ |
| [REG-SEG-26](seg.md) | Cifrado de Información Personal y Sensible, imágenes de identificaciones y biometría | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-27](seg.md) | Llaves criptográficas y descifrado bajo control exclusivo del CISO |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-28](seg.md) | Disociación entre datos personales y datos de operaciones |  |  | ● |  |  |  | ✅ |
| [REG-SEG-29](seg.md) | Confidencialidad de factores frente a personal y terceros; nunca pedirlos al cliente | ● |  | ● | ● |  | ● | ✅ |
| [REG-SEG-30](seg.md) | Controles de infraestructura: antimalware, lista blanca de software, puertos físicos y borrado seguro |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-31](seg.md) | Escaneo de vulnerabilidades cada 2 meses y antes de pasar cambios a producción | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-32](seg.md) | Control de acceso lógico y auditoría automática de accesos a datos de clientes | ● |  | ● |  |  | ● | ✅ |
| [REG-SEG-33](seg.md) | Políticas de seguridad para el personal |  |  |  |  | ● | ● | ✅ |
| [REG-SEG-34](seg.md) | Protocolos de comunicación cifrados punto a punto | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-SEG-35](seg.md) | Integridad y autenticidad de procesos y de la comunicación entre componentes |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-36](seg.md) | Ciclo de desarrollo seguro (SDLC) y análisis estático en cada actualización | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-37](seg.md) | Funcionalidades de seguridad obligatorias en los sistemas |  |  | ● |  |  |  | ✅ |
| [REG-SEG-38](seg.md) | Vigencia de componentes de seguridad y detección de alteraciones |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-39](seg.md) | Bitácora de Usuarios de la Infraestructura Tecnológica (personal interno y componentes) | ● |  | ● |  |  | ● | ✅ |
| [REG-SEG-40](seg.md) | Bitácora de actividad de Clientes y entrega al cliente en 10 días hábiles | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-41](seg.md) | Bitácora de operaciones de sistemas y bloqueo de transmisiones que no cumplan criterios de seguridad |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-42](seg.md) | Gobierno de seguridad: Política Estratégica, Plan Director de Seguridad, CISO e indicadores |  |  | ● |  | ● | ● | ✅ |
| [REG-SEG-43](seg.md) | Perfiles de acceso, segregación funcional y accesos privilegiados por excepción | ● |  | ● |  |  | ● | ✅ |
| [REG-SEG-44](seg.md) | Procedimiento de atención de incidentes con preservación de evidencia |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-45](seg.md) | Evaluación o auditoría anual de seguridad informática (también de terceros) |  |  |  |  | ● | ● | ✅ |
| [REG-SEG-46](seg.md) | Pruebas de penetración al menos cada 2 años por un tercero con personal certificado | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-47](seg.md) | Plan de Continuidad de Negocio: RTO de 2 horas o menos para procesos críticos y RPO sin pérdida de operaciones | ● |  | ● |  |  | ● | ✅ |
| [REG-SEG-48](seg.md) | Registro de eventos, incidentes, contingencias y vulnerabilidades, conservado 10 años |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-49](seg.md) | Reporte de incidentes de seguridad a Banxico y CNBV |  |  | ● |  | ● | ● | ✅ |
| [REG-SEG-50](seg.md) | Aviso a clientes por vulneración de sus datos en un máximo de 24 horas | ● | ● | ● | ● |  | ● | ✅ |
| [REG-SEG-51](seg.md) | Contingencias operativas: aviso a autoridades, a clientes y en el sitio web | ● | ● | ● | ● |  | ● | ✅ |
| [REG-SEG-52](seg.md) | Evaluación de cumplimiento cada 2 años por un Tercero Independiente |  |  |  |  | ● | ● | ✅ |
| [REG-SEG-53](seg.md) | Envío de documentos a las autoridades con firma electrónica y cifrado |  |  |  |  | ● | ● | ✅ |
| [REG-SEG-54](seg.md) | Conservación de comprobantes de operaciones por 10 años | ● | ● | ● |  |  | ● | ✅ |
| [REG-SEG-55](seg.md) | Reportes regulatorios IFPE a la CNBV (R24 operativo, R26 comisionistas, R27 reclamaciones) vía SITI |  |  | ● |  |  | ● | ✅ |
| [REG-SEG-56](seg.md) | APIs de datos abiertos: seguridad (si la IFPE es "Proveedor de Datos") |  |  | ● |  | ● | ● | ⚠️ |
| [REG-SEG-57](seg.md) | Plataforma de persona moral: identificador y factores propios por usuario autorizado | ● |  | ● |  | ● |  | ⚠️ |
| [REG-BMX-01](bmx.md) | Equivalencia de obligaciones del Participante Indirecto | ● | ● | ● |  | ● | ● | ✅ |
| [REG-BMX-02](bmx.md) | Canal seguro, credenciales y trazabilidad hacia el Participante directo |  |  | ● |  |  | ● | ⚠️ |
| [REG-BMX-03](bmx.md) | Instrucciones de transferencia del Cliente Indirecto (campos, automatización, 2 factores, tiempos) | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-04](bmx.md) | Integridad de la instrucción: sin modificaciones ni envíos sin instrucción del cliente |  |  | ● |  |  | ● | ✅ |
| [REG-BMX-05](bmx.md) | Identificación del ordenante en la orden y validación de nombre por el directo |  |  | ● |  | ● | ● | ✅ |
| [REG-BMX-06](bmx.md) | Expedientes de Clientes Indirectos |  |  | ● |  | ● | ● | ✅ |
| [REG-BMX-07](bmx.md) | Información periódica al Participante directo (métricas mensuales) |  |  | ● |  |  | ● | ✅ |
| [REG-BMX-08](bmx.md) | Umbrales que obligan al Indirecto a ser Participante directo |  |  | ● |  | ● | ● | ✅ |
| [REG-BMX-09](bmx.md) | Amenazas, contingencias e incidentes en la conexión |  |  | ● |  |  | ● | ✅ |
| [REG-BMX-10](bmx.md) | Terminación del servicio: aviso a Clientes Indirectos |  |  | ● | ● |  | ● | ✅ |
| [REG-BMX-11](bmx.md) | Uso de marcas y prohibición de prestar SPEI a terceros vía cuentas de clientes |  |  | ● | ● | ● | ● | ✅ |
| [REG-BMX-12](bmx.md) | Controles de seguridad de Canales Electrónicos | ● | ● | ● |  |  | ● | ✅ |
| [REG-BMX-13](bmx.md) | Bitácoras generales de operación en Canales Electrónicos (≥ 1 año) y control de acceso | ● | ● | ● |  |  | ● | ✅ |
| [REG-BMX-14](bmx.md) | "Requisito 11" — Huella digital de cada Solicitud de Envío | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-15](bmx.md) | "Requisito 12" — Bitácoras detalladas de Órdenes de Transferencia y Solicitudes de Envío | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-16](bmx.md) | Revisión anual de bitácoras y escalamiento de eventos inusuales |  |  | ● |  |  | ● | ✅ |
| [REG-BMX-17](bmx.md) | Contrato de Canales Electrónicos: contenido mínimo | ● |  |  | ● | ● |  | ✅ |
| [REG-BMX-18](bmx.md) | Resguardo y no exhibición de elementos de verificación de identidad | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-19](bmx.md) | Elementos de verificación permitidos e inicio de sesión | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-20](bmx.md) | Segundo factor por Solicitud de Envío | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-21](bmx.md) | Límites configurables por el cliente y pre-registro de beneficiarios | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-22](bmx.md) | Notificaciones al cliente en ≤ 10 segundos | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-23](bmx.md) | Monitoreo transaccional antifraude y reporte de robo, extravío u operaciones no reconocidas | ● | ● | ● |  |  | ● | ✅ |
| [REG-BMX-24](bmx.md) | Bloqueo tras 5 intentos fallidos consecutivos | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-25](bmx.md) | Cierre de sesión por inactividad (≤ 20 min) o por cambio de parámetros de comunicación | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-26](bmx.md) | Procesamiento automatizado y contingencia manual controlada |  |  | ● |  |  | ● | ✅ |
| [REG-BMX-27](bmx.md) | Seguridad de la app móvil (CoDi y DiMo) |  | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-28](bmx.md) | Infraestructura tecnológica y ciberresiliencia (58a. I.A) |  |  | ● |  |  | ● | ⚠️ |
| [REG-BMX-29](bmx.md) | Gestión del riesgo operacional y continuidad (RTO ≤ 2 h) |  |  | ● |  |  | ● | ⚠️ |
| [REG-BMX-30](bmx.md) | Datos de la Solicitud de Envío | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-31](bmx.md) | Validación de la solicitud y aviso de estado en ≤ 10 s | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-32](bmx.md) | Información al aceptar o rechazar (Clave de Rastreo, hora, últimos 3 dígitos, CEP con leyenda) | ● | ● | ● | ● |  |  | ✅ |
| [REG-BMX-33](bmx.md) | Clave de Rastreo: unicidad, reintentos y presentación | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-34](bmx.md) | Envío de la orden en ≤ 30 s; operaciones programadas y cancelación con fondos disponibles en ≤ 10 s | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-35](bmx.md) | Contenido de la Orden de Transferencia |  |  | ● |  |  |  | ⚠️ |
| [REG-BMX-36](bmx.md) | Órdenes eliminadas: aviso en ≤ 10 s y reintento | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-37](bmx.md) | Indisponibilidad: no aceptar solicitudes y avisar en ≤ 60 s | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-38](bmx.md) | Abono al beneficiario en ≤ 30 s y aviso en ≤ 5 s | ● | ● | ● | ● |  |  | ✅ |
| [REG-BMX-39](bmx.md) | Devoluciones de órdenes no acreditadas (causas, plazos y reingreso al ordenante) | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-40](bmx.md) | Devolución de transferencias acreditadas (no reconocidas por el beneficiario) | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-41](bmx.md) | Compensación por demora |  |  | ● |  |  | ● | ✅ |
| [REG-BMX-42](bmx.md) | Información de cada Orden Aceptada por SPEI (Regla 83a.) | ● | ● | ● | ● |  |  | ✅ |
| [REG-BMX-43](bmx.md) | Publicación de la información en portal y app; medios de aclaración | ● | ● | ● | ● |  |  | ✅ |
| [REG-BMX-44](bmx.md) | Comprobante Electrónico de Pago (CEP) | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-45](bmx.md) | Horarios de servicio y huso horario | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-BMX-46](bmx.md) | Comisiones vinculadas a transferencias SPEI | ● | ● | ● | ● | ● |  | ✅ |
| [REG-BMX-47](bmx.md) | CLABE: asignación, unicidad y dígito verificador | ● | ● | ● |  |  |  | ⚠️ |
| [REG-BMX-48](bmx.md) | Transferencias solo con número celular (DiMo) y asociación de celulares | ● | ● | ● |  | ● |  | ⚠️ |
| [REG-BMX-49](bmx.md) | CoDi (Cobro Digital) |  | ● | ● | ● | ● |  | ⚠️ |
| [REG-BMX-50](bmx.md) | Homologación de la experiencia de usuario en transferencias móviles (Guías Banxico) |  | ● | ● | ● |  |  | ✅ |
| [REG-BMX-51](bmx.md) | Uso legítimo de transferencias y prevención de recolección de datos de beneficiarios |  |  | ● |  | ● | ● | ✅ |
| [REG-BMX-52](bmx.md) | Confidencialidad de la información SPEI y del Manual | ● |  | ● |  | ● | ● | ✅ |
| [REG-BMX-53](bmx.md) | Clientes que operan activos virtuales: identificación y validaciones adicionales |  |  | ● |  | ● | ● | ✅ |
| [REG-BMX-54](bmx.md) | Auditoría bienal y verificación del Participante Indirecto | ● |  | ● |  | ● | ● | ⚠️ |
| [REG-BMX-55](bmx.md) | Niveles de cuenta y límites de abonos y saldo | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-56](bmx.md) | Emisión de FPE y abono en ≤ 3 segundos; medios de fondeo |  |  | ● |  | ● |  | ✅ |
| [REG-BMX-57](bmx.md) | Medios de disposición; retiro diario gratuito y retiro total el mismo día | ● | ● | ● | ● |  |  | ✅ |
| [REG-BMX-58](bmx.md) | Sobregiro máximo de 15 UDIS |  |  | ● |  |  |  | ✅ |
| [REG-BMX-59](bmx.md) | Beneficios no monetarios; prohibición de efectos equivalentes a intereses | ● | ● | ● | ● | ● |  | ✅ |
| [REG-BMX-60](bmx.md) | Cierre de cuenta a solicitud del cliente | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-61](bmx.md) | Transferencias de FPE (entre cuentas de la misma IFPE) y notificación | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-62](bmx.md) | Cargos no reconocidos: abono a más tardar el 2.º día hábil | ● | ● | ● |  |  | ● | ✅ |
| [REG-BMX-63](bmx.md) | Obligaciones por umbral de operación (interconexión, celular, identificación unívoca) |  |  | ● |  | ● | ● | ✅ |
| [REG-BMX-64](bmx.md) | Tarjetas: entrega desactivada, uso y bloqueos configurables | ● | ● | ● |  |  |  | ✅ |
| [REG-BMX-65](bmx.md) | Domiciliación: contratación, cancelación y objeciones | ● | ● | ● | ● |  |  | ✅ |
| [REG-BMX-66](bmx.md) | Robo o extravío de tarjeta y reclamaciones: abono y dictamen | ● | ● | ● |  |  | ● | ✅ |
| [REG-BMX-67](bmx.md) | Operaciones en moneda extranjera |  |  | ● |  | ● |  | ✅ |
| [REG-BMX-68](bmx.md) | Activos virtuales | ● | ● | ● | ● | ● |  | ✅ |
| [REG-BMX-69](bmx.md) | Operaciones transfronterizas y FPE del exterior | ● |  | ● | ● |  |  | ✅ |
| [REG-BMX-70](bmx.md) | Reportes a Banxico (información transaccional y número de cuentas) |  |  | ● |  |  | ● | ⚠️ |
| [REG-BMX-71](bmx.md) | Contratación por vía remota | ● | ● | ● |  | ● |  | ✅ |
| [REG-BMX-72](bmx.md) | Registro de comisiones ante Banxico | ● | ● | ● | ● | ● |  | ✅ |
| [REG-CDF-01](cdf.md) | Términos y Condiciones de uso de la Plataforma: contenido mínimo | ● | ● |  | ● | ● |  | ✅ |
| [REG-CDF-02](cdf.md) | Aviso a CONDUSEF de fallas en la Plataforma de 24 horas o más |  |  | ● |  |  | ● | ✅ |
| [REG-CDF-03](cdf.md) | Información institucional obligatoria en la Plataforma y en el sitio web | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-04](cdf.md) | Información previa a la contratación | ● | ● |  | ● | ● |  | ✅ |
| [REG-CDF-05](cdf.md) | Contrato de adhesión: requisitos de forma, lenguaje claro y accesibilidad | ● | ● |  |  | ● |  | ✅ |
| [REG-CDF-06](cdf.md) | Contrato de adhesión: contenido mínimo común | ● |  | ● |  | ● |  | ✅ |
| [REG-CDF-07](cdf.md) | Contrato de cuenta de fondos de pago electrónico: contenido específico | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-08](cdf.md) | Carátula de la cuenta de FPE (formato del Anexo 3) | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-09](cdf.md) | Leyendas de advertencia obligatorias para FPE | ● |  | ● | ● | ● |  | ✅ |
| [REG-CDF-10](cdf.md) | Consentimiento expreso para contratar; prohibición del consentimiento tácito | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-11](cdf.md) | Formulario de contratación digital de la cuenta de FPE | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-12](cdf.md) | Envío del contrato y la carátula al correo el mismo día de la contratación | ● | ● | ● |  |  | ● | ✅ |
| [REG-CDF-13](cdf.md) | Modelos de contrato vigentes disponibles en la Plataforma | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-14](cdf.md) | Registro previo en RECA y número de registro visible y vigente | ● |  | ● |  | ● | ● | ✅ |
| [REG-CDF-15](cdf.md) | Información gratuita para prevenir riesgos tecnológicos, cibernéticos y de fraude | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-16](cdf.md) | Notificación de transferencias al emisor y al receptor al ejecutarse | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-17](cdf.md) | Productos o servicios adicionales y ligados: información y no condicionamiento | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-18](cdf.md) | Consentimiento independiente para publicidad y uso mercadotécnico de datos | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-19](cdf.md) | Consulta del REUS antes de enviar publicidad y prohibiciones de contacto |  |  | ● | ● |  | ● | ✅ |
| [REG-CDF-20](cdf.md) | Reportes mensuales de actividades publicitarias al REUS |  |  | ● |  |  | ● | ✅ |
| [REG-CDF-21](cdf.md) | Modificaciones al contrato: aviso con 30 días, pop-up en app y anuncio en el sitio web | ● | ● | ● | ● | ● |  | ✅ |
| [REG-CDF-22](cdf.md) | Nuevas comisiones o incrementos: aviso con 30 días y derecho a terminar | ● | ● | ● |  |  | ● | ✅ |
| [REG-CDF-23](cdf.md) | Cancelación sin responsabilidad dentro de 10 días hábiles | ● | ● | ● |  | ● |  | ✅ |
| [REG-CDF-24](cdf.md) | Terminación anticipada por medios digitales: folio, fecha y hora, sin condicionamientos | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-25](cdf.md) | Terminación de cuenta de FPE: saldos, entrega del saldo y cancelación de medios y domiciliaciones | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-26](cdf.md) | Liga "Consulta los Costos y las Comisiones de nuestros productos" en la página principal | ● |  | ● | ● |  |  | ✅ |
| [REG-CDF-27](cdf.md) | Apartado en la app "Consulta los Costos y Comisiones de nuestros productos" |  | ● |  | ● |  |  | ✅ |
| [REG-CDF-28](cdf.md) | Monto de la comisión informado antes de cada operación; prohibición de cobrar comisiones no consentidas | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-29](cdf.md) | Comprobantes de operación: entrega inmediata y disponibilidad para consulta y descarga | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-30](cdf.md) | Comprobantes de operación: contenido mínimo y texto ampliable | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-31](cdf.md) | Estados de cuenta: emisión gratuita, periodicidad y envío | ● | ● | ● |  |  | ● | ✅ |
| [REG-CDF-32](cdf.md) | Estados de cuenta y movimientos: histórico disponible y saldo en tiempo real | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-33](cdf.md) | Estados de cuenta: contenido mínimo general y aviso UNE/CONDUSEF |  |  | ● | ● | ● |  | ✅ |
| [REG-CDF-34](cdf.md) | Estados de cuenta de FPE: contenido adicional |  |  | ● |  |  |  | ✅ |
| [REG-CDF-35](cdf.md) | Publicidad: requisitos generales y promociones | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-36](cdf.md) | Promociones sujetas a requisitos: leyenda obligatoria | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-37](cdf.md) | Prohibición de información engañosa, falsa u omisa (incluido el uso del nombre de CONDUSEF) | ● | ● |  | ● | ● |  | ✅ |
| [REG-CDF-38](cdf.md) | Folletos informativos digitales para cuentas asociadas a tarjeta | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-39](cdf.md) | Contactos de la UNE y de CONDUSEF visibles en la Plataforma | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-40](cdf.md) | "Aviso de Datos de la UNE" del REUNE publicado sin alteraciones en la página principal o pantalla de inicio | ● | ● |  | ● |  | ● | ✅ |
| [REG-CDF-41](cdf.md) | Registro, validación mensual y actualización de los datos de la UNE en el REUNE |  |  |  | ● |  | ● | ✅ |
| [REG-CDF-42](cdf.md) | Atención de la UNE: acuse, folio consecutivo, plazos de respuesta y respuesta razonada | ● | ● | ● |  |  | ● | ✅ |
| [REG-CDF-43](cdf.md) | Conservación de expedientes por 6 años e Informe Trimestral al REUNE vía API |  |  | ● |  |  | ● | ✅ |
| [REG-CDF-44](cdf.md) | Procedimiento de aclaraciones del art. 23 LTOSF | ● | ● | ● |  |  | ● | ✅ |
| [REG-CDF-45](cdf.md) | Atención de controversias presentadas ante CONDUSEF (Plataforma de Usuarios Fintech / SIGE) |  |  | ● |  |  | ● | ⚠️ |
| [REG-CDF-46](cdf.md) | Buró de Entidades Financieras: publicación en el sitio y en las Plataformas | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-47](cdf.md) | Fichas técnicas de productos (IFIT) para el Buró: alta, actualización y validación |  |  |  | ● |  | ● | ✅ |
| [REG-CDF-48](cdf.md) | SIPRES: validación mensual y actualización de datos corporativos y de localización |  |  |  |  |  | ● | ✅ |
| [REG-CDF-49](cdf.md) | Accesibilidad de la Plataforma (contraste, ampliación de texto y teclado) | ● | ● |  |  |  |  | ✅ |
| [REG-CDF-50](cdf.md) | Aviso del límite de inactividad y de la caducidad de sesión | ● | ● | ● |  |  |  | ✅ |
| [REG-CDF-51](cdf.md) | Preguntas frecuentes, idioma español y glosario | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-52](cdf.md) | Simuladores (si existen) | ● | ● |  | ● |  |  | ✅ |
| [REG-CDF-53](cdf.md) | Cookies, avisos y ventanas emergentes | ● | ● |  |  | ● |  | ✅ |
| [REG-CDF-54](cdf.md) | Sanas prácticas operativas: horarios, cancelación de tarjetas, no discriminación y contacto por actualización de datos | ● | ● | ● |  |  | ● | ✅ |
| [REG-CDF-55](cdf.md) | Prohibición de cláusulas abusivas en contratos de adhesión |  |  |  |  | ● |  | ⚠️ |
| [REG-CDF-56](cdf.md) | Datos de contacto de CONDUSEF en carátula, contrato, folletos y Plataforma | ● |  | ● | ● | ● |  | ⚠️ |
| [REG-CDF-57](cdf.md) | Distintivo del Sistema Arbitral (solo si la ITF se adhiere) | ● |  |  | ● | ● |  | ✅ |
| [REG-PLD-01](pld.md) | Evaluación de riesgos PLD/FT (enfoque basado en riesgo), incluso antes de lanzar productos o canales |  |  | ● |  | ● | ● | ✅ |
| [REG-PLD-02](pld.md) | No operar sin identificación completa; no se permiten cuentas anónimas | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-03](pld.md) | Expediente de persona física mexicana o extranjera residente (datos y documentos mínimos) | ● | ● | ● |  | ● |  | ✅ |
| [REG-PLD-04](pld.md) | Expediente de persona física extranjera no residente | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-05](pld.md) | Expediente de persona moral mexicana (incluida la e.firma) | ● |  | ● |  | ● |  | ✅ |
| [REG-PLD-06](pld.md) | Persona moral extranjera y régimen simplificado del Anexo 1 | ● |  | ● |  | ● |  | ✅ |
| [REG-PLD-07](pld.md) | Propietario Real / Beneficiario controlador | ● |  | ● |  | ● |  | ✅ |
| [REG-PLD-08](pld.md) | Terceros autorizados, proveedores de recursos, beneficiarios, mandatos e instrumentos a terceros | ● |  | ● |  | ● |  | ✅ |
| [REG-PLD-09](pld.md) | Niveles de cuenta y régimen simplificado (umbrales en UDIs) | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-10](pld.md) | Geolocalización del dispositivo | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-11](pld.md) | Captura remota de documentos y conservación como Mensaje de Datos | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-12](pld.md) | Validación de datos y verificación de autenticidad de documentos (identificación no presencial) | ● | ● | ● | ● |  |  | ✅ |
| [REG-PLD-13](pld.md) | Requisitos técnicos de identificación no presencial (INE/Lista Nominal, RENAPO, biometría, prueba de vida, videollamada) | ● | ● | ● |  | ● |  | ⚠️ |
| [REG-PLD-14](pld.md) | Entrevista para cuentas con efectivo, Activos Virtuales o transferencias internacionales | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-15](pld.md) | Actualización del expediente | ● | ● | ● |  |  | ● | ✅ |
| [REG-PLD-16](pld.md) | Personas Políticamente Expuestas (nacionales y extranjeras) | ● | ● | ● |  |  | ● | ✅ |
| [REG-PLD-17](pld.md) | Clasificación del grado de riesgo del Cliente | ● |  | ● |  |  |  | ✅ |
| [REG-PLD-18](pld.md) | Conocimiento del Cliente y perfil transaccional | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-19](pld.md) | Medidas reforzadas para Clientes de riesgo alto y operaciones de alto riesgo | ● |  | ● |  |  | ● | ✅ |
| [REG-PLD-20](pld.md) | Sistema de alertas, monitoreo y agrupación de operaciones (umbral IFPE 7,500 UDIs) |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-21](pld.md) | Sistemas automatizados PLD: funciones mínimas y seguridad |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-22](pld.md) | Seguimiento de Instrumentos de Disposición (IFPE) |  |  | ● |  |  |  | ✅ |
| [REG-PLD-23](pld.md) | Cuenta concentradora y operación a través de terceros o comisionistas |  |  | ● |  | ● | ● | ✅ |
| [REG-PLD-24](pld.md) | Lista de Personas Bloqueadas (LPB): consulta en el alta, en las operaciones y en cada actualización | ● |  | ● |  |  | ● | ✅ |
| [REG-PLD-25](pld.md) | LPB: suspensión inmediata, reporte en 24 horas, aviso al Cliente y reanudación | ● | ● | ● | ● |  | ● | ✅ |
| [REG-PLD-26](pld.md) | Operaciones Inusuales: criterios, dictamen y reporte |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-27](pld.md) | Reporte de 24 horas |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-28](pld.md) | Operaciones Internas Preocupantes y canal de avisos del personal |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-29](pld.md) | Reporte de Operaciones Relevantes (efectivo ≥ USD 5,000) y reporte en ceros |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-30](pld.md) | Formato y transmisión de reportes a la UIF vía CNBV (SITI) |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-31](pld.md) | Reportes de efectivo en moneda extranjera, transferencias internacionales y Activos Virtuales |  |  | ● |  |  | ● | ⚠️ |
| [REG-PLD-32](pld.md) | Transmisión de dinero (art. 81-A Bis LGOAAC): datos de ordenante y beneficiario por tramo | ● | ● | ● |  |  |  | ✅ |
| [REG-PLD-33](pld.md) | Confidencialidad de reportes y prohibición de alertar al Cliente (tipping off) | ● | ● | ● | ● |  | ● | ✅ |
| [REG-PLD-34](pld.md) | Conservación de información (plazos y punto de inicio) |  |  | ● |  | ● | ● | ✅ |
| [REG-PLD-35](pld.md) | Requerimientos de autoridad, aseguramientos e información a la SHCP o CNBV |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-36](pld.md) | Comité de Comunicación y Control |  |  |  |  | ● | ● | ✅ |
| [REG-PLD-37](pld.md) | Oficial de Cumplimiento |  |  | ● |  | ● | ● | ✅ |
| [REG-PLD-38](pld.md) | Capacitación y difusión |  |  |  |  |  | ● | ✅ |
| [REG-PLD-39](pld.md) | Auditoría PLD anual (interna o tercero independiente) |  |  | ● |  |  | ● | ✅ |
| [REG-PLD-40](pld.md) | Manual de Cumplimiento, políticas y personal |  |  |  |  | ● | ● | ✅ |
| [REG-PLD-41](pld.md) | LFPIORPI: aplicabilidad a la IFPE |  |  |  |  | ● |  | ✅ |
| [REG-PLD-42](pld.md) | Intercambio de información con otras ITF y entidades |  |  | ● |  | ● |  | ✅ |
| [REG-DAT-01](dat.md) | Aviso de privacidad integral con contenido mínimo | ● | ● | ● | ● | ● |  | ⚠️ |
| [REG-DAT-02](dat.md) | Aviso simplificado en el momento de recabar por medios electrónicos | ● | ● | ● | ● |  |  | ⚠️ |
| [REG-DAT-03](dat.md) | Diseño no inductivo del aviso y del consentimiento | ● | ● | ● | ● |  |  | ⚠️ |
| [REG-DAT-04](dat.md) | Evidencia de puesta a disposición del aviso y de obtención del consentimiento | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-DAT-05](dat.md) | Cambios al aviso y tratamiento para nuevas finalidades | ● | ● | ● |  | ● |  | ⚠️ |
| [REG-DAT-06](dat.md) | Consentimiento expreso para datos financieros o patrimoniales | ● | ● | ● |  | ● |  | ✅ |
| [REG-DAT-07](dat.md) | Biometría: consentimiento expreso y por escrito y limitación del tratamiento | ● | ● | ● |  | ● | ● | ⚠️ |
| [REG-DAT-08](dat.md) | Finalidades primarias y secundarias y mecanismo de negativa | ● | ● | ● | ● |  |  | ⚠️ |
| [REG-DAT-09](dat.md) | Revocación del consentimiento | ● | ● | ● |  |  |  | ⚠️ |
| [REG-DAT-10](dat.md) | Proporcionalidad y minimización | ● | ● | ● |  |  |  | ⚠️ |
| [REG-DAT-11](dat.md) | Cookies, web beacons y SDKs de rastreo | ● | ● | ● | ● |  |  | ⚠️ |
| [REG-DAT-12](dat.md) | Decisiones automatizadas sin intervención humana | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-DAT-13](dat.md) | Medios y área responsable para derechos ARCO | ● | ● | ● |  | ● | ● | ⚠️ |
| [REG-DAT-14](dat.md) | Plazos de respuesta ARCO |  |  | ● |  |  | ● | ✅ |
| [REG-DAT-15](dat.md) | Cancelación, bloqueo y supresión | ● |  | ● |  |  | ● | ⚠️ |
| [REG-DAT-16](dat.md) | Plazos de conservación y supresión al cumplirse la finalidad | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-DAT-17](dat.md) | Datos de terceros obtenidos indirectamente (agenda de contactos, beneficiarios, referidos) | ● | ● | ● |  | ● |  | ⚠️ |
| [REG-DAT-18](dat.md) | Transferencias a terceros | ● |  | ● |  | ● |  | ⚠️ |
| [REG-DAT-19](dat.md) | Encargados, remisiones y cómputo en la nube | ● | ● | ● |  | ● | ● | ⚠️ |
| [REG-DAT-20](dat.md) | Medidas de seguridad de datos personales | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-DAT-21](dat.md) | Deber de confidencialidad de quienes tratan datos | ● |  | ● |  | ● | ● | ✅ |
| [REG-DAT-22](dat.md) | Vulneraciones de seguridad: aviso inmediato al titular | ● | ● | ● |  |  | ● | ⚠️ |
| [REG-DAT-23](dat.md) | Personas morales y sus representantes (plataforma PM) | ● |  | ● |  | ● |  | ⚠️ |
| [REG-DAT-24](dat.md) | Secreto financiero (confidencialidad de operaciones de la ITF) | ● | ● | ● |  | ● | ● | ✅ |
| [REG-DAT-25](dat.md) | Prohibición de usar información financiera de Clientes para fines distintos sin autorización expresa | ● | ● | ● |  |  | ● | ✅ |
| [REG-DAT-26](dat.md) | Validez de la contratación y firma por mensajes de datos | ● | ● | ● |  | ● |  | ✅ |
| [REG-DAT-27](dat.md) | Atribución del mensaje de datos al cliente | ● | ● | ● |  | ● |  | ✅ |
| [REG-DAT-28](dat.md) | Perfeccionamiento del contrato, recepción y acuse | ● | ● | ● |  |  |  | ✅ |
| [REG-DAT-29](dat.md) | Integridad, original y conservación por 10 años conforme a NOM-151 |  |  | ● |  | ● | ● | ✅ |
| [REG-DAT-30](dat.md) | Firma electrónica avanzada (LFEA): no es requisito para contratar con clientes | ● |  | ● |  | ● |  | ✅ |
| [REG-DAT-31](dat.md) | Open finance: APIs de datos financieros abiertos | ● |  | ● |  | ● | ● | ⚠️ |
| [REG-DAT-32](dat.md) | Open finance: datos transaccionales solo con autorización expresa y corte de acceso | ● | ● | ● |  | ● | ● | ⚠️ |
| [REG-DAT-33](dat.md) | Open finance: datos agregados y estado de la regulación secundaria |  |  | ● |  | ● |  | ⚠️ |
| [REG-DAT-34](dat.md) | Accesibilidad digital y no discriminación | ● | ● | ● | ● |  | ● | ⚠️ |
| [REG-DAT-35](dat.md) | Conservación de contabilidad y documentación fiscal y mercantil |  |  | ● |  |  | ● | ✅ |
| [REG-DAT-36](dat.md) | Protección al consumidor: LFPC no aplica; la competencia es de CONDUSEF |  |  |  | ● | ● |  | ✅ |
| [REG-DAT-37](dat.md) | Uso de nombres y logotipos de autoridades y leyendas regulatorias (remisión) | ● |  |  | ● |  |  | ⚠️ |
