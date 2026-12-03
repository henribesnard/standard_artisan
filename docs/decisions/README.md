# Décisions d'architecture (ADR)

Un ADR par décision structurante, numéroté dans l'ordre : `ADR-0001-stack.md`, `ADR-0002-stt.md`… La liste des ADR prévus est dans [PROCESSUS.md](../PROCESSUS.md#décisions-darchitecture-adr).

Un ADR accepté ne se modifie pas : on en écrit un nouveau qui le remplace (statut « Remplacé par ADR-XXXX »).

## Modèle

```markdown
# ADR-XXXX — Titre

- **Statut :** Proposé | Accepté | Remplacé par ADR-YYYY
- **Date :** AAAA-MM-JJ
- **Session :** PX-YY

## Contexte
Le problème, les contraintes (étude, invariants, coûts, délais).

## Options étudiées
| Option | Pour | Contre | Coût |

## Décision
Ce qui est retenu, en une phrase, puis les détails.

## Conséquences
Ce que cela implique, le plan B, et le signal qui ferait revoir la décision.

## Preuves
Liens vers mesures, rapports, sources consultées (avec date).
```
