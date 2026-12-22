/**
 * CharabIA · Parcours « Socle commun de l'IA »
 * Script relié au Google Sheet qui reçoit les résultats du parcours.
 *
 * doPost : le parcours envoie une ligne à chaque étape (positionnement, module, finale, interruption).
 *          La formation des bénévoles envoie une ligne « badge-benevole » quand un badge est délivré.
 * doGet  : l'espace CharabIA lit toutes les lignes, seulement avec la bonne clé d'accès.
 * purger : supprime les lignes de plus de 12 mois (sauf les attestations délivrées).
 *
 * Clé d'accès à l'espace résultats : propriété du script CLE_ADMIN si elle existe, sinon CLE_PAR_DEFAUT ci-dessous.
 */

var ID_TABLEUR = '15lUVAxV9l6UWy927OKfd783hkatHFfd4j4nlke8novY';
var FEUILLE = 'Résultats';
var COLONNES = ['date', 'session', 'prenom', 'nom', 'organisation', 'code', 'etape', 'module', 'score', 'niveau',
  'competences', 'score_finale', 'score_total', 'pourcentage', 'attestation', 'numero_attestation', 'niveaux',
  'sorties', 'sorties_total', 'civilite', 'email', 'occupation'];
var CONSERVATION_JOURS = 365;
var CLE_PAR_DEFAUT = 'À_REMPLACER_PAR_UNE_CLÉ_SECRÈTE';

function feuille_() {
  var ss = SpreadsheetApp.openById(ID_TABLEUR);
  var sh = ss.getSheetByName(FEUILLE) || ss.insertSheet(FEUILLE);
  if (sh.getLastRow() === 0) {
    sh.appendRow(COLONNES);
    sh.setFrozenRows(1);
  }
  return sh;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function nettoie_(v) {
  v = String(v == null ? '' : v).slice(0, 2000);
  // Empêche qu'une valeur saisie soit interprétée comme une formule par le tableur.
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (!p.session || !p.etape) return json_({ ok: false });
  var verrou = LockService.getScriptLock();
  verrou.waitLock(10000);
  try {
    var ligne = COLONNES.map(function (c) { return c === 'date' ? new Date() : nettoie_(p[c]); });
    feuille_().appendRow(ligne);
  } finally {
    verrou.releaseLock();
  }
  return json_({ ok: true });
}

function doGet(e) {
  var cle = PropertiesService.getScriptProperties().getProperty('CLE_ADMIN') || CLE_PAR_DEFAUT;
  var donnee = (e && e.parameter && e.parameter.key) || '';
  if (!cle || donnee !== cle) {
    Utilities.sleep(800); // ralentit les essais de clé au hasard
    return json_({ ok: false });
  }
  var valeurs = feuille_().getDataRange().getValues();
  var entete = valeurs.shift();
  var lignes = valeurs.map(function (r) {
    var o = {};
    entete.forEach(function (c, i) { o[c] = r[i] instanceof Date ? r[i].toISOString() : r[i]; });
    return o;
  }).reverse();
  return json_({ ok: true, rows: lignes });
}

/** À lancer une fois à la main pour créer un déclencheur mensuel de purge. */
function installerPurgeMensuelle() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'purger') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('purger').timeBased().onMonthDay(1).atHour(3).create();
}

/** Supprime les lignes de plus de 12 mois. Les attestations délivrées restent, pour pouvoir les vérifier. */
function purger() {
  var sh = feuille_();
  var valeurs = sh.getDataRange().getValues();
  var entete = valeurs[0];
  var iDate = entete.indexOf('date'), iAtt = entete.indexOf('attestation');
  var limite = new Date(Date.now() - CONSERVATION_JOURS * 24 * 3600 * 1000);
  for (var r = valeurs.length - 1; r >= 1; r--) {
    var d = valeurs[r][iDate];
    if (d instanceof Date && d < limite && valeurs[r][iAtt] !== 'oui') sh.deleteRow(r + 1);
  }
}
