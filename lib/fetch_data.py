
import requests


def fetch_data():
    # Send a GET request to the API
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )

    # Check if the request was successful
    if response.status_code == 200:
        return response.json()

    return {}


def save_data(data):
    # Save the fetched information to a text file
    with open("fetched_data.txt", "w") as file:
        file.write(f"User ID: {data.get('userId')}\n")
        file.write(f"Post ID: {data.get('id')}\n")
        file.write(f"Title: {data.get('title')}\n")
        file.write(f"Body: {data.get('body')}\n")

    print("Data successfully saved to fetched_data.txt")


if __name__ == "__main__":
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title", "No title found"))
        save_data(post)
    else:
        print("Failed to fetch data from the API")
