types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}
tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

tickets_by_type = {}

def duplicates(tickets):
    seen = set()
    duplicates_tickets = {}
    for key in tickets:
        duplicates_tickets_1 = []
        for duplicate in tickets[key]:
               if duplicate not in seen:
                   duplicates_tickets_1.append(duplicate)
                   seen.add(duplicate)
        duplicates_tickets[key] = duplicates_tickets_1
    return duplicates_tickets
        
def types_of_bugs(types, tickets):
    duplication_function = duplicates(tickets)
    tickets_by_type = {}
    for key, value in types.items():
          if key in duplication_function:
                tickets_by_type[value] = duplication_function[key]
    return tickets_by_type



criticality_of_bugs = types_of_bugs(types, tickets)
print(criticality_of_bugs)
        