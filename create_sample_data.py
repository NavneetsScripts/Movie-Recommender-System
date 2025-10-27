import pandas as pd
import json

# Sample movie data for testing
sample_movies = [
    {
        'id': 1,
        'title': 'Batman Begins',
        'overview': 'After training with his mentor, Batman begins his fight to free crime-ridden Gotham City from corruption.',
        'genres': 'Action Crime Drama',
        'keywords': 'batman superhero origin story gotham city',
        'cast': 'Christian Bale Michael Caine Liam Neeson Katie Holmes',
        'crew': 'Christopher Nolan David S. Goyer',
        'vote_average': 8.2,
        'vote_count': 15000,
        'release_date': '2005-06-15',
        'runtime': 140,
        'popularity': 85.5,
        'poster_path': '/dr6x4GyyegBWtinPBzipY02J2lV.jpg',
        'backdrop_path': '/hqkIcbrOHL86UncnHIsHVcVmzue.jpg',
        'combined_features': 'After training with his mentor, Batman begins his fight to free crime-ridden Gotham City from corruption. Action Crime Drama batman superhero origin story gotham city Christian Bale Michael Caine Liam Neeson Katie Holmes Christopher Nolan David S. Goyer',
        'enhanced_features': 'After training with his mentor, Batman begins his fight to free crime-ridden Gotham City from corruption. Action Crime Drama batman superhero origin story gotham city Christian Bale Michael Caine Liam Neeson Katie Holmes Christopher Nolan David S. Goyer'
    },
    {
        'id': 2,
        'title': 'The Dark Knight',
        'overview': 'When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.',
        'genres': 'Action Crime Drama Thriller',
        'keywords': 'batman joker gotham city superhero sequel',
        'cast': 'Christian Bale Heath Ledger Aaron Eckhart Michael Caine',
        'crew': 'Christopher Nolan Jonathan Nolan',
        'vote_average': 9.0,
        'vote_count': 25000,
        'release_date': '2008-07-18',
        'runtime': 152,
        'popularity': 95.2,
        'poster_path': '/qJ2tW6WMUDux911r6m7haRef0WH.jpg',
        'backdrop_path': '/hqkIcbrOHL86UncnHIsHVcVmzue.jpg',
        'combined_features': 'When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice. Action Crime Drama Thriller batman joker gotham city superhero sequel Christian Bale Heath Ledger Aaron Eckhart Michael Caine Christopher Nolan Jonathan Nolan',
        'enhanced_features': 'When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice. Action Crime Drama Thriller batman joker gotham city superhero sequel Christian Bale Heath Ledger Aaron Eckhart Michael Caine Christopher Nolan Jonathan Nolan'
    },
    {
        'id': 3,
        'title': 'Inception',
        'overview': 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.',
        'genres': 'Action Sci-Fi Thriller',
        'keywords': 'dreams subconscious mind heist sci-fi',
        'cast': 'Leonardo DiCaprio Marion Cotillard Tom Hardy Joseph Gordon-Levitt',
        'crew': 'Christopher Nolan',
        'vote_average': 8.8,
        'vote_count': 20000,
        'release_date': '2010-07-16',
        'runtime': 148,
        'popularity': 88.7,
        'poster_path': '/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg',
        'backdrop_path': '/s3TBrRGB1iav7gFOCNx3H31MoES.jpg',
        'combined_features': 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O. Action Sci-Fi Thriller dreams subconscious mind heist sci-fi Leonardo DiCaprio Marion Cotillard Tom Hardy Joseph Gordon-Levitt Christopher Nolan',
        'enhanced_features': 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O. Action Sci-Fi Thriller dreams subconscious mind heist sci-fi Leonardo DiCaprio Marion Cotillard Tom Hardy Joseph Gordon-Levitt Christopher Nolan'
    },
    {
        'id': 4,
        'title': 'Interstellar',
        'overview': 'A team of explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival.',
        'genres': 'Adventure Drama Sci-Fi',
        'keywords': 'space exploration wormhole time travel sci-fi',
        'cast': 'Matthew McConaughey Anne Hathaway Jessica Chastain Michael Caine',
        'crew': 'Christopher Nolan Jonathan Nolan',
        'vote_average': 8.6,
        'vote_count': 18000,
        'release_date': '2014-11-07',
        'runtime': 169,
        'popularity': 82.3,
        'poster_path': '/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg',
        'backdrop_path': '/pbrkL804c8yAv3zBZqH5eWBIEay.jpg',
        'combined_features': 'A team of explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival. Adventure Drama Sci-Fi space exploration wormhole time travel sci-fi Matthew McConaughey Anne Hathaway Jessica Chastain Michael Caine Christopher Nolan Jonathan Nolan',
        'enhanced_features': 'A team of explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival. Adventure Drama Sci-Fi space exploration wormhole time travel sci-fi Matthew McConaughey Anne Hathaway Jessica Chastain Michael Caine Christopher Nolan Jonathan Nolan'
    },
    {
        'id': 5,
        'title': 'The Dark Knight Rises',
        'overview': 'Eight years after the Joker\'s reign of anarchy, Batman, with the help of the enigmatic Catwoman, is forced from his exile to save Gotham City from the brutal guerrilla terrorist Bane.',
        'genres': 'Action Crime Drama Thriller',
        'keywords': 'batman bane catwoman gotham city trilogy finale',
        'cast': 'Christian Bale Tom Hardy Anne Hathaway Michael Caine',
        'crew': 'Christopher Nolan Jonathan Nolan',
        'vote_average': 8.4,
        'vote_count': 22000,
        'release_date': '2012-07-20',
        'runtime': 164,
        'popularity': 90.1,
        'poster_path': '/85cWkCVftiVs0BVey6pxX8uNmLt.jpg',
        'backdrop_path': '/hqkIcbrOHL86UncnHIsHVcVmzue.jpg',
        'combined_features': 'Eight years after the Joker\'s reign of anarchy, Batman, with the help of the enigmatic Catwoman, is forced from his exile to save Gotham City from the brutal guerrilla terrorist Bane. Action Crime Drama Thriller batman bane catwoman gotham city trilogy finale Christian Bale Tom Hardy Anne Hathaway Michael Caine Christopher Nolan Jonathan Nolan',
        'enhanced_features': 'Eight years after the Joker\'s reign of anarchy, Batman, with the help of the enigmatic Catwoman, is forced from his exile to save Gotham City from the brutal guerrilla terrorist Bane. Action Crime Drama Thriller batman bane catwoman gotham city trilogy finale Christian Bale Tom Hardy Anne Hathaway Michael Caine Christopher Nolan Jonathan Nolan'
    }
]

# Create DataFrame
df = pd.DataFrame(sample_movies)

# Save to CSV
df.to_csv('movies_dataset.csv', index=False)

# Save to JSON
with open('movies_data.json', 'w') as f:
    json.dump(sample_movies, f, indent=2)

print("Sample dataset created with 5 movies")
print("Files created: movies_dataset.csv, movies_data.json")
