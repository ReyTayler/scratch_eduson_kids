const classroom = (() => {
  const svgNamespace = 'http://www.w3.org/2000/svg';
  const interactionBySlide = new WeakMap();

  function button(label, className) {
    const control = document.createElement('button');
    control.type = 'button';
    control.className = className;
    control.textContent = label;
    return control;
  }

  function prepareReveal(slide, target, prefix, announcement) {
    const key = target.dataset.tap;
    const content = [...slide.querySelectorAll('[data-show],[data-hide]')]
      .filter(element => element.dataset.show === key || element.dataset.hide === key);
    const answers = content.filter(element => element.dataset.show === key);
    const question = target.querySelector('p,div,text:not([data-hide] text)');
    let control = target;

    if (target.namespaceURI === svgNamespace) {
      const drawing = target.ownerSVGElement;
      if (drawing.getAttribute('role') === 'img') drawing.setAttribute('role', 'group');
      const face = target.querySelector(':scope > rect');
      const overlay = document.createElementNS(svgNamespace, 'foreignObject');
      for (const name of ['x', 'y', 'width', 'height']) {
        overlay.setAttribute(name, face.getAttribute(name));
      }
      overlay.classList.add('reveal-svg-control');
      control = button('', 'reveal-hit-area');
      overlay.append(control);
      target.append(overlay);
      target.querySelectorAll('text').forEach(label => {
        if (label.textContent.trim() === 'Нажмите') label.textContent = 'Показать';
      });
    } else if (target.tagName !== 'BUTTON') {
      target.classList.add('reveal-card');
      control = button('Показать ответ', 'tap-chip reveal-card-button');
      const oldLabel = target.querySelector('.tap-chip');
      if (oldLabel) oldLabel.replaceWith(control);
    }

    const subject = question?.childNodes[0]?.textContent.trim();
    const label = control.textContent.trim() || 'Показать ответ';
    if (subject && control !== target) control.setAttribute('aria-label', label + ' — ' + subject);
    if (!control.textContent.trim() && !subject) control.setAttribute('aria-label', label);
    answers.forEach((answer, index) => { answer.id ||= prefix + '-' + index; });
    if (answers.length) control.setAttribute('aria-controls', answers.map(answer => answer.id).join(' '));

    function setExpanded(open) {
      target.classList.toggle('opened', open);
      content.forEach(element => element.classList.toggle('on', open));
      control.setAttribute('aria-expanded', String(open));
      if (target.namespaceURI !== svgNamespace) {
        control.textContent = open ? 'Скрыть ответ' : label;
      }
      if (subject && control !== target) {
        control.setAttribute('aria-label', (open ? 'Скрыть ответ' : label) + ' — ' + subject);
      }
    }

    setExpanded(false);
    control.addEventListener('click', () => {
      const open = !target.classList.contains('opened');
      setExpanded(open);
      announcement.textContent = open ? answers.map(answer => {
        const lines = [...answer.querySelectorAll('text')].map(line => line.textContent.trim());
        return lines.length ? lines.join(' ') : answer.textContent.trim();
      }).join(' ') : '';
    });
    return () => setExpanded(false);
  }

  function resetQuiz(quiz) {
    quiz.classList.remove('done');
    quiz.querySelectorAll('.qz-opt').forEach(option => {
      option.classList.remove('is-ok', 'is-no');
      option.removeAttribute('aria-disabled');
    });
    quiz.querySelector('.qz-fb')?.classList.remove('show');
  }

  function prepare(slides) {
    slides.forEach((slide, slideIndex) => {
      const quizzes = [...slide.querySelectorAll('.qz')];
      const targets = [...slide.querySelectorAll('.tap[data-tap]')];
      const announcement = document.createElement('span');
      announcement.className = 'classroom-announcement';
      announcement.setAttribute('role', 'status');
      if (targets.length) slide.append(announcement);
      const reveals = targets.map((target, index) =>
        prepareReveal(slide, target, 'reveal-' + (slideIndex + 1) + '-' + (index + 1), announcement)
      );
      function resetReveals() {
        reveals.forEach(reset => reset());
        announcement.textContent = '';
      }
      if (!quizzes.length) {
        interactionBySlide.set(slide, resetReveals);
        return;
      }

      const bar = document.createElement('div');
      bar.className = 'classroom-actions';
      const status = document.createElement('span');
      status.className = 'classroom-feedback';
      status.setAttribute('role', 'status');
      const retry = button('Заново', 'classroom-reset');
      retry.hidden = true;
      bar.append(status, retry);
      slide.append(bar);

      function resetQuizzes() {
        quizzes.forEach(resetQuiz);
        status.textContent = '';
        delete status.dataset.result;
        retry.hidden = true;
      }

      retry.addEventListener('click', () => {
        slide.querySelector('.qz-opt').focus();
        resetQuizzes();
      });

      quizzes.forEach(quiz => {
        const options = [...quiz.querySelectorAll('.qz-opt')];
        const feedback = quiz.querySelector('.qz-fb');
        if (feedback) feedback.removeAttribute('aria-live');
        options.forEach(option => option.addEventListener('click', () => {
          if (quiz.classList.contains('done')) return;
          const correct = option.hasAttribute('data-ok');
          options.forEach(choice => {
            choice.classList.remove('is-ok', 'is-no');
            if (correct) choice.setAttribute('aria-disabled', 'true');
          });
          option.classList.add(correct ? 'is-ok' : 'is-no');
          quiz.classList.toggle('done', correct);
          feedback?.classList.toggle('show', correct);
          const explanation = quiz.dataset.explanation || feedback?.textContent.trim();
          status.dataset.result = correct ? 'correct' : 'wrong';
          status.textContent = correct
            ? 'Верно.' + (explanation ? ' ' + explanation : '')
            : 'Попробуйте ещё раз.';
          status.classList.toggle('classroom-feedback-inline', correct && !!feedback);
          retry.hidden = false;
        }));
      });
      interactionBySlide.set(slide, () => {
        resetQuizzes();
        resetReveals();
      });
    });
  }

  return {prepare, reset: slide => interactionBySlide.get(slide)?.()};
})();
