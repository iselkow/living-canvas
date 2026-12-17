// Reusable multiple-choice quiz widget.
//
// Markup:
//   <div class="quiz" data-answer="2">
//     <p class="q">Question text</p>
//     <div class="options"><button>a</button><button>b</button><button>c</button></div>
//     <p class="why">Explanation shown after answering.</p>
//   </div>
//
// data-answer is the 0-based index of the correct button. The learner gets
// one try; the correct option is then revealed along with the explanation.
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".quiz").forEach((quiz) => {
    const answer = Number(quiz.dataset.answer);
    const buttons = [...quiz.querySelectorAll(".options button")];
    buttons.forEach((btn, i) => {
      btn.addEventListener("click", () => {
        if (quiz.classList.contains("answered")) return;
        quiz.classList.add("answered");
        if (i !== answer) btn.classList.add("wrong");
        buttons[answer].classList.add("correct");
        buttons.forEach((b) => (b.disabled = true));
      });
    });
  });
});
