#!/bin/bash

echo "Démarrage des services Big Data..."

# Démarrer les services Docker
docker-compose -f docker/docker-compose.yml up -d

# Attendre que les services soient prêts
echo "Attente du démarrage de HDFS..."
sleep 30

# Vérifier l'état des services
echo "Vérification des services:"
docker ps

# Créer les dossiers HDFS
docker exec namenode hdfs dfs -mkdir -p /user/root
docker exec namenode hdfs dfs -chown -R root:root /user/root

echo "Services démarrés avec succès!"
echo "HDFS UI: http://localhost:9870"
echo "Spark UI: http://localhost:8080"
echo "Grafana: http://localhost:3000"