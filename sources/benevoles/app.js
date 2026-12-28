(function(){
"use strict";
var STOCK="charabia-benevoles-v1", SEUIL=80;
var SHEETS_URL="__SHEETS_URL__";
var app=document.getElementById("app");

/* ============ Contenu du cours ============ */
function V(id,titre,duree,facultatif){return {type:"video",id:id,titre:titre,duree:duree,facultatif:!!facultatif};}
function P(items){return {type:"points",items:items};}
function T(txt){return {type:"lead",txt:txt};}
function E(liste){return {type:"epreuves",liste:liste};}

function C(liste){return {type:"cas",liste:liste};}
function Q(prompt,options,explain){return {type:"choice",prompt:prompt,options:options,answer:0,explain:explain};}
var Q_IA=__Q_IA__.concat([
 Q("Dans la vidéo sur les réseaux de neurones, comment un réseau apprend-il ?",["En ajustant ses poids pour réduire son erreur sur des exemples","En recopiant des réponses écrites à l’avance par ses programmeurs","En cherchant la bonne réponse sur internet à chaque nouvelle question","En mémorisant mot pour mot chaque question qu’on lui a déjà posée"],"L’apprentissage ajuste petit à petit les poids du réseau pour réduire une mesure d’erreur calculée sur des exemples. C’est la descente de gradient."),
 Q("À quoi sert le mécanisme d’attention dans un transformeur ?",["À faire tenir compte à chaque mot des autres mots du texte","À vérifier la réponse avant de l’afficher","À choisir la langue de la réponse selon celle de la question posée","À limiter la longueur de la réponse"],"L’attention ajuste le sens de chaque mot selon le contexte : « avocat » ne veut pas dire la même chose près de « tribunal » ou près de « salade »."),
]);
var Q_OUV=[
 Q("Un modèle est dit « à poids ouverts ». Qu’est-ce que cela garantit ?",["On peut télécharger ses paramètres et l’utiliser soi-même","On connaît la liste complète de ses données d’entraînement","Il est gratuit pour tous les usages, y compris commerciaux, sans aucune condition","Il a été vérifié par des chercheurs et ne peut donc pas produire de biais"],"Les poids ouverts donnent accès aux paramètres. Ils ne disent rien, à eux seuls, des données d’entraînement ni de la licence."),
 Q("Selon l’Open Source Initiative (2024), que faut-il pour qu’une IA soit open source ?",["Les quatre libertés, plus les paramètres, le code et les données décrites","Des paramètres téléchargeables, quelle que soit la licence","Un accès gratuit dans une application ou sur un site web public","Un éditeur associatif ou public"],"Il faut pouvoir l’utiliser, l’étudier, la modifier et la partager. La définition demande les paramètres, le code d’entraînement et une description détaillée des données."),
 Q("Quelle est la différence entre open data et open source ?",["L’une concerne des données réutilisables, l’autre le code et le modèle","Aucune : ce sont deux noms différents pour désigner la même chose","L’open data ne concerne que les données personnelles publiées par l’État","L’open source interdit tout usage commercial, contrairement à l’open data"],"Des données ouvertes peuvent servir à entraîner un modèle fermé, et un modèle ouvert peut avoir été entraîné sur des données non publiées."),
 Q("La licence Llama de Meta impose une demande spéciale au-delà de 700 millions d’utilisateurs par mois. Qu’en déduire ?",["Poids ouverts, mais licence restrictive : pas open source au sens strict","C’est un modèle entièrement fermé","C’est un modèle open source sans aucune condition d’utilisation","Il est interdit en Europe"],"On parle souvent d’« open source » pour ces modèles. Il est plus juste de dire « à poids ouverts » avec une licence restrictive."),
 Q("Pourquoi une administration peut-elle préférer un modèle ouvert installé sur ses serveurs ?",["Ses données restent chez elle et le modèle peut être examiné","Un modèle ouvert donne toujours de meilleures réponses qu’un modèle fermé","Un modèle installé chez soi ne consomme aucune énergie","Il n’a plus besoin d’être vérifié"],"Garder le modèle chez soi permet de maîtriser les données et d’auditer le système. Cela ne dispense pas de vérifier ses réponses.")
];
var Q_CAS=[
 Q("Aux Pays-Bas, quel critère de l’algorithme des allocations de garde d’enfants a été jugé discriminatoire ?",["La nationalité des demandeurs","Le revenu déclaré","L’âge et le nombre des enfants gardés par la famille","La commune"],"Ne pas avoir uniquement la nationalité néerlandaise augmentait le score de risque. Le gouvernement a démissionné en janvier 2021."),
 Q("En Australie, quel était le défaut central du dispositif Robodebt ?",["Des dettes calculées sur une moyenne annuelle des revenus","Le refus automatique des demandes écrites à la main par les allocataires","Le versement en double des aides à une partie des allocataires","Un fonctionnement limité aux heures de nuit pour réduire les coûts de calcul"],"La moyenne annuelle ne correspondait pas aux revenus réels de chaque quinzaine. Le dispositif a été jugé illégal."),
 Q("En France, que reproche-t-on à l’algorithme de notation des CAF ?",["Il cible davantage les allocataires les plus précaires","Il se trompe dans le calcul du montant des aides versées chaque mois","Il publie en ligne les données personnelles des allocataires contrôlés","Il remplace les conseillers au guichet"],"Des associations ont obtenu le code source en 2023. Quinze organisations ont saisi le Conseil d’État en octobre 2024."),
 Q("En 2023 à New York, des avocats ont cité des décisions de justice qui n’existaient pas. Que montre ce cas ?",["Il faut vérifier les sources données par une IA","Les juges américains utilisent l’IA pour rédiger leurs décisions de justice","Les bases de données juridiques contiennent beaucoup d’erreurs","Les outils d’IA refusent de répondre aux questions de nature juridique"],"C’est une hallucination : le texte avait l’air sérieux mais les références étaient inventées par ChatGPT."),
 Q("Quelle leçon commune transmettre aux élèves à partir de ces affaires ?",["Une décision calculée par une machine doit pouvoir être contestée","Il ne faut jamais utiliser d’ordinateur","Les machines décident toujours plus justement que les humains","Seuls les ingénieurs sont concernés"],"Dans chaque cas, des personnes ont subi les erreurs d’un système automatisé sans pouvoir facilement les contester.")
];
var Q_ANIM=[
 Q("Avant l’arrivée de la classe, que faites-vous en priorité ?",["Vérifier le matériel de la BoxIA","Préparer un diaporama détaillé pour le mini-cours","Installer un assistant d’IA sur le téléphone de chaque élève","Relire avec le professeur le règlement intérieur de l’établissement"],"Un élément manquant bloque un jeu entier. Le binôme vérifie le plateau, le coffre, les cartes, les lampes, les feutres et les diplômes."),
 Q("Pendant l’atelier, qui fait quoi ?",["Le binôme d’animateurs anime, le professeur supervise","Le professeur anime, les animateurs observent","Un seul animateur gère toute la classe","Les élèves s’organisent seuls, les adultes interviennent en cas de besoin"],"Le professeur reste présent et garant du cadre de la classe."),
 Q("Pendant le mini-cours, comment garder l’attention des élèves ?",["Poser des questions simples et faire noter des mots-clés","Lire ses notes sans interruption pour tenir le temps prévu","Remplacer le mini-cours par une vidéo projetée pendant vingt minutes","Garder les questions pour la fin"],"Les mots-clés notés serviront tout de suite dans le premier jeu de vocabulaire."),
 Q("Un élève demande : « Est-ce que l’IA réfléchit comme nous ? » Que répondez-vous ?",["Non : elle calcule la suite la plus probable, sans conscience","Oui, mais plus vite","Personne ne le sait, c’est encore un mystère scientifique","Oui, si on lui parle poliment"],"L’activité « Le chat mange une… » le fait sentir : les élèves devinent le mot le plus probable, comme le modèle."),
 Q("Une équipe recopie la réponse donnée par l’IA sans pouvoir l’expliquer. Que faites-vous ?",["Vous lui demandez d’expliquer chaque étape","Vous validez l’épreuve puisque le résultat final est correct","Vous retirez l’accès à l’outil d’IA à toute la classe jusqu’à la fin","Vous donnez la réponse aux autres équipes"],"L’objectif est un usage choisi de l’IA : comprendre les étapes, pas seulement obtenir le résultat."),
 Q("Une image générée par une équipe montre un stéréotype. Que faites-vous ?",["Vous lancez une discussion collective sur les biais","Vous l’effacez discrètement pour ne gêner personne dans la classe","Vous changez d’outil sans en parler aux élèves","Vous disqualifiez l’équipe qui a écrit le prompt à l’origine de l’image"],"C’est le cœur du jeu sur les images : faire repérer le biais et chercher d’où il vient."),
 Q("Un élève veut écrire son nom et son adresse dans l’outil d’IA. Que faites-vous ?",["Vous l’en empêchez et expliquez pourquoi","Vous le laissez faire, c’est un jeu","Vous lui proposez d’utiliser les informations d’un camarade de classe","Vous laissez faire si le professeur est d’accord"],"On ne confie pas ses données personnelles à ces outils. C’est l’occasion de rappeler ce réflexe."),
 Q("Quelle formule de prompt enseignez-vous aux élèves ?",["Un rôle, une tâche, puis le contexte et les contraintes","Une seule phrase, la plus courte possible, sans aucun détail","Beaucoup de formules de politesse au début et à la fin de la demande","Une liste de mots-clés sans verbe, comme dans un moteur de recherche"],"Exemple : « Agis comme un guide de survie. Donne-moi trois objets pour mon sac. Je suis dans une jungle imaginaire, réponds en deux phrases. »"),
 Q("Au milieu d’un jeu, un élève pose son crayon et dit qu’il abandonne. Que faites-vous ?",["Vous le rejoignez pour reprendre avec lui une étape plus simple","Vous le laissez de côté pour ne pas ralentir son équipe","Vous lui donnez la réponse pour qu’il ne se décourage pas","Vous demandez au professeur de le faire sortir de la salle"],"Un abandon vient souvent d’un blocage. On découpe l’énigme en une petite étape qu’il peut réussir, puis on lui confie une tâche dans l’équipe. Si le malaise continue, on prévient le professeur."),
 Q("Un élève reste en retrait et ne participe pas aux échanges de son équipe. Que faites-vous ?",["Vous lui confiez une tâche précise dans l’équipe","Vous le laissez tranquille, il participera s’il en a envie","Vous le changez d’équipe sans lui en expliquer la raison","Vous l’interrogez devant la classe pour qu’il prenne la parole"],"Une tâche concrète lui donne une place sans le mettre sous pression : lire un indice, noter les mots-clés, ouvrir le coffre. On évite de l’exposer devant tout le groupe."),
 Q("Une équipe tient un camarade à l’écart et ne lui laisse rien faire. Que faites-vous ?",["Vous répartissez les tâches à voix haute pour que chacun en ait une","Vous laissez faire puisque l’équipe avance plus vite comme ça","Vous séparez cette équipe pour toute la suite de l’atelier","Vous résolvez l’énigme à la place de l’équipe pour passer à la suite"],"Chacun doit avoir un rôle pour que l’énigme avance. Si la mise à l’écart continue, on en parle au professeur, qui reste garant du cadre de la classe."),
 Q("Comment se termine l’atelier ?",["Diplômes, éventails mémo, questionnaire et questions","Les élèves repartent en classe dès la fin du dernier jeu de l’escape game","Un contrôle noté pour vérifier ce que chaque élève a retenu de l’atelier","Une vidéo de conclusion"],"Le questionnaire porte sur ce que l’élève a appris, ce qui l’a surpris et ce qu’il veut approfondir.")
];
var Q_FIN=[
 Q("Pourquoi la même question posée deux fois à un assistant peut-elle donner deux réponses différentes ?",["Il tire chaque mot parmi les plus probables","Il consulte une source différente à chaque fois sur internet","Il cherche volontairement à varier ses réponses pour ne pas se répéter","Son éditeur modifie le modèle entre deux questions"],"Le modèle calcule des probabilités puis tire les mots. La température dose cette part de hasard."),
 Q("Que signifie « paramètres » pour un grand modèle de langage ?",["Les réglages appris pendant l’entraînement","Les options que l’utilisateur choisit dans les menus de l’application","Les règles de grammaire écrites à la main par les ingénieurs","Les questions déjà reçues"],"Personne ne les règle à la main. Ils se comptent en centaines de milliards pour les plus grands modèles."),
 Q("Pourquoi les images générées par l’IA montrent-elles souvent des stéréotypes ?",["Elles reproduisent les déséquilibres de leurs données d’entraînement","Les outils sont réglés exprès pour cela","Les élèves écrivent des prompts stéréotypés","Elles viennent d’une banque d’images"],"Le modèle apprend ce qui est fréquent dans ses données. Ce qui est rare ou absent devient invisible."),
 Q("Un éditeur publie les poids de son modèle mais garde secrètes ses données d’entraînement. Comment le qualifier ?",["Modèle à poids ouverts","Modèle open source au sens de l’Open Source Initiative","Modèle fermé, accessible seulement par une application","Jeu de données ouvertes"],"Sans description détaillée des données ni code d’entraînement, il ne répond pas à la définition de l’open source."),
 Q("Dans l’affaire des allocations aux Pays-Bas, qu’est-ce qui a rendu le système injuste ?",["Un critère de risque choisi par des humains","Une panne informatique","Une erreur dans le calcul du montant des allocations versées","Un piratage du système"],"La nationalité avait été retenue comme facteur de risque. Le biais venait d’un choix humain, pas de la machine seule."),
 Q("Quel est le rôle du mini-cours en début d’atelier ?",["Donner le vocabulaire utilisé dans les jeux","Évaluer le niveau de chaque élève avant de former les équipes","Expliquer en détail les mathématiques des réseaux de neurones","Occuper la classe pendant l’installation"],"Algorithme, données, entraînement, prompt : ces mots reviennent tout de suite dans les mots croisés."),
 Q("Une équipe a fini une épreuve bien avant les autres. Que faites-vous ?",["Vous lui faites expliquer sa démarche","Vous lui donnez directement les réponses de l’épreuve suivante","Vous la laissez attendre sans rien faire jusqu’à la fin","Vous l’envoyez souffler les réponses aux autres équipes"],"Faire expliquer consolide ce qui a été compris, sans donner les réponses aux autres."),
 Q("Un élève affirme : « Si c’est l’IA qui le dit, c’est vrai. » Que répondez-vous ?",["Plausible n’est pas vrai : on vérifie","Oui, les IA récentes ne se trompent plus","C’est vrai pour les chiffres mais pas pour les dates","Oui, si la réponse est longue"],"Le modèle optimise la vraisemblance, pas l’exactitude. Le cas des avocats new-yorkais l’illustre bien."),
 Q("Qui est garant du cadre de la classe pendant l’atelier ?",["Le professeur","Le binôme d’animateurs","Le chef d’établissement","Les chefs d’équipe désignés parmi les élèves"],"Le binôme anime. Le professeur supervise et reste garant du cadre."),
 Q("Avant de saisir un texte dans un outil d’IA grand public avec les élèves, que vérifiez-vous ?",["Qu’il ne contient aucune donnée personnelle","Qu’il est écrit sans aucune faute d’orthographe ni de grammaire","Qu’il fait moins de dix lignes pour aller plus vite","Que le professeur l’a relu et validé avant le début de l’atelier"],"Ce qu’on confie à l’outil peut sortir de notre contrôle. Aucun nom, adresse ni photo d’élève.")
];

var SECTIONS=[
 {id:"intro",titre:"Introduction",lecons:[
  {id:"bienvenue",titre:"Bienvenue chez les animateurs",duree:2,blocs:[
   T("Vous allez animer des ateliers CharabIA auprès de collégiens."),
   P(["Notre mission : initier les élèves à l’intelligence artificielle et développer leur esprit critique, en priorité dans les collèges en éducation prioritaire et en zone rurale.",
      "Un atelier dure deux heures. C’est un escape game pédagogique, joué en équipe autour d’un plateau de jeu et animé par un binôme.",
      "Ce cours a trois parties : comprendre l’IA, la voir à l’œuvre dans des cas réels, puis animer. Il se termine par un quiz et un badge."])]}
 ]},
 {id:"ia",titre:"Comprendre l’IA générative",quiz:{id:"quiz-ia",titre:"Quiz · Comprendre l’IA générative",questions:Q_IA},lecons:[
  {id:"llm",titre:"Ce qu’est un grand modèle de langage",duree:12,blocs:[
   T("Un grand modèle de langage prédit le mot suivant, encore et encore."),
   V("LPZh9BOjkQs","Large Language Models explained briefly","8 min"),
   P(["Pour un texte donné, le modèle calcule une probabilité pour chaque mot qui pourrait venir ensuite.",
      "Ses réglages, appelés paramètres, se comptent en centaines de milliards. Personne ne les règle à la main : ils sont ajustés pendant l’entraînement sur d’immenses quantités de texte.",
      "Un second entraînement, avec des retours humains, lui apprend à répondre comme un assistant utile.",
      "Le modèle tire chaque mot parmi les plus probables : la même question peut donc donner des réponses différentes. Un réglage, la température, dose cette part de hasard.",
      "Le texte est découpé en tokens, des morceaux de mots. Le modèle ne lit qu’un nombre limité de tokens à la fois : c’est sa fenêtre de contexte."])]},
  {id:"neurones",titre:"Les réseaux de neurones",duree:5,blocs:[
   T("Un réseau de neurones apprend en corrigeant ses erreurs, un petit pas à la fois."),
   P(["Un réseau est fait de couches de « neurones » : chacun contient un nombre, calculé à partir de la couche précédente.",
      "Les connexions entre neurones ont des poids. Ce sont eux qui changent pendant l’apprentissage.",
      "Pour apprendre, on mesure l’erreur du réseau sur des exemples, puis on ajuste les poids pour la réduire : c’est la descente de gradient, comme une bille qui descend une pente.",
      "La rétropropagation calcule dans quel sens ajuster chaque poids."]),
   V("aircAruvnKk","But what is a neural network?","19 min",true),
   V("IHZwWFHWa-w","Gradient descent, how neural networks learn","21 min",true),
   V("Ilg3gGewQ5U","What is backpropagation really doing?","14 min",true)]},
  {id:"transformeurs",titre:"Transformeurs et attention",duree:5,blocs:[
   T("Les modèles de langage actuels reposent sur une architecture appelée transformeur."),
   P(["Le texte est découpé en morceaux, les tokens. Chacun devient une longue liste de nombres qui représente son sens.",
      "L’attention permet à chaque token de tenir compte des autres : « avocat » n’a pas le même sens près de « tribunal » ou près de « salade ».",
      "Ces opérations sont répétées dans de nombreuses couches. À la fin, le modèle obtient une probabilité pour chaque token suivant."]),
   V("wjZofJX0v4M","Transformers, the tech behind LLMs","27 min",true),
   V("eMlx5fFNoYc","Attention in transformers, step-by-step","26 min",true)]},
  {id:"limites",titre:"Capacités et limites",duree:5,blocs:[
   T("Plausible n’est pas vrai : c’est le message central de nos ateliers."),
   P(["Le modèle optimise la vraisemblance, pas l’exactitude. Il peut inventer une source, un chiffre ou une citation avec aplomb.",
      "Il reproduit les déséquilibres de ses données : des biais et des stéréotypes, visibles notamment dans les images générées.",
      "Ses connaissances s’arrêtent à une date, et il ne se modifie pas pendant la conversation.",
      "Ce qu’on lui confie peut sortir de notre contrôle : jamais de données personnelles dans un outil grand public."])]}
 ]},
 {id:"ouverts",titre:"Modèles ouverts et cas réels",quiz:{id:"quiz-cas",titre:"Quiz · Modèles ouverts et cas réels",questions:Q_OUV.concat(Q_CAS)},lecons:[
  {id:"open",titre:"Open source, poids ouverts, open data",duree:5,blocs:[
   T("« Ouvert » ne veut pas toujours dire la même chose. Trois notions à ne pas confondre."),
   P(["Modèle fermé : on l’utilise par une application ou un service, sans accès à ses paramètres ni à ses données. C’est le cas des grands assistants commerciaux.",
      "Modèle à poids ouverts : ses paramètres sont téléchargeables. On peut le faire tourner sur ses propres machines, mais on ne connaît pas forcément ses données d’entraînement, et la licence peut poser des conditions.",
      "Modèle open source : en 2024, l’Open Source Initiative a défini l’IA open source. Il faut pouvoir l’utiliser, l’étudier, la modifier et la partager, avec les paramètres, le code d’entraînement et une description détaillée des données.",
      "Open data : des données publiées pour être librement réutilisées. Elles peuvent nourrir un modèle ouvert comme un modèle fermé.",
      "Pourquoi c’est important : un modèle ouvert peut être examiné par des chercheurs et installé chez soi, ce qui évite d’envoyer ses données à un éditeur extérieur."]),
   {type:"lien",href:"https://opensource.org/ai/open-source-ai-definition",txt:"Lire la définition de l’Open Source Initiative (en anglais)"}]},
  {id:"cas",titre:"Quand les algorithmes se trompent",duree:6,blocs:[
   T("Des cas réels pour illustrer vos propos devant les élèves."),
   C([["Pays-Bas · allocations de garde d’enfants","L’administration fiscale a utilisé un modèle de risque pour repérer les fraudes. Ne pas avoir uniquement la nationalité néerlandaise augmentait le score. Des milliers de familles ont été accusées à tort. Le gouvernement a démissionné en janvier 2021.","Les biais : une donnée choisie par des humains rend le système discriminatoire.","https://www.amnesty.org/en/latest/news/2021/10/xenophobic-machines-dutch-child-benefit-scandal/"],
      ["Australie · Robodebt","De 2016 à 2019, l’État a calculé automatiquement des dettes d’allocataires à partir d’une moyenne annuelle de leurs revenus. Des centaines de milliers de dettes étaient fausses. Le dispositif a été jugé illégal et une commission royale l’a condamné en 2023.","Une règle de calcul simple peut être fausse. La décision doit pouvoir être contestée.","https://www.legalaid.vic.gov.au/learning-from-the-failures-of-robodebt"],
      ["France · score de risque des CAF","La Caisse nationale des allocations familiales attribue à chaque allocataire un score de risque qui oriente les contrôles. Des associations ont obtenu le code en 2023 : les plus précaires obtiennent des scores plus élevés. Quinze organisations ont saisi le Conseil d’État en octobre 2024.","La transparence : sans le code, impossible de vérifier ce que fait l’algorithme.","https://www.amnesty.fr/liberte-d-expression/actualites/france-l-algorithme-de-la-caisse-nationale-des-allocations-familiales-cible-les-plus-precaire"],
      ["États-Unis · les avocats et les fausses décisions","En 2023, deux avocats de New York ont cité devant le juge des décisions de justice inventées par ChatGPT. Ils ont été sanctionnés.","Les hallucinations : vérifier chaque source, même quand le texte a l’air sérieux.","https://leclaireur.fnac.com/article/315344-deux-avocats-sanctionnes-pour-avoir-utilise-chatgpt-au-tribunal/"]]),
   {type:"p",txt:"Avec les élèves, racontez le cas en deux phrases puis demandez : qui a été touché ? qui aurait pu s’en rendre compte ? comment l’éviter ?"}]}
 ]},
 {id:"animer",titre:"Animer un atelier",quiz:{id:"quiz-anim",titre:"Quiz · Animer un atelier",questions:Q_ANIM},lecons:[
  {id:"format",titre:"Le format d’un atelier",duree:4,blocs:[
   T("Deux heures, 15 élèves, un binôme d’animateurs."),
   E([["Lancement · 5 min","Accueillir les élèves, présenter le thème et les règles, former des équipes équilibrées."],
      ["Mini-cours · 20 min","Introduire les notions clés de l’IA de façon interactive."],
      ["Jeux · 85 min","Les élèves jouent en équipes rivales autour du plateau de jeu. Chaque épreuve réussie débloque la suivante."],
      ["Clôture · 15 min","Bilan, questions, remise des diplômes et retours à chaud."]]),
   P(["Le binôme anime. Le professeur supervise.",
      "Avant la séance, vérifiez le matériel de la BoxIA : plateau de jeu, pions, coffre avec cadenas, fiches, cartes, lampes à lumière bleue, feutres effaçables, diplômes et éventails mémo."])]},
  {id:"minicours",titre:"Le mini-cours",duree:5,blocs:[
   T("Vingt minutes pour donner aux élèves le vocabulaire dont ils auront besoin dans les jeux."),
   P(["Ce qu’est l’IA : un système qui réalise des tâches demandant normalement de l’intelligence humaine. Elle donne l’impression de comprendre, mais n’a aucune conscience.",
      "Un peu d’histoire : le mot apparaît en 1956 à Dartmouth, Deep Blue bat le champion d’échecs en 1997, Siri arrive en 2011. Aujourd’hui, l’IA générative crée du texte, des images et de la musique.",
      "La recette : un algorithme, des données pour apprendre, un entraînement sur des milliards d’exemples.",
      "Les probabilités : commencez « Le chat mange une… » et laissez la classe compléter. Les élèves viennent de faire comme l’IA.",
      "Les pièges : hallucinations, biais et impact environnemental.",
      "Le prompt : un rôle, une tâche, puis le contexte et les contraintes.",
      "Posez régulièrement des questions simples et faites noter des mots-clés : ils serviront tout de suite."])]},
  {id:"jeux",titre:"Les jeux et ce qu’ils apprennent",duree:4,blocs:[
   T("Chaque atelier a son univers, mais les jeux suivent la même logique."),
   E([["Vocabulaire","Des mots croisés pour réactiver les notions du mini-cours. La grille donne le code qui ouvre le coffre.","Retenir les mots pour parler de l’IA."],
      ["Prompts et réponses","Associer des consignes aux réponses qu’elles ont produites, puis faire émerger les critères d’un bon prompt.","La qualité de la consigne détermine la qualité de la réponse."],
      ["Raisonnement","Résoudre une énigme mathématique, avec l’aide possible d’une IA. L’équipe qui explique le mieux son raisonnement gagne.","Utiliser l’IA pour comprendre les étapes, pas pour recopier un résultat."],
      ["Images et biais","Générer une image à partir d’un récit lu à voix haute, présenter les images puis voter.","Écrire un prompt précis, repérer les stéréotypes et en débattre."]])]},
  {id:"pratiques",titre:"Les bonnes pratiques",duree:4,blocs:[
   T("Ce qui fait la différence pendant les deux heures."),
   P(["Tenez le temps : les jeux enchaînent les épreuves, un retard au début se paie à la fin.",
      "Ne donnez pas les réponses. Relancez avec une question.",
      "Faites expliquer : une équipe qui a la bonne réponse doit pouvoir dire comment elle l’a trouvée.",
      "Transformez chaque surprise en discussion : une erreur de l’IA ou une image biaisée sont les meilleurs moments de l’atelier.",
      "Aucune donnée personnelle d’élève dans les outils d’IA : ni nom, ni adresse, ni photo.",
      "Terminez à l’heure : diplômes, éventails mémo, questionnaire et questions des élèves."])]}
 ]}
];
var FINAL={id:"final",titre:"Quiz final",questions:Q_FIN};


/* ============ Outils ============ */
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function go(h){if(location.hash===h) route(); else location.hash=h;}
function top(){window.scrollTo({top:0,behavior:"auto"});}
var S; try{S=JSON.parse(localStorage.getItem(STOCK))||{};}catch(e){S={};}
S.vu=S.vu||{}; S.quiz=S.quiz||{};
function save(){try{localStorage.setItem(STOCK,JSON.stringify(S));}catch(e){}}
function newId(){var A="23456789ABCDEFGHJKMNPQRSTVWXYZ",b=new Uint8Array(8),s="";crypto.getRandomValues(b);for(var i=0;i<8;i++)s+=A[b[i]%A.length];return "ANIM-"+new Date().getFullYear()+"-"+s.slice(0,4)+"-"+s.slice(4);}

/* Liste ordonnée des étapes (leçons disponibles, quiz de section, quiz final, badge) */
var STEPS=[];
SECTIONS.forEach(function(sec){
  sec.lecons.forEach(function(l){ if(!l.bientot) STEPS.push({type:"lecon",sec:sec,l:l,href:"#/lecon/"+l.id,id:l.id}); });
  if(sec.quiz) STEPS.push({type:"quiz",sec:sec,q:sec.quiz,href:"#/quiz/"+sec.quiz.id,id:sec.quiz.id});
});
STEPS.push({type:"quiz",q:FINAL,href:"#/quiz/final",id:"final"});
function done(st){return st.type==="lecon"?!!S.vu[st.id]:!!(S.quiz[st.id]&&S.quiz[st.id].ok);}
function nextStep(){for(var i=0;i<STEPS.length;i++) if(!done(STEPS[i])) return STEPS[i]; return {href:"#/badge",id:"badge"};}
function stepIndex(id){for(var i=0;i<STEPS.length;i++) if(STEPS[i].id===id) return i; return -1;}
function minutes(){var m=0;SECTIONS.forEach(function(s){s.lecons.forEach(function(l){m+=l.duree||0;});});return m;}

/* ============ Accueil et sommaire ============ */
function screenHome(){
  var nx=nextStep(), started=Object.keys(S.vu).length>0;
  var rows=SECTIONS.map(function(sec,si){
    return '<div class="sec"><h3>'+(si+1)+'. '+esc(sec.titre)+'</h3><ol class="lessons">'+
      sec.lecons.map(function(l){var ok=S.vu[l.id];
        return '<li class="'+(l.bientot?"soon":(ok?"ok":""))+'">'+(l.bientot?'<span>'+esc(l.titre)+'</span><em>Bientôt</em>':'<a href="#/lecon/'+l.id+'">'+esc(l.titre)+'</a><em>'+(ok?"Vue":(l.duree?l.duree+" min":""))+'</em>')+'</li>';}).join("")+
      (sec.quiz?'<li class="'+(S.quiz[sec.quiz.id]&&S.quiz[sec.quiz.id].ok?"ok":"")+'"><a href="#/quiz/'+sec.quiz.id+'">'+esc(sec.quiz.titre)+'</a><em>'+(S.quiz[sec.quiz.id]?S.quiz[sec.quiz.id].score+" %":"Quiz")+'</em></li>':'')+
    '</ol></div>';}).join("")+
    '<div class="sec"><h3>'+(SECTIONS.length+1)+'. Conclusion</h3><ol class="lessons"><li class="'+(S.quiz.final&&S.quiz.final.ok?"ok":"")+'"><a href="#/quiz/final">Quiz final</a><em>'+(S.quiz.final?S.quiz.final.score+" %":SEUIL+" % pour le badge")+'</em></li><li><a href="#/badge">Badge Animateur CharabIA</a><em>'+(S.badge?"Obtenu":"")+'</em></li></ol></div>';
  app.innerHTML='<div class="stack">'+
    '<section class="dark stack full" style="gap:26px"><span class="eyebrow">Formation des bénévoles</span><h1>Animer un atelier CharabIA</h1>'+
    '<p class="lead">Cette formation dure environ une heure. Elle vous donnera les clés pour mieux comprendre l’IA, illustrer vos propos par des cas réels et animer un atelier avec assurance.</p>'+
    '<div class="row"><a class="btn" href="'+nx.href+'">'+(started?"Reprendre":"Commencer le cours")+'</a></div></section>'+
    '<section class="card stack"><h2>Sommaire</h2><div class="toc">'+rows+'</div></section></div>';
}

/* ============ Leçon ============ */
function blocHtml(b){
  if(b.type==="lead") return '<p class="lead">'+esc(b.txt)+'</p>';
  if(b.type==="points") return '<ul class="keys">'+b.items.map(function(x){return '<li>'+esc(x)+'</li>';}).join("")+'</ul>';
  if(b.type==="p") return '<p>'+esc(b.txt)+'</p>';
  if(b.type==="lien") return '<a class="src" href="'+esc(b.href)+'" target="_blank" rel="noopener">'+esc(b.txt)+'</a>';
  if(b.type==="video") return '<figure class="video"><button type="button" class="poster" data-v="'+b.id+'" aria-label="Lire la vidéo '+esc(b.titre)+'"><img src="https://i.ytimg.com/vi/'+b.id+'/hqdefault.jpg" alt="" loading="lazy"><span class="play" aria-hidden="true"></span></button>'+
    '<figcaption><b>'+esc(b.titre)+'</b><span>3Blue1Brown · '+b.duree+' · en anglais · <a href="https://www.youtube.com/watch?v='+b.id+'" target="_blank" rel="noopener">Ouvrir sur YouTube</a></span></figcaption></figure>';
  if(b.type==="epreuves") return '<div class="eps">'+b.liste.map(function(e,k){return '<div class="ep"><span class="num">'+(k+1)+'</span><h3>'+esc(e[0])+'</h3>'+(e.length>2?'<p><b>Le jeu.</b> '+esc(e[1])+'</p><p><b>Ce que l’élève apprend.</b> '+esc(e[2])+'</p>':'<p>'+esc(e[1])+'</p>')+'</div>';}).join("")+'</div>';
  if(b.type==="cas") return '<div class="eps">'+b.liste.map(function(e){return '<div class="ep"><h3>'+esc(e[0])+'</h3><p>'+esc(e[1])+'</p><p><b>À retenir.</b> '+esc(e[2])+'</p>'+(e[3]?'<a class="src" href="'+esc(e[3])+'" target="_blank" rel="noopener">Lire l’article</a>':'')+'</div>';}).join("")+'</div>';
  return "";
}
function screenLecon(id){
  var st=null;STEPS.forEach(function(x){if(x.id===id)st=x;}); if(!st) return go("#/");
  var l=st.l, sec=st.sec, i=stepIndex(id), nx=STEPS[i+1];
  var vids=l.blocs.filter(function(b){return b.type==="video"&&b.facultatif;});
  var main=l.blocs.filter(function(b){return !(b.type==="video"&&b.facultatif);});
  app.innerHTML='<div class="stack"><section class="stack" style="gap:12px"><span class="eyebrow">'+esc(sec.titre)+'</span><h2>'+esc(l.titre)+'</h2></section>'+
    '<section class="card stack">'+main.map(blocHtml).join("")+
    (vids.length?'<details class="more"><summary>Approfondir avec 3Blue1Brown ('+vids.length+' vidéo'+(vids.length>1?"s":"")+')</summary><div class="stack">'+vids.map(blocHtml).join("")+'</div></details>':'')+
    '<div class="row nav-lecon">'+retour(STEPS[i-1])+'<button class="btn" id="next">'+(nx?(nx.type==="quiz"?"Passer au quiz":"Leçon suivante"):"Terminer")+'</button></div></section></div>';
  document.getElementById("next").onclick=function(){S.vu[id]=true;save();go(nx?nx.href:"#/");};
}

var FLECHE='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>';
function retour(st){return '<a class="btn ghost prec" href="'+(st?st.href:"#/")+'">'+FLECHE+'<span>'+(st?(st.type==="quiz"?"Quiz précédent":"Leçon précédente"):"Sommaire")+'</span></a>';}
/* ============ Quiz ============ */
function revoir(qid){var r="#/";SECTIONS.forEach(function(sec){if(sec.quiz&&sec.quiz.id===qid){var l=sec.lecons.filter(function(x){return !x.bientot;})[0];if(l)r="#/lecon/"+l.id;}});return r;}
function screenQuiz(qid){
  var q=null; STEPS.forEach(function(x){if(x.id===qid)q=x.q;}); if(!q) return go("#/");
  var list=shuffle(q.questions), i=0, good=0, letters="ABCD";
  function show(){
    top();
    if(i>=list.length){
      var sc=Math.round(100*good/list.length), ok=sc>=SEUIL;
      S.quiz[qid]={score:sc,ok:ok}; save(); majIle();
      var nx=nextStep();
      app.innerHTML='<div class="stack"><section class="card stack"><span class="eyebrow">'+esc(q.titre)+'</span><span class="bigscore">'+sc+'<span style="font-size:.45em;color:var(--encre-2)"> %</span></span>'+
        '<p class="lead">'+(ok?"Validé.":"Il faut "+SEUIL+" % pour valider. Relisez les leçons, puis recommencez.")+'</p>'+
        '<div class="row">'+(ok?'<a class="btn" href="'+nx.href+'">'+(nx.id==="badge"?"Obtenir mon badge":"Continuer")+'</a>':'<button class="btn" id="again">Recommencer le quiz</button><a class="btn ghost" href="'+revoir(qid)+'">Revoir les leçons</a>')+'</div></section></div>';
      var a=document.getElementById("again"); if(a) a.onclick=function(){screenQuiz(qid);};
      return;
    }
    var x=list[i], order=x.options.length===2?[0,1]:shuffle(x.options.map(function(_,k){return k;}));
    app.innerHTML='<section class="card stack"><div class="qhead"><span class="chip">'+esc(q.titre)+'</span><span class="progress" aria-hidden="true"><i style="width:'+Math.round(100*i/list.length)+'%"></i></span><span class="muted" style="font-size:14px">'+(i+1)+' / '+list.length+'</span></div>'+
      '<p class="prompt" id="qp">'+esc(x.prompt)+'</p><div class="opts" role="radiogroup" aria-labelledby="qp">'+order.map(function(k,idx){return '<button class="opt" data-k="'+k+'" role="radio" aria-checked="false"><span class="k">'+letters[idx]+'</span><span>'+esc(x.options[k])+'</span></button>';}).join("")+'</div>'+
      '<div id="fb" aria-live="polite"></div><div class="row" id="acts"></div></section>';
    app.querySelectorAll(".opt").forEach(function(b){b.onclick=function(){
      var k=+b.getAttribute("data-k"), ok=k===x.answer; if(ok) good++;
      app.querySelectorAll(".opt").forEach(function(o){o.disabled=true;});
      b.classList.add(ok?"good":"bad"); if(!ok) app.querySelector('.opt[data-k="'+x.answer+'"]').classList.add("good");
      document.getElementById("fb").innerHTML='<div class="feedback '+(ok?"good":"bad")+'"><strong>'+(ok?"Bonne réponse":"Pas tout à fait")+'</strong>'+(x.explain?'<p>'+esc(x.explain)+'</p>':'')+'</div>';
      document.getElementById("acts").innerHTML='<button class="btn" id="cont">'+(i===list.length-1?"Voir mon score":"Question suivante")+'</button>';
      var c=document.getElementById("cont"); c.focus({preventScroll:true}); c.onclick=function(){i++;show();};
    };});
  }
  show();
}

/* ============ Badge ============ */
function screenBadge(){
  if(!(S.quiz.final&&S.quiz.final.ok)){
    app.innerHTML='<section class="card stack"><span class="eyebrow">Badge Animateur CharabIA</span><h2>Encore quelques étapes</h2><p class="lead">Le badge s’obtient avec '+SEUIL+' % au quiz final.</p><div class="row"><a class="btn" href="'+nextStep().href+'">Continuer le cours</a></div></section>';
    return;
  }
  if(!S.badge){
    app.innerHTML='<section class="card stack"><span class="eyebrow">Badge Animateur CharabIA</span><h2>Vos informations</h2>'+
      '<form class="form" id="f" novalidate><div class="field"><label for="prenom">Prénom</label><input id="prenom" autocomplete="given-name"></div><div class="field"><label for="nom">Nom</label><input id="nom" autocomplete="family-name"></div>'+
      '<div class="field"><label for="email">Adresse e-mail</label><input id="email" type="email" autocomplete="email"></div><div class="field"><label for="occ">Occupation</label><input id="occ"></div>'+
      '<div class="field full"><label for="civ">Civilité</label><select id="civ"><option value="">Choisir</option><option value="M">Monsieur</option><option value="F">Madame</option><option value="X">Aucun</option></select></div>'+
      '<p class="muted field full">Ces informations sont transmises à CharabIA pour le suivi de ses bénévoles.</p>'+
      '<div class="field full"><span class="err" id="err" role="alert"></span><div class="row"><button class="btn" type="submit">Obtenir mon badge</button></div></div></form></section>';
    document.getElementById("f").onsubmit=function(e){e.preventDefault();
      var g=function(x){return document.getElementById(x).value.trim();}, c=g("civ"), p=g("prenom"), n=g("nom"), m=g("email"), o=g("occ"), er=document.getElementById("err");
      if(!p||!n||!m||!o||!c){er.textContent="Remplissez tous les champs.";return;}
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(m)){er.textContent="Vérifiez votre adresse e-mail.";return;}
      S.badge={civ:c,prenom:p,nom:n,email:m,occupation:o,id:newId(),date:new Date().toISOString(),score:S.quiz.final.score}; save(); envoi(S.badge); screenBadge();};
    return;
  }
  var b=S.badge, date=new Date(b.date).toLocaleDateString("fr-FR",{day:"numeric",month:"long",year:"numeric"});
  app.innerHTML='<div class="stack"><section class="attest" aria-label="Badge Animateur CharabIA"><div class="in">'+
    '<div class="top"><span>Badge de formation</span><span>N°<b>'+esc(b.id)+'</b></span></div>'+
    '<div class="logo-xl" translate="no" aria-label="CharabIA"><span>C</span><span class="s6">H</span><span class="s5">A</span><span class="s5">R</span><span class="s5">A</span><span class="s5">B</span><span class="ai">i</span><span class="ac">A</span></div>'+
    '<div class="txt"><span class="lead2">'+({M:"Animateur",F:"Animatrice"}[b.civ]||"Animateur · Animatrice")+'</span><span class="who">'+esc(b.prenom)+' '+esc(b.nom)+'</span><span class="title">a suivi la formation des bénévoles de CharabIA.</span></div>'+
    '<div class="facts"><div class="fact"><span>Quiz final</span><b>'+b.score+' %</b></div><div class="fact"><span>Seuil</span><b>'+SEUIL+' %</b></div><div class="fact"><span>Délivré le</span><b>'+date+'</b></div><div class="fact"><span>Association</span><b>CharabIA</b></div></div>'+
    '<div class="foot"><span>Badge interne de formation des bénévoles.</span><span>charabia-site.vercel.app</span></div></div></section>'+
    '<div class="row noprint" style="margin-top:32px"><button class="btn" id="pdf">Télécharger le badge (PDF)</button></div></div>';
  document.getElementById("pdf").onclick=function(){telechargerBadge(b,date,this);};
}

/* ============ Badge en PDF : dessiné sur un canvas puis mis en page A4 ============ */
function chargerScript(src){return new Promise(function(ok,ko){var x=document.createElement("script");x.src=src;x.onload=ok;x.onerror=ko;document.head.appendChild(x);});}
function chargerImage(src){return new Promise(function(ok,ko){var i=new Image();i.onload=function(){ok(i);};i.onerror=ko;i.src=src;});}
function espace(ctx,t,x,y,sp,align){var w=0,k;for(k=0;k<t.length;k++)w+=ctx.measureText(t[k]).width+(k<t.length-1?sp:0);if(align==="right")x-=w;for(k=0;k<t.length;k++){ctx.fillText(t[k],x,y);x+=ctx.measureText(t[k]).width+sp;}}
function dessinerBadge(b,date){
  var W=3508,H=2480,c=document.createElement("canvas");c.width=W;c.height=H;var ctx=c.getContext("2d");
  var SANS="'Instrument Sans',system-ui,sans-serif", DISP="'Archivo Black',system-ui,sans-serif";
  return Promise.all([document.fonts.load("400 100px 'Archivo Black'"),document.fonts.load("600 100px 'Instrument Sans'"),document.fonts.load("500 100px 'Instrument Sans'"),chargerImage("/assets/attestation-fond.jpg")]).then(function(r){
    var img=r[3],sc=Math.max(W/img.width,H/img.height);
    ctx.fillStyle="#0b1a6e";ctx.fillRect(0,0,W,H);
    ctx.drawImage(img,(W-img.width*sc)/2,(H-img.height*sc)/2,img.width*sc,img.height*sc);
    var g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,"rgba(5,6,12,.34)");g.addColorStop(.44,"rgba(5,6,12,.38)");g.addColorStop(1,"rgba(5,6,12,.8)");ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
    var px=W*.06,top=W*.052,u=W/100,CREME="#F3F0E9";
    ctx.textBaseline="alphabetic";
    ctx.font="600 "+(1.35*u)+"px "+SANS;ctx.fillStyle="rgba(243,240,233,.78)";
    espace(ctx,"BADGE DE FORMATION",px,top+1.35*u,.08*1.35*u);
    ctx.font="400 "+(1.35*u)+"px "+DISP;ctx.fillStyle=CREME;
    espace(ctx,b.id,W-px,top+1.35*u,.06*1.35*u,"right");
    var idw=ctx.measureText(b.id).width+b.id.length*.06*1.35*u;
    ctx.font="600 "+(1.35*u)+"px "+SANS;ctx.fillStyle="rgba(243,240,233,.78)";
    espace(ctx,"N°",W-px-idw-1.1*u,top+1.35*u,.08*1.35*u,"right");
    var fs=13.5*u,base=top+1.35*u+4*u+fs*.78,x=px;
    var lettres=[["C",1,CREME],["H",.6,CREME],["A",.55,CREME],["R",.55,CREME],["A",.55,CREME],["B",.55,CREME],["i",1.06,"#5C86FF"],["A",1,"#5C86FF"]];
    lettres.forEach(function(l){var f=fs*l[1];ctx.font="400 "+f+"px "+DISP;var w=ctx.measureText(l[0]).width;
      ctx.fillStyle="#93A9F7";ctx.fillText(l[0],x+.03*f,base+.04*f);ctx.fillStyle=l[2];ctx.fillText(l[0],x,base);x+=w-.02*f;});
    var bas=H-W*.044;
    ctx.font="400 "+(1.2*u)+"px "+SANS;ctx.fillStyle="rgba(243,240,233,.72)";
    ctx.textAlign="left";ctx.fillText("Badge interne de formation des bénévoles.",px,bas);
    ctx.textAlign="right";ctx.fillText("charabia-site.vercel.app",W-px,bas);ctx.textAlign="left";
    var fy=bas-2.4*u-1.2*u-1.9*u-.3*u-1.15*u-1*u, colw=(W-2*px-3*2*u)/4;
    [["QUIZ FINAL",b.score+" %"],["SEUIL",SEUIL+" %"],["DÉLIVRÉ LE",date],["ASSOCIATION","CharabIA"]].forEach(function(f,k){
      var cx=px+k*(colw+2*u);ctx.fillStyle="rgba(243,240,233,.45)";ctx.fillRect(cx,fy,colw,Math.max(2,u*.08));
      ctx.font="600 "+(1.15*u)+"px "+SANS;ctx.fillStyle="rgba(243,240,233,.72)";espace(ctx,f[0],cx,fy+1*u+1.15*u,.08*1.15*u);
      ctx.font="600 "+(1.9*u)+"px "+SANS;ctx.fillStyle=CREME;ctx.fillText(f[1],cx,fy+1*u+1.15*u+.5*u+1.9*u);});
    var ty=fy-3*u;
    ctx.font="500 "+(2.5*u)+"px "+SANS;ctx.fillStyle=CREME;ctx.fillText("a suivi la formation des bénévoles de CharabIA.",px,ty);
    var nom=b.prenom+" "+b.nom,nf=5*u;ctx.font="600 "+nf+"px "+SANS;while(ctx.measureText(nom).width>W-2*px&&nf>2*u){nf-=.2*u;ctx.font="600 "+nf+"px "+SANS;}
    var ny=ty-2.5*u*1.25-.6*u;ctx.fillText(nom,px,ny);
    ctx.font="400 "+(1.7*u)+"px "+SANS;ctx.fillStyle="rgba(243,240,233,.75)";ctx.fillText({M:"Animateur",F:"Animatrice"}[b.civ]||"Animateur · Animatrice",px,ny-nf*1.02-.4*u);
    return c;
  });
}
function telechargerBadge(b,date,btn){
  var lib=btn.textContent;btn.disabled=true;btn.textContent="Préparation du PDF…";
  var nomFichier="badge-charabia-"+b.id;
  Promise.all([dessinerBadge(b,date),window.jspdf?null:chargerScript("/js/jspdf.umd.min.js")]).then(function(r){
    var c=r[0],pdf=new window.jspdf.jsPDF({orientation:"landscape",unit:"mm",format:"a4"});
    pdf.addImage(c.toDataURL("image/jpeg",.92),"JPEG",0,0,297,210);pdf.save(nomFichier+".pdf");
  }).catch(function(){
    return dessinerBadge(b,date).then(function(c){var a=document.createElement("a");a.download=nomFichier+".png";a.href=c.toDataURL("image/png");a.click();});
  }).then(function(){btn.disabled=false;btn.textContent=lib;},function(){btn.disabled=false;btn.textContent="Réessayer le téléchargement";});
}

