import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("netflix_titles.csv")

#finding rows and column in the dataframe
# print(df.shape)

#counting movies and TV shows
count = df['type'].value_counts()

#counting unique countries
unique = df['country'].unique()


#finding shows who have missing directors
missing = df['director'].isnull().sum()

#top 10 directors
top = df['director'].value_counts().head(10)

#top 5 countries producing most content
country = df['country'].value_counts().head()

#Find all TV shows released after 2015.
find = df[(df['type']== "TV Show")& (df['release_year'] > 2015)]

#counting rating
rating = df['rating'].value_counts()

#calculating average duration of movies in minutes.
df['duration_minutes'] = pd.to_numeric(df['duration'].str.replace(' min',''), errors='coerce')
avg_duration = df['duration_minutes'].mean(skipna=True)

#Find the most common genre (listed_in) on Netflix.
common = df['listed_in'].value_counts().head(1)

#creating a bar chart showing the number of movies vs tv shows
# type_counts = df['type'].value_counts()
# plt.figure(figsize=(6,4))
# type_counts.plot(kind='bar', color=['skyblue', 'salmon'])
# plt.title('Number of Movies vs TV Shows')
# plt.xlabel('Type')
# plt.ylabel('Count')
# plt.xticks(rotation=0)
# plt.show()

#Create a line chart showing the number of shows added each year.
# df['date_added'] = df['date_added'].str.strip()
# df['date_added'] = pd.to_datetime(df['date_added'])
# df['year_added'] = df['date_added'].dt.year
# shows_per_year = df.groupby('year_added').size()
# print(shows_per_year)
# plt.figure(figsize=(8,5))
# plt.plot(shows_per_year.index, shows_per_year.values, marker='o', linestyle='-', color='blue')
# plt.title('Number of Shows Added per Year')
# plt.xlabel('Year')
# plt.ylabel('Number of Shows')
# plt.grid(True)
# plt.show()


#top 5 actors who appear in the most shows.
cast_series = df['cast'].dropna().str.split(',').explode()
top5_actors = cast_series.value_counts().head(5)



#Create a pie chart showing the distribution of content by rating.
# rating = df['rating'].value_counts()
# plt.figure(figsize=(6,6))
# rating.plot(kind="pie", autopct='%1.2f%%')
# plt.title("Distribution of content")
# plt.ylabel('')
# plt.show()


#List all shows that are movies released before 2010.
old_movies = df[(df['type'] == 'Movie') & (df['release_year'] < 2010)]


#Find the short movie (by duration in minutes).
movies = df[df['type'] == 'Movie']
# Extract numeric duration (in minutes)
movies['duration_minutes'] = pd.to_numeric(movies['duration'].str.replace(' min',''), errors='coerce')
# Find the short movie
short = movies.loc[movies['duration_minutes'].idxmin()]



#Count how many shows each director has directed and list the top 3.
director = df['director'].value_counts().head(3)


#Find all shows that belong to the “Dramas” genre.
drama = df[df['listed_in'].str.contains('Dramas', case=False, na=False)]

#How many shows have been added in each country?
country = df['country'].value_counts()


#Create a bar chart of the top 5 genres (listed_in) with the most content.
# df['listed_in'].value_counts().head().plot(kind='bar', color ="lightblue")
# plt.title("Top 5 Genre")
# plt.xticks(rotation=45)
# plt.show()

#Find the average release year of movies and TV shows separately.
avg = df.groupby("type")['release_year'].mean()

#Find all shows where “Tom Cruise” appears in the cast.
tom = df[df['cast'].str.contains('Tom Cruise', case=False, na=False)]


