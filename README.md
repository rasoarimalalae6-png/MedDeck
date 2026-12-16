# Ash 2.0 — Conversation First

Cette itération conserve le moteur natif Qwen3/llama.cpp, le streaming, la mémoire locale, le RAG, les actions MedDeck et la bulle Android. Elle change surtout la hiérarchie comportementale : Ash privilégie désormais la conversation naturelle.

## Changements

- Personnalité système réécrite : compagnon de discussion et coach bienveillant avant tout.
- Pas de ton robotique, de listes automatiques ni de redirection systématique vers les études ou MedDeck.
- RAG désactivé pour les échanges ordinaires : les documents ne sont recherchés que si le message fait explicitement référence à un cours, PDF, document, chapitre ou notes.
- Historique transmis sous forme de vrais tours de dialogue utilisateur / Ash, et non comme un seul bloc utilisateur. Jusqu’à 10 messages récents, sous réserve de la fenêtre de contexte.
- Souvenirs locaux fournis comme contexte facultatif, uniquement lorsqu'ils sont pertinents.
- Les actions MedDeck restent déclenchées uniquement par une demande explicite et conservent leur confirmation.

## Fichiers

- `MedDeck_Ash_Calendar_Ash2_ConversationFirst.html`
- `build_release_ash2_conversation_first.yml`
- `ash2_native_sources_conversation_first.zip`

## Installation

Comme auparavant : placer le HTML à la racine du dépôt, utiliser le workflow dans `.github/workflows/`, conserver les secrets de signature existants, puis lancer `workflow_dispatch`. Le modèle GGUF reste téléchargé séparément dans l'application.

## Vérifications

Cette itération nécessite encore un build Gradle/NDK réel et un test sur l'appareil. Le comportement conversationnel doit être évalué avec des échanges réels ; Qwen3 0.6B reste un modèle compact et ne peut pas égaler un grand modèle hébergé.