function envoi(b){
  if(SHEETS_URL.indexOf("__")===0) return;
  var d={session:b.id,etape:"badge-benevole",prenom:b.prenom,nom:b.nom,civilite:{M:"Monsieur",F:"Madame",X:"Aucun"}[b.civ],email:b.email,occupation:b.occupation,score_finale:b.score,attestation:"oui",numero_attestation:b.id};
  try{fetch(SHEETS_URL,{method:"POST",mode:"no-cors",body:new URLSearchParams(d)}).catch(function(){});}catch(e){}
}

/* ============ Île de navigation : progression et sommaire ============ */
var ile=document.getElementById("ile"), ilePanel=document.getElementById("ile-panel");
function majIle(){
  var tot=STEPS.length, n=STEPS.filter(done).length, pct=Math.round(100*n/tot);
  var h=location.hash.replace(/^#\/?/,"").split("/"), cur=null;
  STEPS.forEach(function(st){if(st.id===h[1])cur=st;});
  var lib=cur?(cur.type==="lecon"?cur.l.titre:cur.q.titre):(h[0]==="badge"?"Badge":"Sommaire");
  ile.querySelector(".ile-lib").textContent=lib;
  ile.querySelector(".ile-pct").textContent=pct+" %";
  ile.style.setProperty("--p",pct);
  var html='<div class="ile-tete"><b>Votre progression</b><span>'+n+' étape'+(n>1?"s":"")+' sur '+tot+'</span></div><div class="ile-barre"><i style="width:'+pct+'%"></i></div>';
  SECTIONS.forEach(function(sec){
    html+='<div class="ile-sec">'+esc(sec.titre)+'</div>';
    sec.lecons.forEach(function(l){
      if(l.bientot) return;
      html+='<a href="#/lecon/'+l.id+'" class="'+(S.vu[l.id]?"fait ":"")+(cur&&cur.id===l.id?"ici":"")+'"><span>'+esc(l.titre)+'</span><em>'+(S.vu[l.id]?"Vue":"")+'</em></a>';
    });
    if(sec.quiz){var r=S.quiz[sec.quiz.id];html+='<a href="#/quiz/'+sec.quiz.id+'" class="'+(r&&r.ok?"fait ":"")+(cur&&cur.id===sec.quiz.id?"ici":"")+'"><span>Quiz</span><em>'+(r?r.score+" %":"")+'</em></a>';}
  });
  var rf=S.quiz.final;
  html+='<div class="ile-sec">Conclusion</div><a href="#/quiz/final" class="'+(rf&&rf.ok?"fait ":"")+(cur&&cur.id==="final"?"ici":"")+'"><span>Quiz final</span><em>'+(rf?rf.score+" %":"")+'</em></a><a href="#/badge" class="'+(S.badge?"fait":"")+'"><span>Badge Animateur CharabIA</span><em>'+(S.badge?"Obtenu":"")+'</em></a><a href="#/" class="ile-som">Retour au sommaire</a>';
  ilePanel.innerHTML=html;
}
function ouvrirIle(o){ile.setAttribute("aria-expanded",o?"true":"false");ilePanel.hidden=!o;document.body.classList.toggle("ile-ouverte",o);if(o){var a=ilePanel.querySelector(".ici");if(a)a.scrollIntoView({block:"center"});}}
ile.addEventListener("click",function(){ouvrirIle(ile.getAttribute("aria-expanded")!=="true");});
document.addEventListener("click",function(e){if(ile.getAttribute("aria-expanded")==="true"&&!ile.contains(e.target)&&!ilePanel.contains(e.target))ouvrirIle(false);});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&ile.getAttribute("aria-expanded")==="true"){ouvrirIle(false);ile.focus();}});
ilePanel.addEventListener("click",function(e){if(e.target.closest("a"))ouvrirIle(false);});

