"""Policy pages. Keep these true: if the site starts using analytics, ads, embeds, a new form
service or a mailing list, update the privacy and cookie pages in the same change."""
UPDATED = {"en": "December 22, 2026", "es": "22 de diciembre de 2026"}
LLC, LIC = "110 Pest Control LLC", "JB500877"
PH, EM = '<a href="tel:+17863683883">786-368-3883</a>', '<a href="mailto:pestcontrol110@outlook.com">pestcontrol110@outlook.com</a>'
ADDR = "1801 Polk St. Unit #220476, Hollywood, FL 33022"
FS = '<a href="https://formsubmit.co/privacy.pdf" rel="noopener">FormSubmit</a>'
GP = '<a href="https://policies.google.com/privacy" rel="noopener">Google</a>'

# key: {lang: path, nav, title, desc, lead, sections[(heading, [paragraph | [list items]])]}
LEGAL = {
"privacy": {
 "en": {"path": "/privacy/", "nav": "Privacy policy", "h1": "Privacy policy", "desc": "What 110 Pest Control LLC collects through this website, why, who sees it, and how to have it deleted.",
  "lead": "We collect what we need to answer you and do the work. We don't sell it, and this website doesn't track you.",
  "s": [
   ("Who we are", [f"This website is run by {LLC} (“we,” “us”), a pest control company in Hollywood, Florida, license #{LIC}. Questions about your information go to {EM}, {PH}, or {ADDR}."]),
   ("What we collect", ["When you send the quote form, we receive:", ["Your name and phone number", "Your email address and your city or ZIP code, if you give them", "The service you picked and anything you write in the message", "Your confirmation that we may contact you about the request"],
     "Please don't put payment details, Social Security numbers, health information or door codes in the form.", "When you call, text, email or message us on WhatsApp, we receive your number or address and what you tell us. If you become a customer, we also keep the property address and records of the service."]),
   ("How we use it", [["To answer you, prepare an estimate and schedule a visit", "To do the work and stand behind it", "To keep the records Florida requires of pest control companies", "To bill you and handle questions or disputes"],
     "We won't use your quote request to send you advertising texts, calls or emails unless you separately agree to them."]),
   ("Who else handles it", ["We don't sell or rent your information, or share it for advertising. These companies process it so the website and our messages work:",
     [f"{FS} receives the quote form, emails it to us and keeps an archive of submissions. Its form includes a {GP} reCAPTCHA check to block spam.", "Microsoft provides our Outlook email.", "GitHub hosts this website. Like any web host, it can log technical details such as your IP address when a page loads.", "WhatsApp (Meta), if you choose to message us there.", "Scheduling, billing and payment services, if you become a customer."],
     "We may also share information when the law requires it, or with state inspectors who review pest control records."]),
   ("How long we keep it", ["Florida requires us to keep pest control records for at least two years, and wood-destroying organism inspection reports for at least three. We may keep customer records longer for warranty, tax or legal reasons. If you asked for a quote and didn't hire us, you can ask us to delete your request at any time."]),
   ("Your choices", [f"You can ask what information we have about you, ask us to correct it, or ask us to delete it. Email {EM} or call {PH}. We'll delete what we don't have to keep by law, and we may need to confirm that the request is really from you.", "Reply STOP to any text from us and we'll stop texting you."]),
   ("Tracking", ['This website has no advertising trackers, no analytics and no embedded social media. Because we don\'t track you across websites, the site doesn\'t change when your browser sends a “Do Not Track” signal. See our <a href="/cookies/">cookie policy</a>.']),
   ("Children", ["This website is for adults arranging service. We don't knowingly collect information from children under 13. If you think a child has sent us information, tell us and we'll delete it."]),
   ("Security", ["We limit who can see your information, and the website uses an encrypted (HTTPS) connection. No website, email or text is completely secure, so please leave sensitive details out of messages."]),
   ("Changes", ["If we change how we handle information, we'll update this page and the date at the top."])]},
 "es": {"path": "/es/privacidad/", "nav": "Política de privacidad", "h1": "Política de privacidad", "desc": "Qué información recopila 110 Pest Control LLC en este sitio, para qué, quién la ve y cómo pedir que se borre.",
  "lead": "Recopilamos lo necesario para responderle y hacer el trabajo. No vendemos su información y este sitio no lo rastrea.",
  "s": [
   ("Quiénes somos", [f"Este sitio es de {LLC} (“nosotros”), una compañía de control de plagas en Hollywood, Florida, licencia #{LIC}. Para preguntas sobre su información: {EM}, {PH} o {ADDR}."]),
   ("Qué recopilamos", ["Cuando envía el formulario de presupuesto, recibimos:", ["Su nombre y número de teléfono", "Su correo electrónico y su ciudad o código postal, si los da", "El servicio que eligió y lo que escriba en el mensaje", "Su confirmación de que podemos contactarlo sobre la solicitud"],
     "Por favor no escriba en el formulario datos de pago, números de Seguro Social, información de salud ni códigos de puertas.", "Cuando nos llama, envía un texto, un correo o un mensaje de WhatsApp, recibimos su número o dirección y lo que nos cuente. Si se hace cliente, también guardamos la dirección de la propiedad y los registros del servicio."]),
   ("Para qué la usamos", [["Para responderle, preparar un presupuesto y programar una visita", "Para hacer el trabajo y responder por él", "Para llevar los registros que Florida exige a las compañías de control de plagas", "Para cobrar y atender preguntas o reclamos"],
     "No usaremos su solicitud para enviarle publicidad por texto, llamada o correo, a menos que usted lo acepte por separado."]),
   ("Quién más la maneja", ["No vendemos ni alquilamos su información, ni la compartimos para publicidad. Estas compañías la procesan para que funcionen el sitio y nuestros mensajes:",
     [f"{FS} recibe el formulario, nos lo envía por correo y guarda un archivo de los envíos. Su formulario incluye la verificación reCAPTCHA de {GP} para bloquear el spam.", "Microsoft nos da el correo de Outlook.", "GitHub aloja este sitio. Como cualquier servicio de alojamiento, puede registrar datos técnicos, como su dirección IP, cuando se carga una página.", "WhatsApp (Meta), si decide escribirnos por ahí.", "Servicios de programación, facturación y pago, si se hace cliente."],
     "También podemos compartir información cuando la ley lo exija, o con los inspectores estatales que revisan los registros de control de plagas."]),
   ("Cuánto tiempo la guardamos", ["Florida nos exige guardar los registros de control de plagas por al menos dos años, y los informes de inspección de organismos que destruyen la madera por al menos tres. Podemos guardar los registros de clientes por más tiempo por razones de garantía, impuestos o legales. Si pidió un presupuesto y no nos contrató, puede pedirnos en cualquier momento que borremos su solicitud."]),
   ("Sus opciones", [f"Puede preguntar qué información tenemos sobre usted, pedir que la corrijamos o que la borremos. Escriba a {EM} o llame al {PH}. Borraremos lo que la ley no nos obligue a guardar, y es posible que tengamos que confirmar que la solicitud es suya.", "Responda STOP a cualquier texto nuestro y dejaremos de enviarle textos."]),
   ("Rastreo", ['Este sitio no tiene rastreadores de publicidad, ni analítica, ni redes sociales incrustadas. Como no lo seguimos por otros sitios, nada cambia si su navegador envía la señal “Do Not Track”. Vea nuestra <a href="/es/cookies/">política de cookies</a>.']),
   ("Menores", ["Este sitio es para adultos que buscan contratar un servicio. No recopilamos a sabiendas información de menores de 13 años. Si cree que un menor nos envió información, avísenos y la borraremos."]),
   ("Seguridad", ["Limitamos quién puede ver su información y el sitio usa una conexión cifrada (HTTPS). Ningún sitio, correo o texto es completamente seguro, así que no incluya datos delicados en sus mensajes."]),
   ("Cambios", ["Si cambiamos la forma en que manejamos la información, actualizaremos esta página y la fecha de arriba."])]}},
"terms": {
 "en": {"path": "/terms/", "nav": "Terms and conditions", "h1": "Terms and conditions", "desc": "The terms for using 110pestcontrol.com and requesting an estimate from 110 Pest Control LLC.",
  "lead": "These terms cover this website and quote requests. The work itself is covered by the agreement we give you before we start.",
  "s": [
   ("Who we are", [f"This website is run by {LLC}, a pest control business licensed in Florida, license #{LIC}. By using the website you agree to these terms. If you don't agree, please don't use it. You can always call us instead at {PH}."]),
   ("Estimates and agreements", ["Estimates are free. Sending the form doesn't hire us or commit you to anything, and it doesn't reserve a date. A job is agreed once we've told you the price and what's included, and you've accepted. If you sign a service agreement with us and it says something different from this page, the agreement controls."]),
   ("Information on this website", ["The signs, tips and answers on this site are general. They aren't an inspection or advice about your property, and what works in one home may not work in another. We can only tell you what you have after we look at it."]),
   ("Results", ["Pest control depends on the pest, the building, the weather, nearby properties and how the space is kept. We work to solve the problem, but nothing on this website is a guarantee that pests will be eliminated or won't return. Any warranty is the one written in your agreement."]),
   ("Pesticides", ["Tell us before treatment about children, pregnancy, allergies, breathing conditions, pets, birds and fish tanks, and follow the instructions we give you. When you ask, we'll give you the name of the product, its active ingredient, the safety information from its label and the ID card number of the person applying it."]),
   ("Wood-destroying organism inspections", ["A WDO inspection is visual. It covers areas that can be reached normally that day, not those hidden by walls, floors, furniture, insulation or stored items. Findings go on the state's official report form. The report isn't a guarantee that there are no wood-destroying organisms or damage unless the report itself says so. We do not provide termite treatment."]),
   ("Texts and messages", ["If you contact us by phone, text or WhatsApp, or send the form, we'll reply about your request, and may do so by call, text or email. Message and data rates may apply. Agreeing to be contacted about your request isn't agreeing to receive advertising."]),
   ("Refunds", ['See our <a href="/refunds/">refund policy</a>.']),
   ("Using the website", ["Please don't send false requests, try to break into or overload the website, or copy it to pass off as your own. The text, design, 3D models and logo belong to us or are used with permission. You're welcome to share links to our pages."]),
   ("Links", ["Our links to WhatsApp, Facebook, Instagram and other services take you to websites we don't control. Their own terms and privacy policies apply there."]),
   ("Website availability", ["We try to keep the website correct and working, but it's provided as is and may have mistakes or go offline. As far as the law allows, we aren't responsible for losses that come only from using or relying on the website. This doesn't limit our responsibility for the pest control work we perform, or any right the law doesn't let you give up."]),
   ("Law", ["Florida law applies to these terms."]),
   ("Changes", ["We may update these terms. The date at the top shows the latest version."])]},
 "es": {"path": "/es/terminos/", "nav": "Términos y condiciones", "h1": "Términos y condiciones", "desc": "Los términos para usar 110pestcontrol.com y pedir un presupuesto a 110 Pest Control LLC.",
  "lead": "Estos términos cubren este sitio y las solicitudes de presupuesto. El trabajo en sí lo cubre el acuerdo que le damos antes de empezar.",
  "s": [
   ("Quiénes somos", [f"Este sitio es de {LLC}, una compañía de control de plagas con licencia en Florida, #{LIC}. Al usar el sitio, usted acepta estos términos. Si no está de acuerdo, por favor no lo use. Siempre puede llamarnos al {PH}."]),
   ("Presupuestos y acuerdos", ["Los presupuestos son gratis. Enviar el formulario no significa que nos contrató, no lo compromete a nada y no reserva una fecha. El trabajo queda acordado cuando le damos el precio y lo que incluye, y usted lo acepta. Si firma un acuerdo de servicio con nosotros y dice algo distinto de esta página, vale el acuerdo."]),
   ("Información del sitio", ["Las señales, consejos y respuestas de este sitio son generales. No son una inspección ni una recomendación para su propiedad, y lo que funciona en una casa puede no funcionar en otra. Solo podemos decirle qué tiene después de revisarla."]),
   ("Resultados", ["El control de plagas depende de la plaga, el edificio, el clima, las propiedades vecinas y el cuidado del lugar. Trabajamos para resolver el problema, pero nada en este sitio es una garantía de que las plagas se eliminarán o no volverán. La única garantía es la que esté escrita en su acuerdo."]),
   ("Pesticidas", ["Avísenos antes del tratamiento si hay niños, embarazo, alergias, problemas respiratorios, mascotas, pájaros o peceras, y siga las instrucciones que le demos. Si lo pide, le damos el nombre del producto, su ingrediente activo, la información de seguridad de la etiqueta y el número de tarjeta de identificación de quien lo aplica."]),
   ("Inspecciones de organismos que destruyen la madera", ["Una inspección WDO es visual. Cubre las áreas a las que se puede llegar normalmente ese día, no las que están ocultas por paredes, pisos, muebles, aislamiento u objetos guardados. Los hallazgos se anotan en el formulario oficial del estado. El informe no garantiza que no haya organismos que destruyen la madera ni daños, a menos que el propio informe lo diga. No hacemos tratamientos de termitas."]),
   ("Textos y mensajes", ["Si nos contacta por teléfono, texto o WhatsApp, o envía el formulario, le responderemos sobre su solicitud, y podemos hacerlo por llamada, texto o correo. Pueden aplicarse cargos de mensajes y datos. Aceptar que lo contactemos por su solicitud no es aceptar publicidad."]),
   ("Reembolsos", ['Vea nuestra <a href="/es/reembolsos/">política de reembolsos</a>.']),
   ("Uso del sitio", ["Por favor no envíe solicitudes falsas, no intente entrar sin permiso o sobrecargar el sitio, ni lo copie para hacerlo pasar por suyo. El texto, el diseño, los modelos 3D y el logotipo son nuestros o se usan con permiso. Puede compartir enlaces a nuestras páginas."]),
   ("Enlaces", ["Nuestros enlaces a WhatsApp, Facebook, Instagram y otros servicios lo llevan a sitios que no controlamos. Allí se aplican sus propios términos y políticas de privacidad."]),
   ("Disponibilidad del sitio", ["Tratamos de que el sitio sea correcto y funcione, pero se ofrece tal como está y puede tener errores o dejar de funcionar. Hasta donde la ley lo permita, no somos responsables de pérdidas que vengan solo de usar el sitio o confiar en él. Esto no limita nuestra responsabilidad por el trabajo de control de plagas que hacemos, ni ningún derecho al que la ley no le permita renunciar."]),
   ("Ley aplicable", ["Estos términos se rigen por las leyes de Florida."]),
   ("Cambios", ["Podemos actualizar estos términos. La fecha de arriba indica la versión más reciente."])]}},
"cookies": {
 "en": {"path": "/cookies/", "nav": "Cookie policy", "h1": "Cookie policy", "desc": "110pestcontrol.com sets no cookies and has no analytics or ad trackers. Here is where other services may use them.",
  "lead": "This website doesn't set any cookies. That's why you don't see a cookie banner.",
  "s": [
   ("What this website uses", ["Our pages set no cookies and save nothing in your browser's storage. There are no analytics, no advertising pixels, no embedded videos or maps, and no social media widgets. The fonts, images and 3D house all load from our own website."]),
   ("When you send the quote form", [f"Sending the form takes you to {FS}, the service that emails it to us, where you may be asked to complete a {GP} reCAPTCHA check. Both may set their own cookies there, for security and to block spam. We don't control those cookies and can't read them. If you'd rather avoid them, call, text or email us."]),
   ("When you follow a link", ["WhatsApp, Facebook, Instagram and other websites we link to have their own cookie policies. Nothing from them loads on our pages until you click."]),
   ("Controlling cookies", ["You can block or delete cookies in your browser's settings. Every page here works without them."]),
   ("If this changes", ["If we ever add something that needs cookies, we'll update this page first and ask for your permission where the law requires it."])]},
 "es": {"path": "/es/cookies/", "nav": "Política de cookies", "h1": "Política de cookies", "desc": "110pestcontrol.com no usa cookies, analítica ni rastreadores de publicidad. Aquí explicamos dónde otros servicios pueden usarlas.",
  "lead": "Este sitio no usa cookies. Por eso no ve un aviso de cookies.",
  "s": [
   ("Qué usa este sitio", ["Nuestras páginas no crean cookies ni guardan nada en su navegador. No hay analítica, píxeles de publicidad, videos o mapas incrustados, ni elementos de redes sociales. Las letras, las imágenes y la casa en 3D se cargan desde nuestro propio sitio."]),
   ("Cuando envía el formulario", [f"Al enviar el formulario, pasa a {FS}, el servicio que nos lo manda por correo, donde es posible que tenga que completar la verificación reCAPTCHA de {GP}. Ambos pueden crear allí sus propias cookies, por seguridad y para bloquear el spam. No controlamos esas cookies ni podemos leerlas. Si prefiere evitarlas, llame, envíe un texto o escriba un correo."]),
   ("Cuando abre un enlace", ["WhatsApp, Facebook, Instagram y los otros sitios que enlazamos tienen sus propias políticas de cookies. Nada de ellos se carga en nuestras páginas hasta que hace clic."]),
   ("Cómo controlar las cookies", ["Puede bloquear o borrar las cookies en los ajustes de su navegador. Todas las páginas de este sitio funcionan sin ellas."]),
   ("Si esto cambia", ["Si algún día agregamos algo que necesite cookies, primero actualizaremos esta página y le pediremos permiso cuando la ley lo exija."])]}},
"refunds": {
 "en": {"path": "/refunds/", "nav": "Refund policy", "h1": "Refund policy", "desc": "What 110 Pest Control LLC does if you're not satisfied with a treatment, and how cancellations and refunds work.",
  "lead": "If the problem isn't solved, tell us. We come back and re-treat first.",
  "s": [
   ("If you're not satisfied", [f"Call or text {PH} and tell us what you're seeing. We'll come back, take another look and re-treat where it's needed before anything else. If there would be any charge for that visit, we'll tell you before we come."]),
   ("Refunds", ["If coming back doesn't resolve it, we review refund requests one by one. We look at what was agreed, what was done and what's still happening. If you paid for a service we didn't perform, we'll refund it."]),
   ("How to ask for a refund", [f"Email {EM} or call {PH} with your name, the property address, the service date and what went wrong. Approved refunds go back the way you paid whenever that's possible."]),
   ("Canceling or rescheduling", ["Let us know as early as you can and we'll find another time. Estimates are free, and this website doesn't take payments, so there's nothing to cancel just because you asked for a quote. If you have a signed service agreement, its cancellation terms apply."]),
   ("If we came to you first", ["Florida and federal law generally give you three business days to cancel certain sales over $25 when the seller approached you at home without being asked. If that applies to your sale, you'll get written notice of that right, and nothing on this page takes it away."]),
   ("Your other rights", [f"This policy doesn't replace the terms of your written agreement or any right you have under the law."])]},
 "es": {"path": "/es/reembolsos/", "nav": "Política de reembolsos", "h1": "Política de reembolsos", "desc": "Qué hace 110 Pest Control LLC si no queda satisfecho con un tratamiento, y cómo funcionan las cancelaciones y los reembolsos.",
  "lead": "Si el problema no se resolvió, díganos. Primero volvemos y tratamos de nuevo.",
  "s": [
   ("Si no quedó satisfecho", [f"Llame o envíe un texto al {PH} y cuéntenos qué está viendo. Volveremos, revisaremos otra vez y trataremos de nuevo donde haga falta antes que nada. Si esa visita tuviera algún costo, se lo diremos antes de ir."]),
   ("Reembolsos", ["Si volver no lo resuelve, revisamos cada solicitud de reembolso por separado. Vemos qué se acordó, qué se hizo y qué sigue pasando. Si pagó por un servicio que no hicimos, se lo devolvemos."]),
   ("Cómo pedir un reembolso", [f"Escriba a {EM} o llame al {PH} con su nombre, la dirección de la propiedad, la fecha del servicio y lo que pasó. Los reembolsos aprobados se hacen por el mismo medio de pago siempre que sea posible."]),
   ("Cancelar o cambiar la fecha", ["Avísenos lo antes posible y buscamos otra hora. Los presupuestos son gratis y este sitio no cobra pagos, así que no hay nada que cancelar solo por haber pedido un presupuesto. Si firmó un acuerdo de servicio, se aplican sus términos de cancelación."]),
   ("Si nosotros lo buscamos primero", ["Las leyes de Florida y federales generalmente le dan tres días hábiles para cancelar ciertas ventas de más de $25 cuando el vendedor lo buscó en su casa sin que usted lo pidiera. Si eso se aplica a su compra, recibirá un aviso por escrito de ese derecho, y nada en esta página se lo quita."]),
   ("Sus otros derechos", ["Esta política no reemplaza los términos de su acuerdo por escrito ni los derechos que le da la ley."])]}},
"accessibility": {
 "en": {"path": "/accessibility/", "nav": "Accessibility", "h1": "Accessibility", "desc": "How 110pestcontrol.com is built to work for everyone, and how to tell us if something doesn't.",
  "lead": "Everyone should be able to use this website. If something gets in your way, tell us and we'll help you another way right now.",
  "s": [
   ("What we aim for", ["We build toward the Web Content Accessibility Guidelines (WCAG) 2.2, level AA. We test pages with automated tools and with a keyboard. That doesn't catch everything, so we want to hear about what we missed."]),
   ("What we've done", [["Every page works with a keyboard, and you can see where you are", "Text and buttons have strong color contrast, and pages can be zoomed", "Pictures that carry meaning have a text description", "Form fields have labels that screen readers can announce", "The site is in English and Spanish"]]),
   ("The 3D house", ["The house on our homepage is optional. A button pauses the animation, buttons do the same job as the flashlight, and the same information is on our service pages. If your device is set to reduce motion, you get a still drawing instead."]),
   ("Tell us about a problem", [f"Email {EM}, or call or text {PH}. Tell us the page and what happened. We can take your request by phone, text or email if the website isn't working for you."])]},
 "es": {"path": "/es/accesibilidad/", "nav": "Accesibilidad", "h1": "Accesibilidad", "desc": "Cómo está hecho 110pestcontrol.com para que funcione para todos, y cómo avisarnos si algo no funciona.",
  "lead": "Todas las personas deben poder usar este sitio. Si algo se lo impide, díganos y lo ayudamos de otra forma en el momento.",
  "s": [
   ("Nuestra meta", ["Trabajamos para cumplir las Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2, nivel AA. Probamos las páginas con herramientas automáticas y con el teclado. Eso no detecta todo, así que queremos saber qué se nos pasó."]),
   ("Lo que hemos hecho", [["Todas las páginas funcionan con el teclado y se ve en qué parte está", "El texto y los botones tienen buen contraste, y las páginas se pueden ampliar", "Las imágenes con significado tienen una descripción", "Los campos del formulario tienen etiquetas que los lectores de pantalla pueden leer", "El sitio está en español y en inglés"]]),
   ("La casa en 3D", ["La casa de la página principal es opcional. Un botón pausa la animación, hay botones que hacen lo mismo que la linterna, y la misma información está en las páginas de servicios. Si su dispositivo está configurado para reducir el movimiento, verá un dibujo fijo."]),
   ("Avísenos de un problema", [f"Escriba a {EM}, o llame o envíe un texto al {PH}. Díganos en qué página estaba y qué pasó. Si el sitio no le funciona, podemos tomar su solicitud por teléfono, texto o correo."])]}},
}

from content import WDO_LIVE  # noqa: E402
if not WDO_LIVE:
    for _l, _cut, _no, _h in (("en", ", and wood-destroying organism inspection reports for at least three", "We don't offer termite treatments or termite inspections.", "Termites"),
                              ("es", ", y los informes de inspección de organismos que destruyen la madera por al menos tres", "No ofrecemos tratamientos ni inspecciones de termitas.", "Termitas")):
        _p = LEGAL["privacy"][_l]; assert _cut in str(_p["s"])
        _p["s"] = [(h, [b.replace(_cut, "") if isinstance(b, str) else b for b in bs]) for h, bs in _p["s"]]
        _t = LEGAL["terms"][_l]; assert any("WDO" in b for _, bs in _t["s"] for b in bs)
        _t["s"] = [(_h, [_no]) if any("WDO" in b for b in bs) else (h, bs) for h, bs in _t["s"]]
