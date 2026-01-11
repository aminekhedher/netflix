import os
import sys

# ============================================
# CONFIGURATION JAVA FORCÉE
# ============================================

# Chemin Java
JAVA_HOME_PATH = r"C:\Users\lenovo\AppData\Local\Programs\Eclipse Adoptium\jdk-11.0.29.7-hotspot"
os.environ['JAVA_HOME'] = JAVA_HOME_PATH
os.environ['PATH'] = f"{JAVA_HOME_PATH}\\bin;{os.environ.get('PATH', '')}"

# Ignorer les warnings Windows Hadoop
os.environ['HADOOP_HOME'] = "."
os.environ['SPARK_LOCAL_IP'] = "127.0.0.1"

print("=" * 60)
print("SPARK CONFIGURÉ POUR MOVIELENS")
print("=" * 60)

# ============================================
# INITIALISATION SPARK
# ============================================

import findspark
findspark.init()

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, desc

def create_spark_session():
    """Crée une session Spark optimisée pour MovieLens"""
    
    spark = SparkSession.builder \
        .appName("MovieLensRecommendation") \
        .master("local[*]") \
        .config("spark.executor.memory", "2g") \
        .config("spark.driver.memory", "2g") \
        .config("spark.sql.shuffle.partitions", "4") \
        .getOrCreate()
    
    # Niveau de log
    spark.sparkContext.setLogLevel("WARN")
    
    return spark

def load_movielens_data(spark, data_path="data/raw/ml-100k"):
    """Charge les données MovieLens"""
    
    print("Chargement des données...")
    
    # Ratings
    ratings = spark.read.csv(
        f"{data_path}/u.data",
        sep='\t',
        schema="user_id INT, movie_id INT, rating INT, timestamp LONG"
    )
    
    # Movies (simplifié - on prend juste les 2 premières colonnes)
    movies = spark.read.csv(
        f"{data_path}/u.item",
        sep='|',
        schema="movie_id INT, title STRING"
    )
    
    # Users
    users = spark.read.csv(
        f"{data_path}/u.user",
        sep='|', 
        schema="user_id INT, age INT, gender STRING, occupation STRING, zip_code STRING"
    )
    
    print(f"✓ Ratings: {ratings.count():,} lignes")
    print(f"✓ Movies: {movies.count():,} lignes")
    print(f"✓ Users: {users.count():,} lignes")
    
    return ratings, movies, users

def explore_data(ratings, movies, users):
    """Explore et analyse les données"""
    
    print("\n" + "="*60)
    print("ANALYSE DES DONNÉES")
    print("="*60)
    
    # 1. Statistiques des ratings
    print("\n1. Statistiques des ratings:")
    ratings.select("rating").describe().show()
    
    # 2. Distribution des ratings
    print("\n2. Distribution des notes:")
    rating_dist = ratings.groupBy("rating") \
        .agg(count("*").alias("count")) \
        .orderBy("rating")
    rating_dist.show()
    
    # 3. Top 10 films par nombre de ratings
    print("\n3. Top 10 films les plus notés:")
    top_movies = ratings.groupBy("movie_id") \
        .agg(count("*").alias("num_ratings")) \
        .join(movies, "movie_id") \
        .orderBy(desc("num_ratings")) \
        .limit(10)
    top_movies.show(truncate=False)
    
    # 4. Top films par note moyenne (min 20 ratings)
    print("\n4. Top 10 films par note moyenne (min 20 ratings):")
    top_rated = ratings.groupBy("movie_id") \
        .agg(
            avg("rating").alias("avg_rating"),
            count("*").alias("num_ratings")
        ) \
        .filter(col("num_ratings") >= 20) \
        .join(movies, "movie_id") \
        .orderBy(desc("avg_rating")) \
        .limit(10)
    top_rated.show(truncate=False)
    
    # 5. Utilisateurs les plus actifs
    print("\n5. Top 10 utilisateurs les plus actifs:")
    active_users = ratings.groupBy("user_id") \
        .agg(count("*").alias("num_ratings")) \
        .orderBy(desc("num_ratings")) \
        .limit(10)
    active_users.show()
    
    return rating_dist, top_movies, top_rated

def save_results(spark, rating_dist, top_movies, top_rated, output_path="data/processed"):
    """Sauvegarde les résultats - Version corrigée pour Windows"""
    
    import os
    os.makedirs(output_path, exist_ok=True)
    
    print(f"\nSauvegarde dans {output_path}...")
    
    # Solution: Utiliser CSV au lieu de Parquet sur Windows
    # Parquet nécessite Hadoop qui pose problème sur Windows
    
    # Sauvegarde en CSV (fonctionne toujours)
    rating_dist.write.mode("overwrite").csv(f"{output_path}/rating_dist.csv", header=True)
    top_movies.write.mode("overwrite").csv(f"{output_path}/top_movies.csv", header=True)
    top_rated.write.mode("overwrite").csv(f"{output_path}/top_rated.csv", header=True)
    
    # Alternative: Sauvegarder en JSON
    rating_dist.write.mode("overwrite").json(f"{output_path}/rating_dist.json")
    
    print("✓ Données sauvegardées en CSV!")
    
    # Afficher un aperçu des fichiers créés
    print(f"\nFichiers créés dans {output_path}:")
    for file in os.listdir(output_path):
        if file.endswith(('.csv', '.json')):
            print(f"  - {file}")

def main():
    """Fonction principale"""
    
    spark = None
    try:
        # Créer session Spark
        spark = create_spark_session()
        
        # Charger données
        ratings, movies, users = load_movielens_data(spark)
        
        # Explorer
        rating_dist, top_movies, top_rated = explore_data(ratings, movies, users)
        
        # Sauvegarder
        save_results(spark, rating_dist, top_movies, top_rated)
        
        # Résumé final
        print("\n" + "="*60)
        print("RÉSUMÉ DU PROJET MOVIELENS")
        print("="*60)
        print(f"• Total ratings: {ratings.count():,}")
        print(f"• Nombre d'utilisateurs: {users.count():,}")
        print(f"• Nombre de films: {movies.count():,}")
        print(f"• Note moyenne globale: {ratings.select(avg('rating')).collect()[0][0]:.2f}")
        print(f"• Données sauvegardées dans: data/processed/")
        print("="*60)
        
        print("\n✅ ÉTAPE 3 TERMINÉE: Données explorées et nettoyées!")
        print("Prochaine étape: Modèle de recommandation ALS")
        
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        
    finally:
        if spark:
            spark.stop()
            print("\nSession Spark arrêtée.")

if __name__ == "__main__":
    main()