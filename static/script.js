// Online Quiz Management System

const questions = [
    {
        question: "Which language is used to structure a web page?",
        options: ["Python", "HTML", "Java", "C++"],
        answer: 1
    },
    {
        question: "Which language is used to style web pages?",
        options: ["CSS", "SQL", "Python", "C"],
        answer: 0
    },
    {
        question: "Which language makes web pages interactive?",
        options: ["HTML", "CSS", "JavaScript", "XML"],
        answer: 2
    },
    {
        question: "What does CPU stand for?",
        options: [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing User"
        ],
        answer: 0
    },
    {
        question: "Which data structure follows FIFO?",
        options: ["Stack", "Queue", "Tree", "Graph"],
        answer: 1
    },
    {
        question: "Which symbol is used for comments in Python?",
        options: ["//", "/* */", "#", "<!-- -->"],
        answer: 2
    },
    {
        question: "Which one is a Python data type?",
        options: ["integer", "float", "string", "All of these"],
        answer: 3
    },
    {
        question: "What does RAM stand for?",
        options: [
            "Read Access Memory",
            "Random Access Memory",
            "Run All Memory",
            "Rapid Action Module"
        ],
        answer: 1
    },
    {
        question: "Which HTML tag is used to create a hyperlink?",
        options: ["<link>", "<href>", "<a>", "<url>"],
        answer: 2
    },
    {
        question: "Which operator is used for equality comparison in JavaScript?",
        options: ["=", "===", "!=", "=>"],
        answer: 2
    }
];


// Variables
let currentQuestion = 0;
let userAnswers = new Array(questions.length).fill(null);

let timeLeft = 600; // 10 minutes


// HTML Elements
const questionElement = document.getElementById("question");
const optionsElement = document.getElementById("options");

const questionNumberElement =
    document.getElementById("question-number");

const progressElement =
    document.getElementById("progress");

const timerElement =
    document.getElementById("timer");

const nextButton =
    document.getElementById("next");

const previousButton =
    document.getElementById("previous");

const submitButton =
    document.getElementById("submit");


// Display Question
function showQuestion() {

    const questionData = questions[currentQuestion];

    questionElement.textContent = questionData.question;

    questionNumberElement.textContent =
        `Question ${currentQuestion + 1} of ${questions.length}`;

    // Progress Bar
    const progress =
        ((currentQuestion + 1) / questions.length) * 100;

    progressElement.style.width = progress + "%";


    // Clear Previous Options
    optionsElement.innerHTML = "";


    // Create Options
    questionData.options.forEach((option, index) => {

        const button = document.createElement("button");

        button.textContent = option;

        button.classList.add("option");

        // Previously selected answer
        if (userAnswers[currentQuestion] === index) {
            button.classList.add("selected");
        }

        // Option Click
        button.addEventListener("click", function () {

            userAnswers[currentQuestion] = index;

            showQuestion();

        });

        optionsElement.appendChild(button);

    });


    // Previous Button
    previousButton.disabled = currentQuestion === 0;

    previousButton.style.opacity =
        currentQuestion === 0 ? "0.5" : "1";


    // Next Button
    if (currentQuestion === questions.length - 1) {

        nextButton.style.display = "none";

    } else {

        nextButton.style.display = "inline-block";

    }

}


// Next Question
nextButton.addEventListener("click", function () {

    if (currentQuestion < questions.length - 1) {

        currentQuestion++;

        showQuestion();

    }

});


// Previous Question
previousButton.addEventListener("click", function () {

    if (currentQuestion > 0) {

        currentQuestion--;

        showQuestion();

    }

});


// Calculate Result
function calculateResult() {

    let score = 0;

    for (let i = 0; i < questions.length; i++) {

        if (userAnswers[i] === questions[i].answer) {

            score++;

        }

    }

    return score;

}
// Submit Quiz
function submitQuiz(confirmUser = true) {

    if (confirmUser) {

        const confirmSubmit = confirm(
            "Are you sure you want to submit the quiz?"
        );

        if (!confirmSubmit) {
            return;
        }

    }

    clearInterval(timerInterval);

    const score = calculateResult();

    const studentData =
        document.querySelector(".quiz-box");

    const name = studentData.dataset.name;
    const roll = studentData.dataset.roll;
    const email = studentData.dataset.email;

    // Create Form
    const form = document.createElement("form");

    form.method = "POST";
    form.action = "/result";

    const data = {
        name: name,
        roll: roll,
        email: email,
        total: questions.length,
        score: score
    };

    // Add Data to Form
    for (let key in data) {

        const input = document.createElement("input");

        input.type = "hidden";
        input.name = key;
        input.value = data[key];

        form.appendChild(input);

    }

    document.body.appendChild(form);

    form.submit();

}


// Submit Button Click
submitButton.addEventListener("click", function () {

    submitQuiz(true);

});




// Timer
function startTimer() {

    timerInterval = setInterval(function () {

        timeLeft--;

        let minutes = Math.floor(timeLeft / 60);

        let seconds = timeLeft % 60;

        timerElement.textContent =
            minutes + ":" + seconds.toString().padStart(2, "0");


        // Time Warning
        if (timeLeft <= 60) {

            timerElement.style.color = "red";

        }


        // Time Over
        if (timeLeft <= 0) {

            clearInterval(timerInterval);

            alert("Time is up! Your quiz will be submitted.");

            submitQuizAutomatically();

        }

    }, 1000);

}


function submitQuizAutomatically() {

    submitQuiz(false);

}

// Start Quiz
showQuestion();

startTimer();