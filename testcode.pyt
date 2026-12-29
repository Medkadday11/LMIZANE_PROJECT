number_of_goods = int(input("Enter the number of goods: "))
for i in range(number_of_goods):
     good_name = input("Enter the name of the good: ")
     good_value = float(input("Enter the value of the good: "))
     coefficient_degressive = float(input("Enter the degressive coefficient: "))
     good_duration = int(input("Enter the duration of the good in years: "))
     vnc=good_value
     vnc_by_year = {}
     for i in range(good_duration):

         taux_variable_degressive_amortissement = (1/(good_duration-i))
         taux_linear_degressive_amortissement = (1/good_duration)*coefficient_degressive
         if taux_linear_degressive_amortissement > taux_variable_degressive_amortissement:
          taux_retenue= taux_linear_degressive_amortissement
         else:
             taux_retenue  = taux_variable_degressive_amortissement 
    
         print(f"taux Amortissement for year {i+1} : {taux_variable_degressive_amortissement}")
         value_amortissement_per_year = vnc* taux_retenue
         vnc -= value_amortissement_per_year
         vnc_by_year[i + 1] = vnc
         print(f"Amortissement for year {i+1} for {good_name}: {value_amortissement_per_year}")    

     output = input("do you want the vnc for a specific year? (yes/no/all years): ")

     if output.lower() == "yes":
             year = int(input("Enter the year you want to see the vnc for: "))
             if year <= good_duration:
                 print(f"VNC for year {year}: {vnc_by_year[year]}")
             else:
                    print("Invalid year. Please enter a year within the duration of the good.")
     elif output.lower() == "all years":
                for year in range(1, good_duration + 1):
                    print(f"VNC for year {year}: {vnc_by_year[year]}")
         