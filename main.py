import requests

breed = input("Введите породу собаки: ").strip().lower()
response = requests.get(f"https://dog.ceo/api/breed/{breed}/images/random")
data = response.json()

if data.get("status") == "success":
    image_link = data["message"]  # получаем ссылку на изображение
    img_response = requests.get(image_link)  # загружаем изображение по ссылке
    with open(f"{breed}.jpg", "wb") as f:
        f.write(img_response.content)
    print(f"Изображение {breed} сохранено как {breed}.jpg")
else:
    print("Порода не найдена!")


