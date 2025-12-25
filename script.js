// ==========================================
// СЦЕНАРИИ
// ==========================================

const storyData = {
    // Вступительная часть (Главное меню)
    intro: [
        {
            text: "Привет! Меня зовут Михаил. Добро пожаловать в мой интерактивный отчет о практике в ООО 'МОСИТЛАБ'. Здесь я собрал все ключевые моменты моего обучения и работы.",
            bg: "assets/atel.jpg",
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "Я разделил отчет на две части: Учебная практика и Производственная практика в отделе высоконагруженных систем. О чем ты хочешь узнать в первую очередь?",
            bg: "assets/atel.jpg",
            name: "Михаил",
            char: "assets/danya.png",
            choices: [ 
                { text: "Учебная практика", nextScene: "study" },
                { text: "Производственная практика в 'МОСИТЛАБ'", nextScene: "work" }
            ]
        }
    ],

    // Ветка: Учебная практика
    study: [
        {
            text: "Моя учебная практика была насыщенной и полезной. Я прошел несколько важных профильных курсов, чтобы подтянуть свои навыки веб-разработчика.",
            bg: "assets/atel.jpg",
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "Первым делом я освоил курс «Основы веб-верстки с HTML и CSS». Теперь я умею не только создавать структуры сайтов, но и стилизовать их под современные стандарты.",
            bg: "assets/cert_html.jpg",   
            name: "Михаил",
            char: ""                      
        },
        {
            text: "Затем я углубился в командную разработку и изучил системы контроля версий на курсе «Основы Git и GitHub» на платформе Stepik. Это критически важный навык для любого программиста.",
            bg: "assets/cert_git.jpg",    
            name: "Михаил",
            char: ""
        },
        {
            text: "Кроме учебы, у нас были интересные выездные мероприятия для расширения кругозора. Например, мы всей группой посетили головной офис компании 2ГИС с экскурсией.",
            bg: "assets/2gis_tour.jpg",   
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "Это был крутой опыт — увидеть, как работают большие IT-компании изнутри, как устроены их процессы и офисы. Это очень мотивирует развиваться в профессии.",
            bg: "assets/2gis_tour.jpg",
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "Это основные моменты моей учебной практики. Я получил крепкую базу знаний. Хочешь узнать, как я применял навыки на реальной работе?",
            bg: "assets/atel.jpg",
            name: "Михаил",
            char: "assets/danya.png",
            choices: [
                { text: "Перейти к Производственной практике", nextScene: "work" },
                { text: "Вернуться в начало", nextScene: "intro" }
            ]
        }
    ],

    // Ветка: Производственная практика
    work: [
        {
            text: "Я проходил производственную практику в IT-компании ООО 'МОСИТЛАБ' — это ИТ-подразделение ГК 'Москабельмет'. Я попал в отдел высоконагруженных систем, где занимаются разработкой корпоративных приложений, интеграцией систем и созданием алгоритмов с использованием ИИ.",
            bg: "assets/mositlab_office.jpg", // Предполагаемое изображение офиса
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "08.12.2025 - Первый день начался с установочного совещания и инструктажа по технике безопасности. Мне представили команду и объяснили основные задачи на ближайшие две недели.",
            bg: "assets/meeting_room.jpg",
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "09.12.2025 - Мне дали первое серьезное задание: создать Telegram-бота, который умеет приветствовать пользователя и извлекать текст по заданному URL. Текст на сайте был структурирован в виде ключей, которые нужно было правильно распарсить.",
            bg: "assets/code_editor.jpg",
            prop: "assets/telegram_bot_screen.png", // Скриншот бота
            propClass: "centered-large",
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "Затем я доработал бота, добавив функцию перевода извлеченного текста с английского языка на русский. Это потребовало интеграции с API переводчика.",
            bg: "assets/code_editor.jpg",
            name: "Михаил",
            char: ""
        },
        {
            text: "10-11.12.2025 - Я погрузился в работу с данными. Моя задача заключалась в сборе, обработке и анализе информации для проектирования базы данных (ПК 11.1). Затем на основе анализа предметной области я спроектировал структуру этой БД (ПК 11.2).",
            bg: "assets/db_design.jpg", // Изображение схемы БД
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "12.12.2025 - Очень интересный день! Мне поручили создать парсер, который преобразует файлы форматов XLSX и DOCX в 'красивый' (структурированный и читаемый) JSON-файл. Для этого мне пришлось освоить работу с соответствующими библиотеками.",
            bg: "assets/parser_code.jpg",
            prop: "assets/json_output.png", // Пример итогового JSON
            propClass: "centered-large",
            name: "Михаил",
            char: ""
        },
        {
            text: "15-16.12.2025 - Этап реализации. На основе ранее созданного проекта я разрабатывал объекты базы данных (таблицы, связи, индексы) (ПК 11.3) и реализовывал саму БД в выбранной СУБД (ПК 11.4).",
            bg: "assets/db_work.jpg", // Скриншот СУБД (например, pgAdmin)
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "17-18.12.2025 - Я учился администрировать базу данных: настраивать права доступа, делать бэкапы, отслеживать производительность (ПК 11.5). Также я изучал и применял основные технологии для защиты информации в БД (ПК 11.6).",
            bg: "assets/security.jpg",
            name: "Михаил",
            char: ""
        },
        {
            text: "19.12.2025 - Финальный день практики был посвящен оформлению всей технической документации по выполненным проектам (бота, парсера, БД) и подготовке отчета.",
            bg: "assets/documentation.jpg",
            name: "Михаил",
            char: "assets/danya.png"
        },
        {
            text: "Я получил бесценный опыт реальной разработки: от получения ТЗ до реализации, тестирования и документирования. Работа в отделе высоконагруженных систем показала мне важность чистого кода, безопасности данных и командного взаимодействия.",
            bg: "assets/teamwork.jpg",
            name: "Михаил",
            char: "assets/danya.png",
            choices: [
                { text: "Посмотреть Учебную практику", nextScene: "study" },
                { text: "В начало", nextScene: "intro" }
            ]
        }
    ]
};


