import pandas

#TODO 1. Create a dictionary in this format:
dataframe=pandas.read_csv("nato_phonetic_alphabet.csv")
# print(alphabet_dataframe.to_dict())

phonetic_dictionary={row.letter:row.code for (index, row) in dataframe.iterrows()}
print(phonetic_dictionary)

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
word=input("Enter a word: \n").upper()
output_list=[phonetic_dictionary[letter] for letter in word]
print(output_list)