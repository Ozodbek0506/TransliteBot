# def toliq_ism_yasa(ism, familiya, ota_ismi=''):
#     if ota_ismi:

#         toliq_ism = f"{ism} {ota_ismi}{familiya}"
#     else:
#         toliq_ism = f"{ism} {familiya}"
#     return toliq_ism.title()

# talaba1 = toliq_ism_yasa('Olim', 'Hakimov')
# talaba2 = toliq_ism_yasa('Hakim','Olimov','abrorovich ')
# print(talaba1, talaba2)


def avto_info(kompaniya, model, rang, karobka, yil, narx=None):
    avto = {'kompaniya':kompaniya,
            'model':model,
            'rang': rang,
            'korobka':karobka,
            'yil': yil,
            'narx':narx}
    return avto

print("Mashinalar ro'yhatini shakilantiramiz: ")
avtolar = []
while True:
    print("\nQuydagi malumotlarni kiriiting: ")
    kompaniya = input("Ishlab chiqaruvchi: ")
    model = input("Modeli: ")
    rang = input("Rangi: ")
    karobka = input("Karobka: ")
    yil = int(input("Yili: "))
    narx = int(input("Narxi: "))

    avtolar.append(avto_info(kompaniya, model, rang, karobka, yil, narx))

    javob = input("Yana avto qo'shasizmi(yes/no): ")
    if javob == 'no':
        break
print("\nSalonimizdagi avtolar: ")
for avto in avtolar:
    if avto['narx']:
        narx = avto['narx']
    else:
        narx = "nomalum"
    print(f"{avto['rang'].title()} {avto['model'].title()},{karobka} karobka. Narx: {narx}")








# avto1 = avto_info('Gm','Mallibu','Qora', 'Avtomat', 2018)
# avto2 = avto_info('GM', 'Gentra', 'Oq', 'Mehanika', 2016,15000)
# #print(avto1, avto2)
# avtolar = [avto1, avto2]
# for avto in avtolar:
#     if avto['narx']:
#         narx = avto['narx']
#     else:
#         narx = "Nomalum"
#     print(f"{avto['rang']} {avto['model']}. Narhi: {narx}")




