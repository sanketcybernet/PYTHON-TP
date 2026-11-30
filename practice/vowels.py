word = "elephant"

vowels = "aeiou"
cnt = 0
vovel_list = []
unique_vowels_list = []
unique_vowels = set()

for char in word:
    if char in vowels:
        vovel_list.append(char)
        cnt = cnt + 1

        if char not in unique_vowels:
            unique_vowels_list.append(char)
            unique_vowels.add(char)

print("No of vowels are:", cnt)
print("All vowels:", vovel_list)
print("Unique vowels:", unique_vowels_list)