/* ============ Navigation ============ */
function route(){
  top();
  var h=location.hash.replace(/^#\/?/,"").split("/");
  if(h[0]==="lecon") screenLecon(h[1]);
  else if(h[0]==="quiz") screenQuiz(h[1]);
  else if(h[0]==="badge") screenBadge();
  else screenHome();
  majIle(); ouvrirIle(false);
  var ileB=document.getElementById("ile"); if(ileB) ileB.hidden=!(h[0]==="lecon"||h[0]==="quiz"||h[0]==="badge");
  var first=app.firstElementChild; if(first&&first.classList.contains("stack")) first=first.firstElementChild;
  document.querySelector(".nav-bar").classList.toggle("solid",!(first&&first.classList.contains("dark")));
  app.querySelectorAll(".dark").forEach(function(d){if(!d.querySelector(".sg")) d.insertAdjacentHTML("afterbegin",'<shader-gradient class="sg" aria-hidden="true"></shader-gradient>');});
}
app.addEventListener("click",function(e){
  var p=e.target.closest&&e.target.closest(".poster"); if(!p) return;
  if(p.classList.contains("loading")) return;
  var id=p.getAttribute("data-v"); p.classList.add("loading");
  var ifr=document.createElement("iframe");
  ifr.src="https://www.youtube.com/embed/"+id+"?autoplay=1&rel=0&playsinline=1";
  ifr.title="Vidéo 3Blue1Brown"; ifr.allow="autoplay; encrypted-media; picture-in-picture; fullscreen"; ifr.allowFullscreen=true; ifr.referrerPolicy="strict-origin-when-cross-origin";
  ifr.onload=function(){p.classList.add("ready");};
  p.appendChild(ifr);
});
var chauffe=false;
app.addEventListener("pointerover",function(e){
  if(chauffe||!(e.target.closest&&e.target.closest(".poster"))) return; chauffe=true;
  ["https://www.youtube.com","https://www.google.com","https://i.ytimg.com","https://googlevideo.com","https://static.doubleclick.net"].forEach(function(h){var l=document.createElement("link");l.rel="preconnect";l.href=h;l.crossOrigin="";document.head.appendChild(l);});
});
window.addEventListener("hashchange",route);
route();
})();
