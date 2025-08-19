import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# Generate synthetic crime data
np.random.seed(42)
num_crimes = 200

# Define geographic boundaries (latitude and longitude)
min_lat, max_lat = 34.0, 34.1
min_lon, max_lon = -118.3, -118.2

# Generate random crime locations within the boundaries
latitude = np.random.uniform(min_lat, max_lat, num_crimes)
longitude = np.random.uniform(min_lon, max_lon, num_crimes)

# Generate random crime types
crime_types = ['Theft', 'Assault', 'Vandalism', 'Burglary']
crime_type = np.random.choice(crime_types, num_crimes)

# Generate random timestamps within a 30-day window
start_date = datetime(2024, 1, 1)
time_deltas = [timedelta(days=np.random.randint(0, 30), hours=np.random.randint(0, 24)) for _ in range(num_crimes)]
crime_dates = [start_date + delta for delta in time_deltas]

# Create a Pandas DataFrame
crime_data = pd.DataFrame({
    'Latitude': latitude,
    'Longitude': longitude,
    'Crime_Type': crime_type,
    'Crime_Date': crime_dates
})

# Feature Engineering (example: hour of day)
crime_data['Hour'] = crime_data['Crime_Date'].apply(lambda x: x.hour)

# Select features for clustering (Latitude, Longitude, Hour)
X = crime_data[['Latitude', 'Longitude', 'Hour']]

# Determine optimal number of clusters using the Elbow Method
inertia = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42, n_init=10) # Explicitly set n_init
    kmeans.fit(X)
    inertia.append(kmeans.inertia_)

# Plot the Elbow Method graph
plt.figure(figsize=(8, 6))
plt.plot(range(1, 11), inertia, marker='o')
plt.title('Elbow Method for Optimal k')
plt.xlabel('Number of Clusters (k)')
plt.ylabel('Inertia')
plt.show()

# Based on the elbow method, choose the optimal number of clusters (e.g., 3)
n_clusters = 3

# Apply K-Means clustering
kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10) # Explicitly set n_init
crime_data['Cluster'] = kmeans.fit_predict(X)

# Visualize the clusters
plt.figure(figsize=(10, 8))
sns.scatterplot(x='Longitude', y='Latitude', hue='Cluster', data=crime_data, palette='viridis')
plt.title('Crime Hotspot Clusters')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# Analyze cluster characteristics (e.g., crime type distribution within each cluster)
cluster_analysis = crime_data.groupby('Cluster')['Crime_Type'].value_counts().unstack(fill_value=0)
print("\nCluster Analysis (Crime Type Distribution):")
print(cluster_analysis)

# Analyze temporal characteristics (e.g., average hour of crime for each cluster)
temporal_analysis = crime_data.groupby('Cluster')['Hour'].mean()
print("\nTemporal Analysis (Average Hour of Crime):")
print(temporal_analysis)