// ==========================================
// ДВИЖОК НОВЕЛЛЫ
// ==========================================

let currentScene = "intro"; // Текущая ветка
let currentIndex = 0;       // Текущий слайд в ветке
let isTyping = false;       // Флаг: идет ли печать текста?
let typeInterval;
let historyStack = [];      // История переходов

// Элементы DOM
const bgLayer = document.getElementById('background-layer');
const charImg = document.getElementById('character-img');
const propLayer = document.getElementById('prop-layer');
const propImg = document.getElementById('prop-img');
const nameTag = document.getElementById('name-tag');
const dialogueText = document.getElementById('dialogue-text');
const clickHint = document.querySelector('.click-hint');
const choicesContainer = document.getElementById('choices-container');
const slideCounter = document.getElementById('slide-counter');
const btnBack = document.getElementById('btn-back');
const container = document.getElementById('game-container');

function showSlide() {
    // Получаем текущий объект слайда
    const sceneArray = storyData[currentScene];
    const slide = sceneArray[currentIndex];

    // 1. Сбрасываем интерфейс
    choicesContainer.innerHTML = "";
    choicesContainer.classList.add('hidden');
    clickHint.style.display = "block"; 
    
    // 2. Обновляем счетчик
    slideCounter.innerText = `${currentIndex + 1} / ${sceneArray.length}`;

    // 3. Обновляем кнопку "Назад"
    if (currentIndex === 0 && historyStack.length === 0) {
        btnBack.style.opacity = "0.5";
        btnBack.style.pointerEvents = "none";
    } else {
        btnBack.style.opacity = "1";
        btnBack.style.pointerEvents = "auto";
    }

    // 4. Обновляем контент
    nameTag.innerText = slide.name;
    
    // Фон
    if (slide.bg) {
        bgLayer.style.backgroundImage = `url('${slide.bg}')`;
    } else {
        bgLayer.style.background = "#333";
    }

    // Персонаж
    if (slide.char) {
        charImg.src = slide.char;
        charImg.classList.remove('hidden');
        charImg.style.display = "block";
    } else {
        charImg.classList.add('hidden');
        charImg.style.display = "none";
    }

    // Предмет/Скриншот (справа)
    propLayer.className = ''; // Сбрасываем все классы
    if (slide.prop) {
        propImg.src = slide.prop;
        propImg.classList.remove('hidden');
        propImg.style.display = "block";
        
        if (slide.propClass) {
            propLayer.classList.add(slide.propClass);
        }
    } else {
        propImg.classList.add('hidden');
        propImg.style.display = "none";
    }

    // Текст
    dialogueText.innerText = "";
    typeWriter(slide.text, slide.choices);
}

function typeWriter(text, choices) {
    isTyping = true;
    let i = 0;
    clearInterval(typeInterval);
    
    typeInterval = setInterval(() => {
        if (i < text.length) {
            dialogueText.innerHTML += text.charAt(i);
            i++;
        } else {
            clearInterval(typeInterval);
            isTyping = false;
            
            if (choices) {
                showChoices(choices);
            }
        }
    }, 20); 
}

function showChoices(choices) {
    clickHint.style.display = "none"; 
    choicesContainer.classList.remove('hidden');

    choices.forEach(choice => {
        const btn = document.createElement('button');
        btn.innerText = choice.text;
        btn.classList.add('choice-btn');
        btn.onclick = (e) => {
            e.stopPropagation(); 
            changeScene(choice.nextScene);
        };
        choicesContainer.appendChild(btn);
    });
}

function changeScene(sceneName) {
    if (storyData[sceneName]) {
        historyStack.push({
            scene: currentScene,
            index: currentIndex
        });

        currentScene = sceneName;
        currentIndex = 0;
        showSlide();
    } else {
        console.error(`Сцена "${sceneName}" не найдена!`);
    }
}

// Кнопка НАЗАД
btnBack.addEventListener('click', (e) => {
    e.stopPropagation();
    
    if (currentIndex > 0) {
        currentIndex--;
        showSlide();
        return;
    }

    if (historyStack.length > 0) {
        const prevState = historyStack.pop();
        currentScene = prevState.scene;
        currentIndex = prevState.index;
        showSlide();
    }
});

// Клик по экрану
container.addEventListener('click', (e) => {
    if (e.target.closest('#controls-top')) return;

    const sceneArray = storyData[currentScene];
    const slide = sceneArray[currentIndex];

    if (isTyping) {
        clearInterval(typeInterval);
        dialogueText.innerText = slide.text;
        isTyping = false;
        if (slide.choices) showChoices(slide.choices);
        return;
    }

    if (slide.choices) return;

    if (currentIndex < sceneArray.length - 1) {
        currentIndex++;
        showSlide();
    }
});

showSlide();