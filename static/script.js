document.addEventListener('DOMContentLoaded', () => {
    const verbsGrid = document.getElementById('verbsGrid');
    const searchInput = document.getElementById('searchInput');
    const filterButtons = document.querySelectorAll('.filter-btn');
    const totalCount = document.getElementById('total-count');

    let currentType = 'all';

    // دالة النطق الصوتي باللغة الإنجليزية
    window.speakWord = function(text) {
        if ('speechSynthesis' in window) {
            window.speechSynthesis.cancel();
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = 'en-US';
            utterance.rate = 0.9;
            window.speechSynthesis.speak(utterance);
        } else {
            alert('متصفحك لا يدعم ميزة النطق الصوتي.');
        }
    };

    // جلب وعرض الأفعال من خادم بايثون
    async function loadVerbs() {
        const query = searchInput.value.trim();
        const response = await fetch(`/api/verbs?type=${currentType}&q=${encodeURIComponent(query)}`);
        const verbs = await response.json();

        totalCount.textContent = verbs.length;
        verbsGrid.innerHTML = '';

        verbs.forEach(verb => {
            const card = document.createElement('div');
            card.className = `verb-card ${verb.type}`;
            card.innerHTML = `
                <div class="verb-header">
                    <span class="verb-base">${verb.base}</span>
                    <button class="speak-btn" onclick="speakWord('${verb.base}')" title="استمع للنطق">🔊</button>
                </div>
                <div class="verb-meaning">${verb.ar}</div>
                <div class="conjugations">
                    <span><strong>Past:</strong> ${verb.past}</span>
                    <span><strong>P.P:</strong> ${verb.pp}</span>
                </div>
                <div class="verb-example">
                    "${verb.example}"
                    <button class="speak-btn" onclick="speakWord('${verb.example}')" title="استمع للمثال">🗣️</button>
                </div>
            `;
            verbsGrid.appendChild(card);
        });
    }

    // أحداث البحث والتصفية
    searchInput.addEventListener('input', loadVerbs);

    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentType = btn.dataset.type;
            loadVerbs();
        });
    });

    // نظام الاختبارات التفاعلي
    const quizQuestion = document.getElementById('quizQuestion');
    const quizExample = document.getElementById('quizExample');
    const quizOptions = document.getElementById('quizOptions');
    const quizFeedback = document.getElementById('quizFeedback');
    const nextQuizBtn = document.getElementById('nextQuizBtn');

    async function loadQuiz() {
        quizFeedback.textContent = '';
        const res = await fetch('/api/quiz');
        const data = await res.json();

        quizQuestion.textContent = data.question;
        quizExample.textContent = `مثال: "${data.example}"`;
        quizOptions.innerHTML = '';

        data.options.forEach(option => {
            const btn = document.createElement('button');
            btn.className = 'option-btn';
            btn.textContent = option;
            btn.onclick = () => {
                if (option === data.answer) {
                    btn.style.background = '#10b981';
                    btn.style.color = 'white';
                    quizFeedback.textContent = 'أحسنت! إجابة صحيحة 🎉';
                    quizFeedback.style.color = '#10b981';
                } else {
                    btn.style.background = '#ef4444';
                    btn.style.color = 'white';
                    quizFeedback.textContent = `إجابة خاطئة! الإجابة الصحيحة هي: ${data.answer}`;
                    quizFeedback.style.color = '#ef4444';
                }
            };
            quizOptions.appendChild(btn);
        });
    }

    nextQuizBtn.addEventListener('click', loadQuiz);

    // التشغيل الأولي
    loadVerbs();
    loadQuiz();
});