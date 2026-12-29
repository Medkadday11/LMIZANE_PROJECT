print("mesure investisement")

I0 = float(input("Enter initial investment amount: "))
investment_duration = (input("Enter investment duration: "))

calculate_revenue_Expected = input("do you want to calculate the expected revenue? (yes/no): ")
Expected_revenue_year_1 = None
for i in range(1, int(investment_duration)+1):
        print("Year {i}:")
        if calculate_revenue_Expected.lower() == "yes":
         optimistic_Revenue = float(input("Enter optimistic revenue: ")) #25% probability
         pessimistic_Revenue = float(input("Enter pessimistic revenue: ")) #25% probability
         most_Likely_Revenue = float(input("Enter most likely revenue: ")) #50% probability
         Expected_Revenue = (optimistic_Revenue*0.25) + (pessimistic_Revenue*0.25) + (most_Likely_Revenue*0.5)
         fixed_Costs = float(input("Enter fixed costs: "))
        elif calculate_revenue_Expected.lower() == "no":
         Expected_Revenue = float(input("Enter expected revenue: "))
        else:       
         print("Invalid input. Please enter 'yes' or 'no'.") 
        if i==1:
         Expected_revenue_year_1 = Expected_Revenue
    
variable_Costs_duration = (input("Enter variable costs duration: "))
if variable_Costs_duration == "month":
    variable_Costs_echantillon = float(input("Enter variable costs: "))*12
elif variable_Costs_duration == "year":
         variable_Costs_echantillon = float(input("Enter variable costs: "))
else:
     print("Variable costs duration must be either 'month' or 'year'.")

variable_Costs_part=variable_Costs_echantillon/Expected_revenue_year_1
print("Variable costs as a percentage of expected revenue for year 1: {:.2f}%".format(variable_Costs_part * 100))


