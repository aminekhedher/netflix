"""
Modèle ALS final avec corrections
"""
import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode
from pyspark.ml.recommendation import ALS
from pyspark.ml.evaluation import RegressionEvaluator
import time

# ============================================
# CONFIGURATION
# ============================================

JAVA_HOME_PATH = r"C:\Users\lenovo\AppData\Local\Programs\Eclipse Adoptium\jdk-11.0.29.7-hotspot"
os.environ['JAVA_HOME'] = JAVA_HOME_PATH
os.environ['PATH'] = f"{JAVA_HOME_PATH}\\bin;{os.environ.get('PATH', '')}"

print("=" * 70)
print("🎬 MODÈLE ALS - RÉSULTATS FINAUX")
print("=" * 70)

# ============================================
# INITIALISATION SPARK
# ============================================

import findspark
findspark.init()

spark = SparkSession.builder \
    .appName("ALS_Final") \
    .master("local[*]") \
    .config("spark.executor.memory", "2g") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# ============================================
# CHARGEMENT
# ============================================

print("\n📊 CHARGEMENT DES DONNÉES")
print("-" * 40)

# Ratings
ratings = spark.read.csv(
    "data/raw/ml-100k/u.data",
    sep='\t',
    schema="user_id INT, movie_id INT, rating INT, timestamp LONG"
)

# Movies (simplifié)
movies = spark.read.csv(
    "data/raw/ml-100k/u.item",
    sep='|'
).selectExpr(
    "_c0 as movie_id",
    "_c1 as title"
)

print(f"✅ {ratings.count():,} évaluations")
print(f"✅ {movies.count():,} films")
print(f"✅ Note moyenne: {ratings.selectExpr('avg(rating)').collect()[0][0]:.2f}/5")

# ============================================
# ENTRAÎNEMENT DU MODÈLE
# ============================================

print("\n🤖 ENTRAÎNEMENT ALS")
print("-" * 40)

# Séparation
train, test = ratings.randomSplit([0.8, 0.2], seed=42)
print(f"Train: {train.count():,} | Test: {test.count():,}")

# Modèle
als = ALS(
    maxIter=5,
    regParam=0.01,
    rank=10,
    userCol="user_id",
    itemCol="movie_id",
    ratingCol="rating",
    coldStartStrategy="drop"
)

print("Entraînement en cours...")
start = time.time()
model = als.fit(train)
print(f"✓ Entraîné en {time.time()-start:.1f} secondes")

# Évaluation
predictions = model.transform(test).filter(col("prediction").isNotNull())
evaluator = RegressionEvaluator(metricName="rmse", labelCol="rating", predictionCol="prediction")
rmse = evaluator.evaluate(predictions)

print(f"\n📈 PERFORMANCE")
print(f"   RMSE: {rmse:.4f}")
print(f"   Interprétation: {'Bon' if rmse < 1.1 else 'Acceptable'}")

# ============================================
# RECOMMANDATIONS (CORRIGÉ)
# ============================================

print("\n🎯 TOP RECOMMANDATIONS")
print("-" * 40)

# Fonction corrigée
def get_recommendations(user_id, num=5):
    """Génère des recommandations pour un utilisateur"""
    user_df = spark.createDataFrame([(user_id,)], ["user_id"])  # CORRIGÉ ICI
    recs = model.recommendForUserSubset(user_df, num)
    
    # Extraire
    recs_exploded = recs.select(
        "user_id",
        explode("recommendations").alias("rec")
    ).select(
        "user_id",
        col("rec.movie_id").alias("movie_id"),
        col("rec.rating").alias("predicted_rating")
    )
    
    # Ajouter titres
    return recs_exploded.join(movies, "movie_id")

# 3 utilisateurs différents
users_to_test = [1, 100, 405]  # Dernier est l'utilisateur le plus actif

for user_id in users_to_test:
    print(f"\n📋 Utilisateur {user_id}:")
    
    recs_df = get_recommendations(user_id, 5)
    
    # Afficher avec format
    recs_list = recs_df.orderBy(col("predicted_rating").desc()) \
        .select("title", "predicted_rating") \
        .collect()
    
    for i, row in enumerate(recs_list, 1):
        print(f"   {i}. {row['title']} - Score: {row['predicted_rating']:.2f}")

# ============================================
# ANALYSE COMPLÉMENTAIRE
# ============================================

print("\n🔍 ANALYSE COMPLÉMENTAIRE")
print("-" * 40)

# 1. Distribution des erreurs
print("1. Distribution des erreurs de prédiction:")
predictions.withColumn("error", col("rating") - col("prediction")) \
    .selectExpr(
        "avg(error) as avg_error",
        "stddev(error) as std_error",
        "min(error) as min_error",
        "max(error) as max_error"
    ).show()

# 2. Comparaison avec baseline
print("\n2. Comparaison avec baseline (note moyenne):")
baseline_rmse = predictions.selectExpr(
    "sqrt(avg((rating - 3.53) * (rating - 3.53))) as rmse_baseline"
).collect()[0][0]
print(f"   • RMSE Baseline (toujours prédire 3.53): {baseline_rmse:.4f}")
print(f"   • RMSE ALS: {rmse:.4f}")
print(f"   • Amélioration: {((baseline_rmse - rmse) / baseline_rmse * 100):.1f}%")

# 3. Recommandations populaires vs personnalisées
print("\n3. Recommandations populaires vs personnalisées:")
top_popular = ratings.groupBy("movie_id").count() \
    .join(movies, "movie_id") \
    .orderBy(col("count").desc()) \
    .limit(5) \
    .select("title", "count")

print("   Top films populaires (tous utilisateurs):")
for row in top_popular.collect():
    print(f"     • {row['title']} - {row['count']} ratings")

# ============================================
# SAUVEGARDE DES RÉSULTATS (optionnel)
# ============================================

print("\n💾 RÉSULTATS POUR GRAFANA")
print("-" * 40)

# Créer des données pour Grafana
try:
    # Statistiques à sauvegarder
    stats_df = spark.createDataFrame([
        ("RMSE", rmse),
        ("Temps_entrainement_sec", time.time()-start),
        ("Nombre_ratings", ratings.count()),
        ("Nombre_films", movies.count()),
        ("Note_moyenne", 3.53)
    ], ["metric", "value"])
    
    # Créer dossier
    os.makedirs("data/results", exist_ok=True)
    
    # Sauvegarder en JSON (pour Grafana)
    stats_df.write.mode("overwrite").json("data/results/model_stats.json")
    
    print("✓ Statistiques prêtes pour Grafana")
    print("  Chemin: data/results/model_stats.json")
except:
    print("⚠️  Sauvegarde non nécessaire pour la suite")

