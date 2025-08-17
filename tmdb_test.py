# bringing in the requests module so we can make HTTP requests
import requests

# saves the TMDB "popular movies" endpoiint into the variable url
url = "https://api.themoviedb.org/3/movie/popular?language=en-US&page=1"

# creating a dict called headers (storing key value pirs we want to send along with the HTTP request)
headers = {
    # tels the API "I want the response in JSON format"
    "accept": "application/json",
    # sends my personal API token so TMDB knows that I'm allowed to access it
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIyOGVhYjdlZDliZDgxYzdmNGYwNzUyNDUxMDc1MWZhMiIsIm5iZiI6MTc1NTI4MTcxOS43MSwic3ViIjoiNjg5Zjc5Mzc1YTYwNGU5OTdiMWE1M2MxIiwic2NvcGVzIjpbImFwaV9yZWFkIl0sInZlcnNpb24iOjF9.3qiQu5tc_NUypRtJmYlLMWF-3pEWLqAQ0sufVPNSIOo"
}

# sending a GET request to the url with the headers
# storing result in response variable
response = requests.get(url, headers=headers)
# response.json() is a dict that comes from parsing the JSON text returned by the API
# storing that dict in a data variable (dict)
data = response.json()

# loops through the first 10 items in the results list
for movie in data["results"][:10]:
    print(movie["title"])