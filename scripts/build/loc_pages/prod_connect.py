# -*- coding: utf-8 -*-
"""Per-page translations for the Connect product page.

Keys are EXACT English substrings of the EN source HTML (entities, straight
apostrophes, dashes and glyphs preserved). Brand/product names (FulcrumGrid,
Connect, HR Suite, Command Center, Collection, TMS, Assure, Close, Consolidate,
CRM) and acronym/tech tokens (VPN, RDP, LAN, SSO, SCIM, ERP, API, IP, macOS,
Linux, Windows) are left untranslated. Common chrome lives in loc_catalog.COMMON.
"""


def _t(fr, de, es, it, nl):
    return {'fr': fr, 'de': de, 'es': es, 'it': it, 'nl': nl}


PAGE = {
    '/products/connect/': {
        'src': 'products/connect/index.html',
        't': {
            # ---- Meta ----
            "Connect is FulcrumGrid's secure networking and remote desktop in one — a private team VPN, with remote-desktop sessions that run peer-to-peer over it, so there are no exposed ports.": _t(
                "Connect réunit le réseau sécurisé et le bureau à distance de FulcrumGrid — un VPN d'équipe privé, avec des sessions de bureau à distance en pair à pair, sans aucun port exposé.",
                "Connect vereint sicheres Netzwerk und Remote-Desktop von FulcrumGrid — ein privates Team-VPN mit Remote-Desktop-Sitzungen, die Peer-to-Peer darüber laufen, ganz ohne offene Ports.",
                "Connect reúne la red segura y el escritorio remoto de FulcrumGrid — una VPN privada de equipo, con sesiones de escritorio remoto entre pares, sin puertos expuestos.",
                "Connect unisce rete sicura e desktop remoto di FulcrumGrid — una VPN privata per il team, con sessioni di desktop remoto peer-to-peer, senza porte esposte.",
                "Connect verenigt veilig netwerk en extern bureaublad van FulcrumGrid — een privé team-VPN, met extern-bureaubladsessies peer-to-peer, zonder blootgestelde poorten."),
            "Secure networking and remote desktop in one — a private team VPN with peer-to-peer remote-desktop sessions, so there are no exposed ports.": _t(
                "Réseau sécurisé et bureau à distance en un — un VPN d'équipe privé avec des sessions de bureau à distance en pair à pair, sans ports exposés.",
                "Sicheres Netzwerk und Remote-Desktop in einem — ein privates Team-VPN mit Peer-to-Peer-Remote-Desktop-Sitzungen, ohne offene Ports.",
                "Red segura y escritorio remoto en uno — una VPN privada de equipo con sesiones de escritorio remoto entre pares, sin puertos expuestos.",
                "Rete sicura e desktop remoto in uno — una VPN privata per il team con sessioni di desktop remoto peer-to-peer, senza porte esposte.",
                "Veilig netwerk en extern bureaublad in één — een privé team-VPN met peer-to-peer extern-bureaubladsessies, zonder blootgestelde poorten."),
            # ---- Hero ----
            "Networking · Available now": _t(
                "Réseau · Disponible maintenant", "Netzwerk · Jetzt verfügbar",
                "Redes · Ya disponible", "Rete · Ora disponibile",
                "Netwerk · Nu beschikbaar"),
            "Secure networking and remote desktop, in one.": _t(
                "Réseau sécurisé et bureau à distance, en un.",
                "Sicheres Netzwerk und Remote-Desktop, in einem.",
                "Red segura y escritorio remoto, en uno.",
                "Rete sicura e desktop remoto, in uno.",
                "Veilig netwerk en extern bureaublad, in één."),
            "Connect puts your whole team on a private, encrypted network — a mesh VPN that links people, offices and servers as if they were on the same LAN. Remote-desktop sessions run peer-to-peer over that network, so there are no exposed ports, no inbound firewall holes, and nothing public to attack.": _t(
                "Connect place toute votre équipe sur un réseau privé et chiffré — un VPN maillé qui relie personnes, bureaux et serveurs comme s'ils étaient sur le même LAN. Les sessions de bureau à distance passent en pair à pair sur ce réseau : aucun port exposé, aucune brèche entrante dans le pare-feu, rien de public à attaquer.",
                "Connect bringt Ihr ganzes Team in ein privates, verschlüsseltes Netzwerk — ein Mesh-VPN, das Menschen, Büros und Server verbindet, als wären sie im selben LAN. Remote-Desktop-Sitzungen laufen Peer-to-Peer über dieses Netz: keine offenen Ports, keine eingehenden Firewall-Löcher, nichts Öffentliches zum Angreifen.",
                "Connect pone a todo su equipo en una red privada y cifrada — una VPN en malla que enlaza personas, oficinas y servidores como si estuvieran en la misma LAN. Las sesiones de escritorio remoto van entre pares por esa red: sin puertos expuestos, sin agujeros de entrada en el cortafuegos, nada público que atacar.",
                "Connect mette tutto il tuo team su una rete privata e cifrata — una VPN mesh che collega persone, uffici e server come se fossero sulla stessa LAN. Le sessioni di desktop remoto viaggiano peer-to-peer su quella rete: nessuna porta esposta, nessun varco in ingresso nel firewall, niente di pubblico da attaccare.",
                "Connect zet uw hele team op een privé, versleuteld netwerk — een mesh-VPN die mensen, kantoren en servers verbindt alsof ze op hetzelfde LAN zitten. Extern-bureaubladsessies lopen peer-to-peer over dat netwerk: geen blootgestelde poorten, geen inkomende gaten in de firewall, niets publieks om aan te vallen."),
            # ---- 01 · Pricing ----
            "01 · Pricing": _t("01 · Tarifs", "01 · Preise", "01 · Precios", "01 · Prezzi", "01 · Prijzen"),
            "Priced for your team.": _t(
                "Tarifé pour votre équipe.", "Preis für Ihr Team.", "Precio para su equipo.",
                "Prezzo per il tuo team.", "Geprijsd voor uw team."),
            "Connect is priced per device for the team and network you run. Tell us your size and we'll put together the right plan — talk to sales for a quote.": _t(
                "Connect est tarifé par appareil, selon l'équipe et le réseau que vous gérez. Dites-nous votre taille et nous composerons le bon forfait — parlez aux ventes pour un devis.",
                "Connect wird pro Gerät berechnet, passend zu Team und Netzwerk, das Sie betreiben. Nennen Sie uns Ihre Größe, und wir stellen den richtigen Tarif zusammen — für ein Angebot sprechen Sie mit dem Vertrieb.",
                "Connect se cobra por dispositivo, según el equipo y la red que gestiona. Díganos su tamaño y prepararemos el plan adecuado — hable con ventas para un presupuesto.",
                "Connect ha un prezzo per dispositivo, in base al team e alla rete che gestisci. Dicci la tua dimensione e comporremo il piano giusto — parla con le vendite per un preventivo.",
                "Connect wordt geprijsd per apparaat, afgestemd op het team en netwerk dat u runt. Vertel ons uw omvang en we stellen het juiste abonnement samen — praat met sales voor een offerte."),
            "Tailored to your network": _t(
                "Adapté à votre réseau", "Auf Ihr Netzwerk zugeschnitten", "A la medida de su red",
                "Su misura per la tua rete", "Afgestemd op uw netwerk"),
            "Per device · talk to sales": _t(
                "Par appareil · parler aux ventes", "Pro Gerät · mit dem Vertrieb sprechen", "Por dispositivo · hablar con ventas",
                "Per dispositivo · parla con le vendite", "Per apparaat · praat met sales"),
            "Private mesh VPN for the whole team": _t(
                "VPN maillé privé pour toute l'équipe", "Privates Mesh-VPN für das ganze Team", "VPN en malla privada para todo el equipo",
                "VPN mesh privata per tutto il team", "Privé mesh-VPN voor het hele team"),
            "Peer-to-peer remote desktop included": _t(
                "Bureau à distance en pair à pair inclus", "Peer-to-Peer-Remote-Desktop inklusive", "Escritorio remoto entre pares incluido",
                "Desktop remoto peer-to-peer incluso", "Peer-to-peer extern bureaublad inbegrepen"),
            "Unlimited devices on your plan": _t(
                "Appareils illimités dans votre forfait", "Unbegrenzte Geräte in Ihrem Tarif", "Dispositivos ilimitados en su plan",
                "Dispositivi illimitati nel tuo piano", "Onbeperkt apparaten in uw abonnement"),
            "Admin console, SSO &amp; audit": _t(
                "Console d'administration, SSO &amp; audit", "Admin-Konsole, SSO &amp; Audit", "Consola de administración, SSO &amp; auditoría",
                "Console di amministrazione, SSO &amp; audit", "Beheerconsole, SSO &amp; audit"),
            "No public price yet — we'll size a plan to your team.": _t(
                "Pas encore de prix public — nous dimensionnerons un forfait à votre équipe.",
                "Noch kein öffentlicher Preis — wir bemessen einen Tarif für Ihr Team.",
                "Aún sin precio público — dimensionaremos un plan a su equipo.",
                "Nessun prezzo pubblico ancora — dimensioneremo un piano sul tuo team.",
                "Nog geen publieke prijs — we stemmen een abonnement af op uw team."),
            "What a demo covers": _t(
                "Ce que couvre une démo", "Was eine Demo abdeckt", "Qué cubre una demo",
                "Cosa copre una demo", "Wat een demo behandelt"),
            "In one short call": _t(
                "En un court appel", "In einem kurzen Gespräch", "En una breve llamada",
                "In una breve chiamata", "In één kort gesprek"),
            "Standing up your private network": _t(
                "La mise en place de votre réseau privé", "Das Aufsetzen Ihres privaten Netzwerks",
                "La puesta en marcha de su red privada", "L'attivazione della tua rete privata",
                "Het opzetten van uw privénetwerk"),
            "A peer-to-peer remote-desktop session": _t(
                "Une session de bureau à distance en pair à pair", "Eine Peer-to-Peer-Remote-Desktop-Sitzung",
                "Una sesión de escritorio remoto entre pares", "Una sessione di desktop remoto peer-to-peer",
                "Een peer-to-peer extern-bureaubladsessie"),
            "Access rules, roles and the audit log": _t(
                "Les règles d'accès, les rôles et le journal d'audit", "Zugriffsregeln, Rollen und das Audit-Log",
                "Las reglas de acceso, los roles y el registro de auditoría", "Le regole di accesso, i ruoli e il log di audit",
                "Toegangsregels, rollen en het auditlog"),
            "Fit for your offices and servers": _t(
                "L'adéquation à vos bureaux et serveurs", "Die Eignung für Ihre Büros und Server",
                "La adecuación a sus oficinas y servidores", "L'idoneità per i tuoi uffici e server",
                "De geschiktheid voor uw kantoren en servers"),
            "Talk to sales ↗": _t(
                "Parler aux ventes ↗", "Mit dem Vertrieb sprechen ↗", "Hablar con ventas ↗",
                "Parla con le vendite ↗", "Praat met sales ↗"),
            # ---- 02 · Capabilities ----
            "02 · Capabilities": _t("02 · Capacités", "02 · Funktionen", "02 · Capacidades", "02 · Funzionalità", "02 · Mogelijkheden"),
            "One private network, zero exposed ports.": _t(
                "Un réseau privé, zéro port exposé.", "Ein privates Netzwerk, null offene Ports.",
                "Una red privada, cero puertos expuestos.", "Una rete privata, zero porte esposte.",
                "Eén privénetwerk, nul blootgestelde poorten."),
            "A mesh VPN and remote desktop on the same secure fabric — built for teams that work across offices, homes and servers.": _t(
                "Un VPN maillé et un bureau à distance sur le même tissu sécurisé — conçu pour les équipes qui travaillent entre bureaux, domiciles et serveurs.",
                "Ein Mesh-VPN und Remote-Desktop auf demselben sicheren Gefüge — gebaut für Teams, die zwischen Büros, Zuhause und Servern arbeiten.",
                "Una VPN en malla y escritorio remoto sobre el mismo tejido seguro — diseñado para equipos que trabajan entre oficinas, hogares y servidores.",
                "Una VPN mesh e desktop remoto sullo stesso tessuto sicuro — costruito per team che lavorano tra uffici, case e server.",
                "Een mesh-VPN en extern bureaublad op hetzelfde veilige weefsel — gebouwd voor teams die werken over kantoren, thuis en servers."),
            "Private mesh VPN": _t(
                "VPN maillé privé", "Privates Mesh-VPN", "VPN en malla privada", "VPN mesh privata", "Privé mesh-VPN"),
            "Every device joins one encrypted network and talks directly to the others, as if they shared a LAN — across offices, homes and the cloud.": _t(
                "Chaque appareil rejoint un seul réseau chiffré et dialogue directement avec les autres, comme s'ils partageaient un LAN — entre bureaux, domiciles et cloud.",
                "Jedes Gerät tritt einem verschlüsselten Netzwerk bei und spricht direkt mit den anderen, als teilten sie ein LAN — über Büros, Zuhause und Cloud.",
                "Cada dispositivo se une a una red cifrada y habla directamente con los demás, como si compartieran una LAN — entre oficinas, hogares y la nube.",
                "Ogni dispositivo si unisce a un'unica rete cifrata e parla direttamente con gli altri, come se condividessero una LAN — tra uffici, case e cloud.",
                "Elk apparaat sluit zich aan bij één versleuteld netwerk en praat rechtstreeks met de andere, alsof ze een LAN delen — over kantoren, thuis en de cloud."),
            "Peer-to-peer remote desktop": _t(
                "Bureau à distance en pair à pair", "Peer-to-Peer-Remote-Desktop", "Escritorio remoto entre pares",
                "Desktop remoto peer-to-peer", "Peer-to-peer extern bureaublad"),
            "Open a remote-desktop session to any device on the network. Traffic flows directly between the two machines over the encrypted tunnel, not through a middleman server.": _t(
                "Ouvrez une session de bureau à distance vers n'importe quel appareil du réseau. Le trafic circule directement entre les deux machines dans le tunnel chiffré, sans serveur intermédiaire.",
                "Öffnen Sie eine Remote-Desktop-Sitzung zu jedem Gerät im Netzwerk. Der Verkehr fließt direkt zwischen den beiden Maschinen durch den verschlüsselten Tunnel, nicht über einen Zwischenserver.",
                "Abra una sesión de escritorio remoto a cualquier dispositivo de la red. El tráfico fluye directamente entre las dos máquinas por el túnel cifrado, sin servidor intermediario.",
                "Apri una sessione di desktop remoto verso qualsiasi dispositivo della rete. Il traffico scorre direttamente tra le due macchine nel tunnel cifrato, senza server intermedio.",
                "Open een extern-bureaubladsessie naar elk apparaat op het netwerk. Verkeer stroomt rechtstreeks tussen de twee machines via de versleutelde tunnel, niet via een tussenserver."),
            "No exposed ports": _t(
                "Aucun port exposé", "Keine offenen Ports", "Sin puertos expuestos", "Nessuna porta esposta", "Geen blootgestelde poorten"),
            "Nothing is published to the public internet — no open RDP, no port-forwarding, no inbound firewall holes. There is simply nothing public to scan or attack.": _t(
                "Rien n'est publié sur l'internet public — pas de RDP ouvert, pas de redirection de ports, pas de brèche entrante dans le pare-feu. Il n'y a tout simplement rien de public à scanner ou à attaquer.",
                "Nichts wird im öffentlichen Internet veröffentlicht — kein offenes RDP, kein Port-Forwarding, keine eingehenden Firewall-Löcher. Es gibt schlicht nichts Öffentliches zum Scannen oder Angreifen.",
                "Nada se publica en la internet pública — sin RDP abierto, sin reenvío de puertos, sin agujeros de entrada en el cortafuegos. Sencillamente no hay nada público que escanear o atacar.",
                "Nulla è pubblicato su internet pubblica — niente RDP aperto, niente port forwarding, nessun varco in ingresso nel firewall. Semplicemente non c'è nulla di pubblico da scansionare o attaccare.",
                "Niets wordt op het publieke internet gepubliceerd — geen open RDP, geen port-forwarding, geen inkomende gaten in de firewall. Er is simpelweg niets publieks om te scannen of aan te vallen."),
            "End-to-end encrypted": _t(
                "Chiffré de bout en bout", "Ende-zu-Ende verschlüsselt", "Cifrado de extremo a extremo",
                "Crittografato end-to-end", "End-to-end versleuteld"),
            "Every link between devices is encrypted end to end with modern key exchange, so traffic stays private even across untrusted networks.": _t(
                "Chaque liaison entre appareils est chiffrée de bout en bout avec un échange de clés moderne, pour que le trafic reste privé même sur des réseaux non fiables.",
                "Jede Verbindung zwischen Geräten ist Ende-zu-Ende mit modernem Schlüsselaustausch verschlüsselt, sodass der Verkehr selbst in nicht vertrauenswürdigen Netzen privat bleibt.",
                "Cada enlace entre dispositivos está cifrado de extremo a extremo con intercambio de claves moderno, para que el tráfico siga siendo privado incluso en redes no confiables.",
                "Ogni collegamento tra dispositivi è crittografato end-to-end con scambio di chiavi moderno, così il traffico resta privato anche su reti non attendibili.",
                "Elke verbinding tussen apparaten is end-to-end versleuteld met moderne sleuteluitwisseling, zodat verkeer privé blijft, zelfs over niet-vertrouwde netwerken."),
            "Access by role": _t(
                "Accès par rôle", "Zugriff nach Rolle", "Acceso por rol", "Accesso per ruolo", "Toegang per rol"),
            "Decide who can reach which devices and who can start a remote session, with role-based rules — not a flat network where everyone can reach everything.": _t(
                "Décidez qui peut atteindre quels appareils et qui peut lancer une session à distance, avec des règles par rôle — pas un réseau plat où chacun atteint tout.",
                "Entscheiden Sie mit rollenbasierten Regeln, wer welche Geräte erreicht und wer eine Remote-Sitzung startet — kein flaches Netz, in dem jeder alles erreicht.",
                "Decida quién puede llegar a qué dispositivos y quién puede iniciar una sesión remota, con reglas por rol — no una red plana donde todos llegan a todo.",
                "Decidi chi può raggiungere quali dispositivi e chi può avviare una sessione remota, con regole per ruolo — non una rete piatta in cui tutti raggiungono tutto.",
                "Bepaal met rolgebaseerde regels wie welke apparaten kan bereiken en wie een externe sessie kan starten — geen plat netwerk waar iedereen alles bereikt."),
            "Device enrollment": _t(
                "Enrôlement des appareils", "Geräteregistrierung", "Inscripción de dispositivos", "Registrazione dei dispositivi", "Apparaatregistratie"),
            "Add a device in minutes with a one-time key; remove it in one click when a laptop is lost or a contractor leaves, and its access is gone at once.": _t(
                "Ajoutez un appareil en quelques minutes avec une clé à usage unique ; retirez-le en un clic lorsqu'un ordinateur est perdu ou qu'un prestataire part, et son accès disparaît aussitôt.",
                "Fügen Sie ein Gerät in Minuten mit einem Einmalschlüssel hinzu; entfernen Sie es mit einem Klick, wenn ein Laptop verloren geht oder ein Dienstleister geht — sein Zugriff ist sofort weg.",
                "Añada un dispositivo en minutos con una clave de un solo uso; retírelo en un clic cuando se pierda un portátil o se vaya un colaborador, y su acceso desaparece al instante.",
                "Aggiungi un dispositivo in pochi minuti con una chiave monouso; rimuovilo con un clic quando un portatile viene perso o un collaboratore se ne va, e il suo accesso sparisce all'istante.",
                "Voeg een apparaat in minuten toe met een eenmalige sleutel; verwijder het met één klik wanneer een laptop kwijtraakt of een contractor vertrekt, en de toegang is meteen weg."),
            "Session audit log": _t(
                "Journal d'audit des sessions", "Sitzungs-Audit-Log", "Registro de auditoría de sesiones",
                "Log di audit delle sessioni", "Sessie-auditlog"),
            "A record of who connected to what, and when — remote-desktop sessions and network access alike, ready for review.": _t(
                "Un relevé de qui s'est connecté à quoi, et quand — sessions de bureau à distance comme accès réseau, prêt pour revue.",
                "Ein Protokoll, wer sich wann womit verbunden hat — Remote-Desktop-Sitzungen wie Netzwerkzugriffe, bereit zur Prüfung.",
                "Un registro de quién se conectó a qué, y cuándo — tanto sesiones de escritorio remoto como accesos de red, listo para revisión.",
                "Un registro di chi si è connesso a cosa, e quando — sessioni di desktop remoto e accessi di rete allo stesso modo, pronto per la revisione.",
                "Een overzicht van wie met wat verbond, en wanneer — zowel extern-bureaubladsessies als netwerktoegang, klaar voor beoordeling."),
            "Works on every device": _t(
                "Fonctionne sur tous les appareils", "Läuft auf jedem Gerät", "Funciona en todos los dispositivos",
                "Funziona su ogni dispositivo", "Werkt op elk apparaat"),
            "Windows, macOS and Linux for desktops and servers, with mobile clients for phones and tablets — the same network, everywhere your team works.": _t(
                "Windows, macOS et Linux pour postes et serveurs, avec des clients mobiles pour téléphones et tablettes — le même réseau, partout où travaille votre équipe.",
                "Windows, macOS und Linux für Desktops und Server, mit mobilen Clients für Telefone und Tablets — dasselbe Netzwerk, überall wo Ihr Team arbeitet.",
                "Windows, macOS y Linux para equipos de escritorio y servidores, con clientes móviles para teléfonos y tabletas — la misma red, dondequiera que trabaje su equipo.",
                "Windows, macOS e Linux per desktop e server, con client mobili per telefoni e tablet — la stessa rete, ovunque lavori il tuo team.",
                "Windows, macOS en Linux voor desktops en servers, met mobiele clients voor telefoons en tablets — hetzelfde netwerk, overal waar uw team werkt."),
            "One grid, one sign-in": _t(
                "Une grille, une seule connexion", "Ein Grid, eine Anmeldung", "Una cuadrícula, un inicio de sesión",
                "Una griglia, un unico accesso", "Eén grid, één aanmelding"),
            "Connect shares the grid's single sign-on, SSO and SCIM, so the same identities and controls that run the rest of FulcrumGrid run your network too.": _t(
                "Connect partage l'authentification unique de la grille, SSO et SCIM, pour que les mêmes identités et contrôles qui pilotent le reste de FulcrumGrid pilotent aussi votre réseau.",
                "Connect nutzt die Single-Sign-on der Grid, SSO und SCIM, sodass dieselben Identitäten und Kontrollen, die den Rest von FulcrumGrid steuern, auch Ihr Netzwerk steuern.",
                "Connect comparte el inicio de sesión único de la cuadrícula, SSO y SCIM, para que las mismas identidades y controles que rigen el resto de FulcrumGrid rijan también su red.",
                "Connect condivide il single sign-on della griglia, SSO e SCIM, così le stesse identità e gli stessi controlli che governano il resto di FulcrumGrid governano anche la tua rete.",
                "Connect deelt de single sign-on van het grid, SSO en SCIM, zodat dezelfde identiteiten en controles die de rest van FulcrumGrid aansturen ook uw netwerk aansturen."),
            # ---- 03 · Built for ----
            "03 · Built for": _t("03 · Conçu pour", "03 · Entwickelt für", "03 · Diseñado para", "03 · Pensato per", "03 · Gebouwd voor"),
            "Built for distributed teams.": _t(
                "Conçu pour les équipes distribuées.", "Gebaut für verteilte Teams.", "Diseñado para equipos distribuidos.",
                "Pensato per team distribuiti.", "Gebouwd voor gedistribueerde teams."),
            "IT &amp; operations": _t(
                "Informatique &amp; exploitation", "IT &amp; Betrieb", "TI &amp; operaciones", "IT &amp; operation", "IT &amp; operations"),
            "Give the team secure access to servers and machines without opening ports or standing up a bastion — and cut it off the moment a device leaves.": _t(
                "Donnez à l'équipe un accès sécurisé aux serveurs et machines sans ouvrir de ports ni monter de bastion — et coupez-le dès qu'un appareil s'en va.",
                "Geben Sie dem Team sicheren Zugriff auf Server und Maschinen, ohne Ports zu öffnen oder einen Bastion-Host aufzusetzen — und kappen Sie ihn, sobald ein Gerät geht.",
                "Dé al equipo acceso seguro a servidores y máquinas sin abrir puertos ni levantar un bastión — y córtelo en cuanto un dispositivo se va.",
                "Dai al team accesso sicuro a server e macchine senza aprire porte né allestire un bastion — e taglialo nel momento in cui un dispositivo se ne va.",
                "Geef het team veilige toegang tot servers en machines zonder poorten te openen of een bastion op te zetten — en snijd het af zodra een apparaat vertrekt."),
            "Remote &amp; hybrid staff": _t(
                "Personnel à distance &amp; hybride", "Remote- &amp; Hybrid-Mitarbeitende", "Personal remoto &amp; híbrido",
                "Personale remoto &amp; ibrido", "Externe &amp; hybride medewerkers"),
            "Reach the office desktop, the ERP box or a lab machine from home or the road, over a private link that feels local.": _t(
                "Atteignez le poste du bureau, le serveur ERP ou une machine de labo depuis chez vous ou en déplacement, via une liaison privée qui semble locale.",
                "Erreichen Sie den Büro-Desktop, den ERP-Server oder eine Labormaschine von zu Hause oder unterwegs, über eine private Verbindung, die sich lokal anfühlt.",
                "Llegue al escritorio de la oficina, el servidor ERP o una máquina de laboratorio desde casa o de viaje, por un enlace privado que se siente local.",
                "Raggiungi il desktop dell'ufficio, il server ERP o una macchina di laboratorio da casa o in viaggio, tramite un collegamento privato che sembra locale.",
                "Bereik het kantoorbureaublad, de ERP-server of een labmachine van thuis of onderweg, via een privéverbinding die lokaal aanvoelt."),
            "Multi-site businesses": _t(
                "Entreprises multi-sites", "Unternehmen mit mehreren Standorten", "Empresas multisede",
                "Aziende multi-sede", "Bedrijven met meerdere locaties"),
            "Join branches, warehouses and the cloud into one network, so every location is reachable without a tangle of site-to-site tunnels.": _t(
                "Réunissez succursales, entrepôts et cloud en un seul réseau, pour que chaque site soit joignable sans enchevêtrement de tunnels site à site.",
                "Verbinden Sie Filialen, Lager und Cloud zu einem Netzwerk, sodass jeder Standort erreichbar ist — ohne ein Gewirr von Site-to-Site-Tunneln.",
                "Una sucursales, almacenes y la nube en una sola red, para que cada ubicación sea alcanzable sin una maraña de túneles sitio a sitio.",
                "Unisci filiali, magazzini e cloud in un'unica rete, così ogni sede è raggiungibile senza un groviglio di tunnel site-to-site.",
                "Voeg vestigingen, magazijnen en de cloud samen tot één netwerk, zodat elke locatie bereikbaar is zonder een wirwar van site-to-site-tunnels."),
            # ---- 04 · How it works ----
            "04 · How it works": _t("04 · Comment ça marche", "04 · So funktioniert's", "04 · Cómo funciona", "04 · Come funziona", "04 · Hoe het werkt"),
            "Install, enroll, connect.": _t(
                "Installez, enrôlez, connectez.", "Installieren, registrieren, verbinden.", "Instale, inscriba, conecte.",
                "Installa, registra, connetti.", "Installeer, registreer, verbind."),
            "No hardware, no port-forwarding, nothing to expose — your private network is up the same day.": _t(
                "Pas de matériel, pas de redirection de ports, rien à exposer — votre réseau privé est en place le jour même.",
                "Keine Hardware, kein Port-Forwarding, nichts offenzulegen — Ihr privates Netzwerk steht noch am selben Tag.",
                "Sin hardware, sin reenvío de puertos, nada que exponer — su red privada está lista el mismo día.",
                "Niente hardware, niente port forwarding, nulla da esporre — la tua rete privata è pronta lo stesso giorno.",
                "Geen hardware, geen port-forwarding, niets bloot te geven — uw privénetwerk staat dezelfde dag."),
            "Install the client": _t(
                "Installez le client", "Installieren Sie den Client", "Instale el cliente", "Installa il client", "Installeer de client"),
            "Put the Connect client on each device — desktop, server, phone — and sign in with your grid account.": _t(
                "Mettez le client Connect sur chaque appareil — poste, serveur, téléphone — et connectez-vous avec votre compte de la grille.",
                "Installieren Sie den Connect-Client auf jedem Gerät — Desktop, Server, Telefon — und melden Sie sich mit Ihrem Grid-Konto an.",
                "Instale el cliente de Connect en cada dispositivo — equipo, servidor, teléfono — e inicie sesión con su cuenta de la cuadrícula.",
                "Metti il client Connect su ogni dispositivo — desktop, server, telefono — e accedi con il tuo account della griglia.",
                "Zet de Connect-client op elk apparaat — desktop, server, telefoon — en meld u aan met uw grid-account."),
            "Enroll with a key": _t(
                "Enrôlez avec une clé", "Mit einem Schlüssel registrieren", "Inscriba con una clave", "Registra con una chiave", "Registreer met een sleutel"),
            "Each device joins the network with a one-time key and inherits the access rules for its role. No manual IP or firewall work.": _t(
                "Chaque appareil rejoint le réseau avec une clé à usage unique et hérite des règles d'accès de son rôle. Aucun travail manuel d'IP ou de pare-feu.",
                "Jedes Gerät tritt dem Netzwerk mit einem Einmalschlüssel bei und erbt die Zugriffsregeln seiner Rolle. Keine manuelle IP- oder Firewall-Arbeit.",
                "Cada dispositivo se une a la red con una clave de un solo uso y hereda las reglas de acceso de su rol. Sin trabajo manual de IP ni de cortafuegos.",
                "Ogni dispositivo si unisce alla rete con una chiave monouso ed eredita le regole di accesso del suo ruolo. Nessun lavoro manuale su IP o firewall.",
                "Elk apparaat sluit zich aan bij het netwerk met een eenmalige sleutel en erft de toegangsregels van zijn rol. Geen handmatig IP- of firewallwerk."),
            "Connect peer-to-peer": _t(
                "Connectez en pair à pair", "Peer-to-Peer verbinden", "Conecte entre pares", "Connetti peer-to-peer", "Verbind peer-to-peer"),
            "Devices find each other and link directly over the encrypted mesh — remote desktop and network access, with no server in the middle.": _t(
                "Les appareils se trouvent et se relient directement sur le maillage chiffré — bureau à distance et accès réseau, sans serveur au milieu.",
                "Geräte finden einander und verbinden sich direkt über das verschlüsselte Mesh — Remote-Desktop und Netzwerkzugriff, ohne Server dazwischen.",
                "Los dispositivos se encuentran y se enlazan directamente por la malla cifrada — escritorio remoto y acceso a la red, sin servidor en medio.",
                "I dispositivi si trovano e si collegano direttamente sulla mesh cifrata — desktop remoto e accesso alla rete, senza server nel mezzo.",
                "Apparaten vinden elkaar en koppelen rechtstreeks over de versleutelde mesh — extern bureaublad en netwerktoegang, zonder server ertussen."),
            "Govern from one console": _t(
                "Gouvernez depuis une console", "Von einer Konsole steuern", "Gobierne desde una consola",
                "Governa da un'unica console", "Beheer vanuit één console"),
            "Add and remove devices, set who can reach what, and read the session audit log from a single admin console.": _t(
                "Ajoutez et retirez des appareils, définissez qui atteint quoi et consultez le journal d'audit des sessions depuis une seule console d'administration.",
                "Fügen Sie Geräte hinzu und entfernen Sie sie, legen Sie fest, wer was erreicht, und lesen Sie das Sitzungs-Audit-Log in einer einzigen Admin-Konsole.",
                "Añada y quite dispositivos, defina quién llega a qué y lea el registro de auditoría de sesiones desde una única consola de administración.",
                "Aggiungi e rimuovi dispositivi, stabilisci chi raggiunge cosa e leggi il log di audit delle sessioni da un'unica console di amministrazione.",
                "Voeg apparaten toe en verwijder ze, bepaal wie wat bereikt en lees het sessie-auditlog vanuit één beheerconsole."),
            # ---- 05 · The FulcrumGrid family ----
            "05 · The FulcrumGrid family": _t(
                "05 · La famille FulcrumGrid", "05 · Die FulcrumGrid-Familie", "05 · La familia FulcrumGrid",
                "05 · La famiglia FulcrumGrid", "05 · De FulcrumGrid-familie"),
            "Explore the rest of the grid.": _t(
                "Découvrez le reste de la grille.", "Entdecken Sie den Rest des Grids.",
                "Explore el resto de la cuadrícula.", "Esplora il resto della griglia.",
                "Ontdek de rest van het grid."),
            "Connect is one of several FulcrumGrid apps, each built to the same standard. Explore the others built for your operations.": _t(
                "Connect est l'une des nombreuses applications FulcrumGrid, chacune conçue selon le même standard. Découvrez les autres, conçues pour vos opérations.",
                "Connect ist eine von mehreren FulcrumGrid-Apps, jede nach demselben Standard gebaut. Entdecken Sie die anderen, gebaut für Ihren Betrieb.",
                "Connect es una de las varias aplicaciones de FulcrumGrid, cada una creada con el mismo estándar. Explore las demás, creadas para sus operaciones.",
                "Connect è una delle diverse app FulcrumGrid, ognuna costruita secondo lo stesso standard. Esplora le altre, costruite per le tue operazioni.",
                "Connect is een van de vele FulcrumGrid-apps, elk gebouwd volgens dezelfde standaard. Ontdek de andere, gebouwd voor uw operatie."),
            "People operations": _t(
                "Gestion du personnel", "Personalmanagement", "Gestión de personas",
                "Gestione del personale", "Personeelsbeheer"),
            "Operations dashboard": _t(
                "Tableau de bord des opérations", "Betriebs-Dashboard", "Panel de operaciones",
                "Dashboard operativa", "Operationeel dashboard"),
            "Receivables &amp; payments": _t(
                "Créances &amp; paiements", "Forderungen &amp; Zahlungen", "Cobros &amp; pagos",
                "Crediti &amp; pagamenti", "Vorderingen &amp; betalingen"),
            "Logistics &amp; finance": _t(
                "Logistique &amp; finances", "Logistik &amp; Finanzen", "Logística &amp; finanzas",
                "Logistica &amp; finanza", "Logistiek &amp; financiën"),
            "Group dashboard": _t(
                "Tableau de bord du groupe", "Gruppen-Dashboard", "Panel del grupo",
                "Dashboard di gruppo", "Groepsdashboard"),
            "More apps →": _t(
                "Plus d'applications →", "Weitere Apps →", "Más apps →", "Altre app →", "Meer apps →"),
            "Assure, Close &amp; more": _t(
                "Assure, Close &amp; plus", "Assure, Close &amp; mehr", "Assure, Close &amp; más",
                "Assure, Close &amp; altro", "Assure, Close &amp; meer"),
            # ---- CTA ----
            "One private network.<br />Nothing exposed.": _t(
                "Un réseau privé.<br />Rien d'exposé.",
                "Ein privates Netzwerk.<br />Nichts offengelegt.",
                "Una red privada.<br />Nada expuesto.",
                "Una rete privata.<br />Niente di esposto.",
                "Eén privénetwerk.<br />Niets blootgesteld."),
            "See how Connect links your team, offices and servers — with remote desktop built in and no open ports.": _t(
                "Voyez comment Connect relie votre équipe, vos bureaux et vos serveurs — avec le bureau à distance intégré et aucun port ouvert.",
                "Sehen Sie, wie Connect Ihr Team, Ihre Büros und Server verbindet — mit integriertem Remote-Desktop und ohne offene Ports.",
                "Vea cómo Connect enlaza su equipo, oficinas y servidores — con escritorio remoto integrado y sin puertos abiertos.",
                "Scopri come Connect collega il tuo team, i tuoi uffici e i tuoi server — con desktop remoto integrato e nessuna porta aperta.",
                "Zie hoe Connect uw team, kantoren en servers verbindt — met ingebouwd extern bureaublad en geen open poorten."),
        },
    },
}
