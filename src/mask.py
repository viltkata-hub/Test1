# в этом файле создаем две функции get_mask_card_number  и get_mask_accoun
def get_mask_card_number(number):
     start=number[:6]
     end=number[-4:]
     return f"{start[:4]} {start[4:6]}** **** {end}"

def get_mask_account(number):
     return f"**{number[-4:]}"

def mask_account_card(text):
     name, num = text.rsplit(' ', 1)
     if name == "Счет":
       return name + " " + get_mask_account(num)
     else:
       return name + " " + get_mask_card_number(num)

print(mask_account_card("Visa Platinum 7000792289606361"))
print(mask_account_card("MasterCard 7158300734726758"))
print(mask_account_card("Visa Classic 68831982476737658"))
print(mask_account_card("Maestro 7000792289606361"))
print(mask_account_card("Счет 73654108430135874305"))