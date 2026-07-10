Pour faire fonctionner un Scanner Inspect sur Hawk : 
- le nom du/des transcripts à utiliser DOIT être un identifiant d'eval-set valide (moins de 85 chars, alphanumérique et tirets)
- si custom scanner, il DOIT se trouver dans un fork de https://github.com/METR/inspect-agents
	. Si le scanner est placé avec les autres (https://github.com/METR/inspect-agents/tree/main/packages/scanners/src/metr_scanners), le fichier hawk_scanner.yaml est un modèle valide
	. il suffit de changer les valeurs des champs scanners.package, scanner.item.name et transcripts.sources.eval_set_id   
	. et renseigner le bon modèle à utiliser
- lancer hawk scan run hawk_scanner.yaml
- lancer scout view pour accéder à l'interface

NOTE : 
Avant de tester sous Hawk, j'ai manipulé des Scanner avec Inspect seul.
Les résultats sont dans inspect_without_hawk
Il y a 3 méthodes pour utiliser les Scanners quand on ne passe pas par Hawk :
- faire un yaml comme pour hawk. Le yaml a été testé et fonctionne en faisant scout scan misconfig_scanner.yaml
- utiliser le fichier python scanners_hub.py
	. Avantage : on peut programmer plusieurs scanners, comme un eval-set
	. Inconvénient : le format change régulièrement. J'en avais un qui marchait puis j'ai dû le modifier entièrement et je ne suis pas sûr qu'il marche à nouveau
- Avant on pouvait executer le Scanner directement (scout scan misconfiguration_scanner.py, ce qui marchait pour moi), mais au moment de rédiger ce document, cette méthode est déconseillée dans la doc de Scout.
