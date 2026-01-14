import requests
#technology fact endpoint
url='https://uselessfacts.jsph.pl/random.json'
#function to fetch and display random technology fact
def get_random():
    response=requests.get(url)
    if response.status_code==200:
        fact_data=response.json()
        print(f'Did you know?...\n{fact_data['text']}')
    else:
        print('ERROR! Failed to fetch facts!')
while True:
    user=input('\nPress enter to get random facts and type q to exit.')
    if user.lower()=='q':
        break
    get_random()