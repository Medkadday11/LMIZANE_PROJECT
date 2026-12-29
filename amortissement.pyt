print("amortissement information")
number_of_goods = int(input("Enter number of goods amortissable: "))

for i in range(number_of_goods):
    print(f"Good {i+1}:")
    good_name = input("Enter name of the good: ")
    good_value = float(input("Enter value of the good: "))
    good_duration = int(input("Enter duration of amortissement (in years): "))
    type_amortissement = input("Enter type of amortissement (linear/degressive): ")
    lineair_amortissement_rate = 1/good_duration

if type_amortissement.lower() == "linear":
    amortissement_per_year = good_value * lineair_amortissement_rate
    print(f"Amortissement per year for {good_name}: {amortissement_per_year}")
elif type_amortissement.lower() == "degressive":
    coefficient_degressive = float(input("Enter degressive coefficient: "))
    for i in range(good_duration):
     lineaire_degressif_amortissement = (1/good_duration-1)
    
    




    print(f"Amortissement per year for {good_name}: {amortissement_per_year}")
    