from flask import Flask

app = Flask(__name__)

# HTML шаблони прямо у коді
base_html = """
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <script src="https://cdn.tailwindcss.com"></script>
    <title>{title}</title>
</head>
<body class="bg-amber-50 text-gray-900 font-sans">

<nav class="bg-amber-800 text-white p-4 flex justify-between flex-wrap">
    <div class="font-bold text-lg">☕ Coffee House</div>
    <ul class="flex space-x-4 flex-wrap">
        <li><a href="/" class="hover:underline">Головна</a></li>
        <li><a href="/about" class="hover:underline">Про нас</a></li>
        <li><a href="/menu" class="hover:underline">Меню</a></li>
        <li><a href="/contact" class="hover:underline">Контакти</a></li>
    </ul>
</nav>

<main class="p-8 text-center">
    {content}
</main>

<footer class="bg-amber-900 text-white text-center p-4 mt-8">
    © 2025 Coffee House. Усі права захищені.
</footer>

</body>
</html>
"""

# ======= СТОРІНКИ =======

@app.route('/')
def home():
    content = """
    <h1 class="text-3xl font-bold mb-4">Ласкаво просимо до Coffee House!</h1>
    <p>Найкраща кава у місті — тільки у нас! Завітайте, щоб відчути справжній аромат кави ☕.</p>
    <img src="https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600" 
         alt="Coffee" class="rounded-xl shadow mx-auto mt-6 w-80">
    """
    return base_html.format(title="Головна", content=content)

@app.route('/about')
def about():
    content = """
    <h1 class="text-2xl font-bold mb-4">Про нас</h1>
    <p>Ми — команда, яка живе кавою. З 2010 року варимо найкращу арабіку та створюємо затишок у кожній чашці.</p>
    <p class="mt-2">Наша місія — дарувати радість і тепло з кожним ковтком ☕.</p>
    """
    return base_html.format(title="Про нас", content=content)

@app.route('/menu')
def menu():
    content = """
    <h1 class="text-2xl font-bold mb-4">Наше меню</h1>
    <div class="grid md:grid-cols-2 gap-4 max-w-xl mx-auto">
        <div class="bg-white p-4 rounded shadow">Еспресо — 45 грн</div>
        <div class="bg-white p-4 rounded shadow">Капучино — 55 грн</div>
        <div class="bg-white p-4 rounded shadow">Лате — 60 грн</div>
        <div class="bg-white p-4 rounded shadow">Американо — 40 грн</div>
    </div>
    """
    return base_html.format(title="Меню", content=content)

@app.route('/contact')
def contact():
    content = """
    <h1 class="text-2xl font-bold mb-4">Контакти</h1>
    <p>📍 Київ, вул. Незалежності 12</p>
    <p>📞 +380 67 123 4567</p>
    <p>📧 coffee@house.ua</p>
    <p class="mt-4">Ми відкриті щодня з 8:00 до 20:00!</p>
    """
    return base_html.format(title="Контакти", content=content)

# ======= ЗАПУСК =======

if __name__ == '__main__':
    app.run(debug=True)



