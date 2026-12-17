# Ash 2.0 — projet Android (APK Debug)

Ce dépôt contient l'application HTML, son pont Android, le moteur local llama.cpp/JNI et les ressources de préparation du corpus.

## Ce que construit le workflow

- Une APK Android Debug `arm64-v8a` via Capacitor 6.
- Le moteur de génération local `llama.cpp` compilé en natif.
- L'import du modèle GGUF depuis le sélecteur de fichiers Android vers le stockage privé de l'application.
- L'export du modèle déjà importé.
- L'extraction de texte PDF et les fonctions locales déjà prévues dans l'interface.

Le workflow utilise Java 17, Android SDK 34, NDK 26.1.10909125, CMake 3.22.1 et la révision llama.cpp `eaea3253244dc4bbe07f6cd81325847ccc6cf93e` (référence b5214 utilisée pour la compatibilité Qwen3).

## Fichier GGUF existant — ne pas retélécharger

**Ne place pas `Qwen3-0.6B-Q4_K_M.gguf` dans GitHub et ne l'ajoute pas à l'archive.** Le workflow ne l'embarque pas dans l'APK et ne le télécharge pas pendant la compilation.

Après installation de l'APK : ouvre les réglages du modèle local, choisis **Importer un modèle**, puis sélectionne le fichier GGUF déjà présent sur le téléphone. L'application en fait une copie dans son espace privé. Le bouton de téléchargement intégré reste facultatif ; tu n'en as pas besoin si l'import du fichier existant fonctionne.

L'import vérifie l'en-tête GGUF et la taille minimale, puis accepte le modèle importé sans effacer l'ancien avant que la copie soit terminée.

## Construire depuis GitHub (téléphone)

1. Décompresse cette archive.
2. Dans ton dépôt GitHub, place **le contenu** du dossier `Ash2_GitHub_Starter` à la racine du dépôt. Il faut conserver le dossier caché `.github`.
3. Vérifie que `MedDeck_Ash_Calendar_Ash2_ConversationFirst.html` est bien à la racine.
4. Ouvre l'onglet **Actions**.
5. Lance **Build MedDeck APK Debug (sans signature Release)** avec **Run workflow**.
6. Attends que toutes les étapes passent au vert.
7. Télécharge l'artefact `MedDeck-apk-debug`, décompresse-le et installe `app-debug.apk`.

Si le workflow échoue, ouvre l'étape rouge et récupère le journal complet : l'archive seule ne permet pas de deviner l'erreur exacte.

## Entraînement LoRA (séparé de la construction APK)

Le dossier `training/` contient le corpus v2, son validateur et le notebook Colab corrigé. Le validateur contrôle la structure JSONL ; il ne certifie pas l'exactitude factuelle du corpus.

Le notebook prépare un adaptateur PEFT LoRA à partir des poids Transformers téléchargés dans Colab. **Cet adaptateur n'est pas encore chargé par le moteur JNI de cette APK.** L'APK construite ici utilise donc le GGUF de base que tu importes. Ne confonds pas la réussite du build APK avec la fin de l'intégration LoRA.

## Contrôles effectués sur les fichiers

L'archive a été contrôlée pour sa structure ZIP, le YAML du workflow, la syntaxe Bash des étapes, la structure du notebook et la validité structurelle du corpus. Ces contrôles statiques ne remplacent pas une exécution GitHub Actions, une compilation Android réelle, ni un essai sur le téléphone.

L'APK finale n'est donc considérée comme validée qu'après un workflow réussi et un test réel sur Android. Cette archive produit une APK Debug, pas une version Release signée pour distribution.
