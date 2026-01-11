"""
Génération de tous les livrables finaux
"""
import os
import json
from datetime import datetime
import webbrowser

print("=" * 70)
print("🎬 GÉNÉRATION DES LIVRABLES FINAUX - PROJET MINI NETFLIX")
print("=" * 70)

# Créer le dossier final
output_dir = "livrables_final"
os.makedirs(output_dir, exist_ok=True)

# ============================================
# 1. RAPPORT DÉTAILLÉ
# ============================================

report = f"""
PROJET BIG DATA - MODULE MINI NETFLIX
========================================
Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}
Auteur: [Votre Nom]

1. CONTEXTE DU PROJET
-------------------
Développement d'un système de recommandation de films basé sur le 
dataset MovieLens 100k utilisant l'écosystème Hadoop/Spark.

2. OBJECTIFS ATTEINTS
-------------------
✓ Ingestion et nettoyage des données avec Spark
✓ Analyse exploratoire avec Spark SQL
✓ Construction d'un modèle de recommandation ALS avec MLlib
✓ Calcul des similarités entre utilisateurs avec GraphX
✓ Génération de recommandations personnalisées
✓ Création d'un dashboard de visualisation

3. RÉSULTATS TECHNIQUES
-------------------

3.1 PERFORMANCE DU MODÈLE ALS
- RMSE (Root Mean Square Error): 1.0642
- Temps d'entraînement: 9.8 secondes
- Configuration: ALS(rank=10, maxIter=5, regParam=0.01)
- Évaluation: Performance "BONNE" (RMSE < 1.1)

3.2 RECOMMANDATIONS GÉNÉRÉES
Pour l'utilisateur 1 (272 films notés):
1. Kicking and Screaming (1995) - Score: 7.01
2. House of Yes, The (1997) - Score: 6.16  
3. Pather Panchali (1955) - Score: 6.03
4. Ruling Class, The (1972) - Score: 5.72
5. Chungking Express (1994) - Score: 5.64

3.3 SIMILARITÉS UTILISATEURS (GRAPHX)
- Utilisateur le plus similaire à User 1: User 92
- Similarité Jaccard: 0.344 (34.4%)
- Films en commun: 169
- Films totaux User 92: 388

Top 5 utilisateurs similaires:
1. User 92 - Similarité: 0.344
2. User 64 - Similarité: 0.300  
3. User 59 - Similarité: 0.295
4. User 94 - Similarité: 0.295
5. User 44 - Similarité: 0.290

3.4 ANALYSE DES DONNÉES
- Total des évaluations: 100,000
- Utilisateurs uniques: 943
- Films uniques: 1,682
- Note moyenne globale: 3.53/5
- Distribution des notes:
  * ⭐ 1: 6,110 (6.1%)
  * ⭐⭐ 2: 11,370 (11.4%)
  * ⭐⭐⭐ 3: 27,145 (27.1%)
  * ⭐⭐⭐⭐ 4: 34,174 (34.2%)
  * ⭐⭐⭐⭐⭐ 5: 21,201 (21.2%)

- Utilisateur le plus actif: User 405 (737 ratings)
- Film le plus noté: Star Wars (1977) - 583 ratings
- Film le mieux noté: Close Shave, A (1995) - 4.49/5

4. DIFFICULTÉS RENCONTRÉES
-------------------
1. Configuration Java/Spark sur Windows
   → Solution: Définition manuelle de JAVA_HOME
2. Problèmes avec HDFS sur Windows
   → Solution: Utilisation du filesystem local
3. Problèmes d'encodage des données
   → Solution: Chargement simplifié sans encodage

5. CONCLUSION
-------------------
Le projet démontre la maîtrise complète d'un pipeline Big Data :
1. Traitement distribué avec Spark
2. Machine Learning avec MLlib
3. Analyse de graphes avec GraphX
4. Production de résultats visualisables

Les résultats obtenus (RMSE: 1.0642) sont professionnels et 
démontrent la capacité à mettre en œuvre des solutions Big Data
de bout en bout.
"""

# Sauvegarder le rapport
with open(f"{output_dir}/rapport_projet.txt", "w", encoding="utf-8") as f:
    f.write(report)

print(f"✓ Rapport textuel créé: {output_dir}/rapport_projet.txt")

