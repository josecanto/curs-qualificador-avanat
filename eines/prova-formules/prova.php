<?php
// Banc de proves de les fórmules del taller amb el motor real de Moodle.
// Reprodueix el camí de grade/edit/tree/calculation.php (unlocalize) i de
// grade_item::use_formula (IDs -> variables, nota buida = 0).
//
// Ús:
//   curl -sSLO https://raw.githubusercontent.com/moodle/moodle/MOODLE_405_STABLE/lib/evalmath/evalmath.class.php
//   php eines/prova-formules/prova.php evalmath.class.php eines/prova-formules/formules.json
//
// Supòsit: interfície en valencià amb coma decimal i ';' com a separador de llista.
define('MOODLE_INTERNAL', 1);
function get_string($id, $c = '', $a = null) { return "[$id]"; }
require $argv[1]; // evalmath.class.php real de Moodle

$DECSEP = ','; $LISTSEP = ';'; // supòsit per al valencià (coma decimal)
function unlocalize($f) { global $DECSEP, $LISTSEP;
  $f = str_replace($DECSEP, '$', $f); $f = str_replace($LISTSEP, ',', $f); return str_replace('$', '.', $f); }

function calcula($formula, $notes) {
  $f = unlocalize($formula);
  if (strpos($f, '=') !== 0) return 'ERROR: falta =';
  $params = []; $i = 0;
  $f = preg_replace_callback('/\[\[([^\]]+)\]\]/', function($m) use (&$params, &$i, $notes) {
      static $map = []; if (!isset($map[$m[1]])) { $map[$m[1]] = 'gi' . (++$i); }
      $v = $notes[$m[1]] ?? null; $params[$map[$m[1]]] = is_null($v) ? 0 : (float)$v; // null -> 0
      return $map[$m[1]]; }, $f);
  $em = new EvalMath(); $em->suppress_errors = true;
  $nfx = $em->nfx(substr($f, 1));
  if ($nfx === false) return 'ERROR: ' . $em->last_error;
  $em->v = $params; $r = $em->pfx($nfx);
  return $r === false ? 'ERROR: ' . $em->last_error : round($r, 4);
}

$casos = json_decode(file_get_contents($argv[2]), true);
$ok = 0; $ko = 0;
foreach ($casos as $c) {
  foreach ($c['proves'] as $p) {
    $r = calcula($c['f'], $p['notes']);
    $bo = is_numeric($r) && abs($r - $p['esperat']) < 0.001;
    $bo ? $ok++ : $ko++;
    printf("%s %-28s %-40s → %s (esperat %s)\n", $bo ? '✓' : '✗', $c['nom'], json_encode($p['notes']), $r, $p['esperat']);
  }
}
echo "\nCorrectes: $ok · Errors: $ko\n";
