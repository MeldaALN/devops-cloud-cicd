# DevOps Cloud CI/CD

Projet DevOps permettant de conteneuriser une application FastAPI, d’automatiser les vérifications avec GitHub Actions et de déployer l’application sur une instance AWS EC2.

## Objectifs du projet

Ce projet a été réalisé afin de mettre en pratique plusieurs compétences DevOps et Cloud :

* Développer une API avec FastAPI
* Conteneuriser une application avec Docker
* Automatiser les tests et la construction de l’image Docker
* Mettre en place une pipeline CI/CD avec GitHub Actions
* Déployer une application sur AWS EC2
* Gérer le déploiement distant avec SSH

## Technologies utilisées

* Python
* FastAPI
* Uvicorn
* Docker
* GitHub Actions
* AWS EC2
* Ubuntu
* SSH
* Git et GitHub

## Architecture du projet

```text
devops-cloud-cicd/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── app/
│   └── main.py
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

L’arborescence peut légèrement varier selon l’organisation actuelle du dépôt.

## Fonctionnement de l’application

L’application expose une API développée avec FastAPI.

Une route principale permet de vérifier que l’application fonctionne correctement.

Exemple :

```http
GET /
```

Réponse possible :

```json
{
  "message": "Hello from FastAPI"
}
```

La documentation interactive générée automatiquement par FastAPI est disponible sur :

```text
http://<adresse-ip>:8000/docs
```

La documentation alternative est disponible sur :

```text
http://<adresse-ip>:8000/redoc
```

## Installation locale

### 1. Cloner le dépôt

```bash
git clone https://github.com/<username>/devops-cloud-cicd.git
cd devops-cloud-cicd
```

### 2. Créer un environnement virtuel

Sous Linux ou macOS :

```bash
python3 -m venv venv
source venv/bin/activate
```

Sous Windows :

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Lancer l’application

Si le fichier principal se trouve dans `app/main.py` :

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Si le fichier principal se trouve directement à la racine :

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

L’application est ensuite accessible sur :

```text
http://localhost:8000
```

## Exécution avec Docker

### Construire l’image Docker

```bash
docker build -t devops-cloud-cicd .
```

### Lancer le conteneur

```bash
docker run -d \
  --name devops-cloud-cicd \
  -p 8000:8000 \
  devops-cloud-cicd
```

L’application est accessible sur :

```text
http://localhost:8000
```

### Afficher les logs

```bash
docker logs devops-cloud-cicd
```

### Arrêter le conteneur

```bash
docker stop devops-cloud-cicd
```

### Supprimer le conteneur

```bash
docker rm devops-cloud-cicd
```

## Pipeline CI/CD

La pipeline GitHub Actions est déclenchée automatiquement lors d’un push sur la branche principale.

Elle peut réaliser les étapes suivantes :

1. Récupération du code source
2. Installation de Python
3. Installation des dépendances
4. Exécution des tests ou vérifications
5. Construction de l’image Docker
6. Connexion à l’instance EC2 avec SSH
7. Récupération de la dernière version du projet
8. Reconstruction et redémarrage du conteneur Docker

Le workflow se trouve généralement dans :

```text
.github/workflows/ci-cd.yml
```

## Déploiement sur AWS EC2

### Prérequis

Une instance EC2 Ubuntu doit être créée sur AWS.

Le groupe de sécurité de l’instance doit autoriser au minimum :

| Port | Protocole | Utilisation                   |
| ---- | --------- | ----------------------------- |
| 22   | TCP       | Connexion SSH                 |
| 8000 | TCP       | Accès à l’application FastAPI |
| 80   | TCP       | Accès HTTP éventuel           |

Il est recommandé de limiter l’accès SSH à votre propre adresse IP.

### Connexion à l’instance

```bash
chmod 400 votre-cle.pem
```

```bash
ssh -i votre-cle.pem ubuntu@<adresse-ip-publique>
```

### Installation de Docker

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl enable docker
sudo systemctl start docker
```

Ajouter l’utilisateur Ubuntu au groupe Docker :

```bash
sudo usermod -aG docker ubuntu
```

Il peut être nécessaire de se déconnecter puis de se reconnecter pour que la modification soit prise en compte.

### Cloner le projet sur EC2

```bash
git clone https://github.com/<username>/devops-cloud-cicd.git
cd devops-cloud-cicd
```

### Construire et lancer le conteneur

```bash
docker build -t devops-cloud-cicd .
```

```bash
docker run -d \
  --name devops-cloud-cicd \
  --restart unless-stopped \
  -p 8000:8000 \
  devops-cloud-cicd
```

L’application est alors accessible à l’adresse :

```text
http://<adresse-ip-publique-ec2>:8000
```

## Secrets GitHub Actions

Pour permettre à GitHub Actions de se connecter à l’instance EC2, plusieurs secrets peuvent être ajoutés dans les paramètres du dépôt.

Chemin :

```text
Settings > Secrets and variables > Actions
```

Exemples de secrets :

| Secret        | Description                                  |
| ------------- | -------------------------------------------- |
| `EC2_HOST`    | Adresse IP publique ou DNS de l’instance EC2 |
| `EC2_USER`    | Utilisateur SSH, généralement `ubuntu`       |
| `EC2_SSH_KEY` | Contenu de la clé privée SSH                 |
| `EC2_PORT`    | Port SSH, généralement `22`                  |

La clé privée ne doit jamais être ajoutée directement dans le dépôt GitHub.

## Exemple de déploiement distant

Une étape de la pipeline peut se connecter au serveur EC2 et exécuter des commandes similaires :

```bash
cd devops-cloud-cicd
git pull origin main

docker stop devops-cloud-cicd || true
docker rm devops-cloud-cicd || true

docker build -t devops-cloud-cicd .

docker run -d \
  --name devops-cloud-cicd \
  --restart unless-stopped \
  -p 8000:8000 \
  devops-cloud-cicd
```

## Vérification du déploiement

Pour vérifier que le conteneur fonctionne sur EC2 :

```bash
docker ps
```

Pour consulter les logs :

```bash
docker logs devops-cloud-cicd
```

Pour tester l’API depuis le serveur :

```bash
curl http://localhost:8000
```

## Sécurité

Quelques bonnes pratiques appliquées ou recommandées :

* Ne jamais publier la clé privée SSH
* Utiliser les secrets GitHub Actions
* Limiter le port SSH à une adresse IP connue
* Ne pas stocker d’informations sensibles dans le code
* Utiliser un utilisateur non-root lorsque cela est possible
* Mettre régulièrement à jour les dépendances et l’instance EC2
* Utiliser HTTPS pour une mise en production réelle

## Améliorations possibles

Le projet peut être enrichi avec :

* Des tests automatisés avec Pytest
* Un reverse proxy Nginx
* Un certificat HTTPS avec Let’s Encrypt
* Docker Compose
* Une publication de l’image sur Docker Hub ou Amazon ECR
* Un déploiement sans interruption
* Une infrastructure automatisée avec Terraform
* Une supervision avec Prometheus et Grafana
* Une centralisation des logs
* Un déploiement sur ECS ou Kubernetes

## Compétences développées

Ce projet m’a permis de développer des compétences en :

* Conteneurisation d’applications
* Administration d’un serveur Linux
* Utilisation d’AWS EC2
* Création de pipelines CI/CD
* Automatisation de déploiements
* Gestion des secrets
* Déploiement d’une API dans le Cloud
* Utilisation de GitHub Actions
* Diagnostic avec les logs Docker
