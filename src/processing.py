#Заметки для себя ..get_date- "достает" дату из транзакции,
# key=get_date-сортировка транзакций по get_date
#reverse=reverse это сортировка от большей даты в меньшей
def filter_by_state(transactions, state="EXECUTED"):
    filtered_list = []
    for transaction in transactions:
        if transaction.get("state") == state:
            filtered_list.append(transaction)
    return filtered_list

def sort_by_date(transactions,reverse=True):
    def get_date(transaction):
        return transaction.get("date", "")

    new_sorted_list=sorted(transactions,key=get_date,reverse=reverse)
    return new_sorted_list

transactions=[
    {
        "id": 1,
        "state": "EXECUTED",
        "date": "2024-01-15"
    },
    {
        "id": 2,
        "state": "CANCELED",
        "date": "2024-01-10"
    },
    {
        "id": 3,
        "state": "EXECUTED",
        "date": "2024-01-20"
    }
]
print(filter_by_state(transactions))
print(sort_by_date(transactions, reverse=True))