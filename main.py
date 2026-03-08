import requests

USERNAME = 'bakedb'


def fetch_osu_rank(username):
    with open('key.conf', 'r') as f:
        api_key = str(f.read())
    url = f'https://osu.ppy.sh/api/get_user?k={api_key}&u={username}&m=0'
    response = requests.get(url)

    if response.status_code == 200:
        user_data = response.json()
        if user_data:
            rank = user_data[0]['pp_rank']  # Get rank
            return rank
        else:
            return "User not found."
    else:
        return "Error fetching data."

def return_rank():
    rank = fetch_osu_rank(USERNAME)
    return rank

rank = fetch_osu_rank(USERNAME)
print(f'Your osu! rank is: {rank}')
