const questions = [
  {
    question: "日本の首都は？",
    choices: ["大阪", "東京", "京都", "札幌"],
    answer: 1
  },
  {
    question: "富士山の高さは？",
    choices: ["3776m", "3000m", "2500m", "4000m"],
    answer: 0
  }
];

let current = 0;
let score = 0;

const questionEl = document.getElementById("question");
const choicesEl = document.getElementById("choices");
const nextBtn = document.getElementById("next");
const scoreEl = document.getElementById("score");

function showQuestion() {
  const q = questions[current];
  questionEl.textContent = q.question;
  choicesEl.innerHTML = "";
  q.choices.forEach((choice, i) => {
    const li = document.createElement("li");
    li.textContent = choice;
    li.onclick = () => checkAnswer(i);
    choicesEl.appendChild(li);
  });
}

function checkAnswer(i) {
  if (i === questions[current].answer) {
    score++;
    scoreEl.textContent = `スコア: ${score}`;
  }
  nextBtn.disabled = false;
}

nextBtn.onclick = () => {
  current++;
  if (current < questions.length) {
    showQuestion();
    nextBtn.disabled = true;
  } else {
    questionEl.textContent = "ゲーム終了！";
    choicesEl.innerHTML = "";
    nextBtn.style.display = "none";
  }
};

showQuestion();
nextBtn.disabled = true;