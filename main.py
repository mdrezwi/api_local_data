import pandas as pd                 # We are importing pandas library to import our data from json file

df = pd.read_json("employees.json") # using panda library we are reading records of given json file
employees = df.to_dict(orient='records') # we are converting records as valid python data ( list of dictionaries )

persons_data_frame = pd.read_json("persons.json")
persons = persons_data_frame.to_dict(orient='records')


def serch_person_by_gender(gender, data):
    for person in data:
          if person['gender'] == gender:
                print(f"Name : {person['name']} --- Email : {person['email']}")
                #print(person)

serch_person_by_gender("Female", persons)
