# Step 1: Create country_code, a dictionary of three countries and their dialing codes.
country_code={"Saudia Arabia":+966, "USA":+1, "Canada": +1}
# Step 2: Print a label for the India lookup.
print(country_code.get("Saudia Arabia"))
# Step 3: Use .get() to look up India's code, with "Not Found" as a safe backup.
print(country_code.get("japan"))
# Step 4: Print a label for the Japan lookup.

# Step 5: Use .get() to look up Japan's code, which is missing, so the backup answer prints instead.