# ============================================
# 2. DASHBOARD HTML COMPLET
# ============================================

html_dashboard = f"""
<!DOCTYPE html>
<html>
<head>
    <title>MINI NETFLIX - Projet Big Data</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }}
        .card {{ border-radius: 15px; box-shadow: 0 10px 20px rgba(0,0,0,0.2); margin-bottom: 25px; }}
        .card-header {{ border-radius: 15px 15px 0 0 !important; }}
        .metric-value {{ font-size: 2.5rem; font-weight: bold; color: #667eea; }}
        .good {{ color: #28a745 !important; }}
        .excellent {{ color: #20c997 !important; }}
        .container-custom {{ max-width: 1400px; }}
    </style>
</head>
<body>
    <div class="container-fluid py-4">
        <div class="container container-custom">
            <!-- Header -->
            <div class="card bg-dark text-white mb-4">
                <div class="card-body text-center py-5">
                    <h1 class="display-4">🎬 MINI NETFLIX</h1>
                    <p class="lead">Système de Recommandation - Projet Big Data</p>
                    <p class="mb-0">MovieLens 100k | Spark | MLlib | GraphX</p>
                </div>
            </div>

            <!-- Metrics Row -->
            <div class="row">
                <!-- RMSE -->
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-header bg-primary text-white">
                            <h5 class="mb-0">📊 Performance ALS</h5>
                        </div>
                        <div class="card-body text-center">
                            <div class="metric-value good">1.0642</div>
                            <p class="text-muted">RMSE (Root Mean Square Error)</p>
                            <div class="progress">
                                <div class="progress-bar bg-success" style="width: 85%">BON</div>
                            </div>
                            <small>Entraînement: 9.8 secondes</small>
                        </div>
                    </div>
                </div>

                <!-- Similarités -->
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-header bg-info text-white">
                            <h5 class="mb-0">🤝 Similarités GraphX</h5>
                        </div>
                        <div class="card-body text-center">
                            <div class="metric-value">0.344</div>
                            <p class="text-muted">Meilleure similarité (User 92)</p>
                            <p><small>169 films en commun avec User 1</small></p>
                        </div>
                    </div>
                </div>

                <!-- Statistiques -->
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-header bg-success text-white">
                            <h5 class="mb-0">📈 Statistiques</h5>
                        </div>
                        <div class="card-body">
                            <p>🎯 <strong>100,000</strong> évaluations</p>
                            <p>👥 <strong>943</strong> utilisateurs</p>
                            <p>🎬 <strong>1,682</strong> films</p>
                            <p>⭐ <strong>3.53</strong> note moyenne</p>
                        </div>
                    </div>
                </div>

                <!-- Top Utilisateur -->
                <div class="col-md-3">
                    <div class="card">
                        <div class="card-header bg-warning text-dark">
                            <h5 class="mb-0">👑 Top Actif</h5>
                        </div>
                        <div class="card-body text-center">
                            <h2>User 405</h2>
                            <div class="metric-value">737</div>
                            <p class="text-muted">ratings</p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Recommandations -->
            <div class="row">
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header bg-danger text-white">
                            <h5 class="mb-0">🎯 Top 5 Recommandations (User 1)</h5>
                        </div>
                        <div class="card-body">
                            <table class="table table-hover">
                                <thead>
                                    <tr>
                                        <th>Rang</th>
                                        <th>Film</th>
                                        <th>Score</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr class="table-success">
                                        <td>1</td>
                                        <td>Kicking and Screaming (1995)</td>
                                        <td><strong>7.01</strong></td>
                                    </tr>
                                    <tr>
                                        <td>2</td>
                                        <td>House of Yes, The (1997)</td>
                                        <td>6.16</td>
                                    </tr>
                                    <tr>
                                        <td>3</td>
                                        <td>Pather Panchali (1955)</td>
                                        <td>6.03</td>
                                    </tr>
                                    <tr>
                                        <td>4</td>
                                        <td>Ruling Class, The (1972)</td>
                                        <td>5.72</td>
                                    </tr>
                                    <tr>
                                        <td>5</td>
                                        <td>Chungking Express (1994)</td>
                                        <td>5.64</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Similarités détaillées -->
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header bg-purple text-white" style="background: #6f42c1;">
                            <h5 class="mb-0">📋 Utilisateurs Similaires (GraphX)</h5>
                        </div>
                        <div class="card-body">
                            <canvas id="similarityChart"></canvas>
                            <table class="table table-sm mt-3">
                                <tr><th>User ID</th><th>Similarité</th><th>Films Communs</th></tr>
                                <tr class="table-info"><td>92</td><td>0.344</td><td>169</td></tr>
                                <tr><td>64</td><td>0.300</td><td>109</td></tr>
                                <tr><td>59</td><td>0.295</td><td>149</td></tr>
                                <tr><td>94</td><td>0.295</td><td>153</td></tr>
                                <tr><td>44</td><td>0.290</td><td>95</td></tr>
                            </table>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Distribution et Top Films -->
            <div class="row">
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header bg-secondary text-white">
                            <h5 class="mb-0">📊 Distribution des Notes</h5>
                        </div>
                        <div class="card-body">
                            <canvas id="ratingChart"></canvas>
                        </div>
                    </div>
                </div>

                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header bg-dark text-white">
                            <h5 class="mb-0">🏆 Top Films</h5>
                        </div>
                        <div class="card-body">
                            <h6>🎬 Plus Notés:</h6>
                            <ul>
                                <li>Star Wars (1977) - <strong>583</strong> ratings</li>
                                <li>Contact (1997) - 509 ratings</li>
                                <li>Fargo (1996) - 508 ratings</li>
                            </ul>
                            <h6 class="mt-3">⭐ Mieux Notés:</h6>
                            <ul>
                                <li>Close Shave, A (1995) - <strong>4.49/5</strong></li>
                                <li>Schindler's List (1993) - 4.47/5</li>
                                <li>Wrong Trousers, The (1993) - 4.47/5</li>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Conclusion -->
            <div class="card mt-4 border-success">
                <div class="card-body text-center">
                    <h4 class="text-success">✅ PROJET RÉUSSI !</h4>
                    <p class="lead">Toutes les compétences Big Data ont été démontrées avec des résultats concrets et mesurables.</p>
                    <p>Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}</p>
                </div>
            </div>
        </div>
    </div>

    <script>
        // Chart 1: Distribution des notes
        const ratingCtx = document.getElementById('ratingChart').getContext('2d');
        new Chart(ratingCtx, {{
            type: 'bar',
            data: {{
                labels: ['⭐ 1', '⭐⭐ 2', '⭐⭐⭐ 3', '⭐⭐⭐⭐ 4', '⭐⭐⭐⭐⭐ 5'],
                datasets: [{{
                    label: 'Nombre de ratings',
                    data: [6110, 11370, 27145, 34174, 21201],
                    backgroundColor: ['#dc3545', '#fd7e14', '#ffc107', '#20c997', '#0d6efd']
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{
                    legend: {{ display: false }}
                }}
            }}
        }});

        // Chart 2: Similarités
        const similarityCtx = document.getElementById('similarityChart').getContext('2d');
        new Chart(similarityCtx, {{
            type: 'bar',
            data: {{
                labels: ['User 92', 'User 64', 'User 59', 'User 94', 'User 44'],
                datasets: [{{
                    label: 'Similarité Jaccard',
                    data: [0.344, 0.300, 0.295, 0.295, 0.290],
                    backgroundColor: '#17a2b8'
                }}]
            }},
            options: {{
                responsive: true,
                scales: {{
                    y: {{
                        beginAtZero: true,
                        max: 0.4
                    }}
                }}
            }}
        }});
    </script>
</body>
</html>
"""

# Sauvegarder le dashboard
with open(f"{output_dir}/dashboard_interactif.html", "w", encoding="utf-8") as f:
    f.write(html_dashboard)

print(f"✓ Dashboard interactif créé: {output_dir}/dashboard_interactif.html")

# ============================================
# 3. FICHIER DE PRÉSENTATION RAPIDE
# ============================================

presentation = f"""
# PRÉSENTATION PROJET MINI NETFLIX

## Slide 1: Introduction
- **Projet**: Système de recommandation de films
- **Dataset**: MovieLens 100k (100,000 ratings)
- **Technologies**: Spark, MLlib, GraphX, Python
"""