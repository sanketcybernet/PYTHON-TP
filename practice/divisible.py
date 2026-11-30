num_list = [35, 45, 90, 55, 60, 12, 35, 45]

unique_list = []

for i in num_list:
    if i % 5 == 0:
        if i not in unique_list:
            unique_list.append(i)

print("Unique numbers divisible by 5:", unique_list)