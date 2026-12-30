(() => {
  const STORAGE_KEY = "erp_is336_quiz_state_v2";
  const LEGACY_KEY = "erp_is336_quiz_state_v1";
  const LETTERS = ["A", "B", "C", "D"];

  let ALL_QUESTIONS = [];
  let META = {};
  let ESSAY_DATA = { groups: [], items: [] };
  let userState = loadState();

  // Active quiz session state
  let session = null;
  let timerInterval = null;

  // Essay view state
  let activeEssayGroup = "ALL";
  let essaySearchQuery = "";
  let revealedEssayIds = new Set();

  const $ = (id) => document.getElementById(id);

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem(LEGACY_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        return {
          mistakes: parsed.mistakes || {},
          topicStats: parsed.topicStats || {},
          masteredEssays: parsed.masteredEssays || {},
          totalAnswered: parsed.totalAnswered || 0,
          totalCorrect: parsed.totalCorrect || 0,
          theme: parsed.theme || "dark",
        };
      }
    } catch (_) {}
    return {
      mistakes: {},
      topicStats: {},
      masteredEssays: {},
      totalAnswered: 0,
      totalCorrect: 0,
      theme: "dark",
    };
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(userState));
    } catch (_) {}
  }

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", userState.theme);
    $("btnTheme").textContent = userState.theme === "dark" ? "☀️ Sáng" : "🌙 Tối";
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function prepareQuestions(list) {
    const doShuffleOpts = $("chkShuffleOptions").checked;
    return list.map((q) => {
      const pairs = q.options.map((text, idx) => ({ text, isCorrect: idx === q.answer }));
      const finalPairs = doShuffleOpts ? shuffle(pairs) : pairs;
      return {
        ...q,
        displayOptions: finalPairs.map((p) => p.text),
        correctDisplayIdx: finalPairs.findIndex((p) => p.isCorrect),
      };
    });
  }

  function recordOutcome(q, isCorrect) {
    userState.totalAnswered += 1;
    if (isCorrect) userState.totalCorrect += 1;

    const tKey = String(q.topic);
    if (!userState.topicStats[tKey]) userState.topicStats[tKey] = { right: 0, total: 0 };
    userState.topicStats[tKey].total += 1;
    if (isCorrect) userState.topicStats[tKey].right += 1;

    if (!isCorrect) {
      const prev = userState.mistakes[q.id] || { wrongCount: 0, streak: 0 };
      userState.mistakes[q.id] = { wrongCount: prev.wrongCount + 1, streak: 0 };
    } else if (userState.mistakes[q.id]) {
      userState.mistakes[q.id].streak += 1;
      if (userState.mistakes[q.id].streak >= 2) {
        delete userState.mistakes[q.id];
      }
    }
    saveState();
  }

  function showView(viewId) {
    ["viewDashboard", "viewQuiz", "viewResult", "viewEssays"].forEach((id) => {
      $(id).classList.toggle("hidden", id !== viewId);
    });
    $("btnHome").classList.toggle("hidden", viewId === "viewDashboard");
    $("btnNavEssays").classList.toggle("hidden", viewId === "viewEssays");

    if (viewId === "viewDashboard") {
      stopTimer();
      renderDashboard();
    } else if (viewId === "viewEssays") {
      stopTimer();
      renderEssays();
    }
  }

  function renderDashboard() {
    const validIds = new Set(ALL_QUESTIONS.map((q) => q.id));
    const mistakeIds = Object.keys(userState.mistakes).filter((id) => validIds.has(id));
    const pastExams = ALL_QUESTIONS.filter((q) => q.isPastExam);
    const curated = ALL_QUESTIONS.filter((q) => q.id.startsWith("DC-"));
    const totalEssays = ESSAY_DATA.items.length;
    const masteredCount = ESSAY_DATA.items.filter((e) => userState.masteredEssays[e.id]).length;

    $("heroTotalText").textContent = ALL_QUESTIONS.length;
    $("statTotalBank").textContent = ALL_QUESTIONS.length;
    $("statAnswered").textContent = userState.totalAnswered;
    $("statMistakes").textContent = mistakeIds.length;
    $("mistakeCountBadge").textContent = mistakeIds.length;
    $("pastExamCountBadge").textContent = pastExams.length;
    $("curatedCountBadge").textContent = curated.length;
    $("topEssayCount").textContent = totalEssays;
    $("essayMasteredBadge").textContent = `${masteredCount}/${totalEssays}`;

    const acc = userState.totalAnswered
      ? Math.round((userState.totalCorrect / userState.totalAnswered) * 100)
      : 0;
    $("statAccuracy").textContent = `${acc}%`;

    $("btnStartMistakes").disabled = mistakeIds.length === 0;
    $("btnStartPastExam").disabled = pastExams.length === 0;
    $("btnStartCurated").disabled = curated.length === 0;

    const grid = $("topicCardsGrid");
    grid.innerHTML = "";
    const topics = META.topics || {};
    Object.keys(topics)
      .sort((a, b) => Number(a) - Number(b))
      .forEach((tKey) => {
        const tNum = Number(tKey);
        const count = ALL_QUESTIONS.filter((q) => q.topic === tNum).length;
        const st = userState.topicStats[tKey] || { right: 0, total: 0 };
        const pct = st.total ? Math.round((st.right / st.total) * 100) : 0;

        const card = document.createElement("div");
        card.className = "card topic-card";
        card.innerHTML = `
          <div>
            <div class="topic-title">${escapeHtml(topics[tKey])}</div>
            <div class="muted small">${count} câu hỏi • Độ chính xác: <strong>${pct}%</strong> (${st.right}/${st.total})</div>
            <div class="topic-bar-bg"><div class="topic-bar-fill" style="width:${pct}%"></div></div>
          </div>
          <div class="topic-actions">
            ${count > 25 ? `<button class="btn btn-primary btn-xs" data-topic="${tNum}" data-limit="25">Luyện 25 câu</button>` : ""}
            <button class="btn ${count > 25 ? "btn-ghost" : "btn-primary"} btn-xs" data-topic="${tNum}" data-limit="999">Cày toàn bộ (${count})</button>
          </div>
        `;
        grid.appendChild(card);
      });

    grid.querySelectorAll("button[data-topic]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const topicId = Number(btn.dataset.topic);
        const limit = Number(btn.dataset.limit);
        const pool = shuffle(ALL_QUESTIONS.filter((q) => q.topic === topicId)).slice(0, limit);
        startSession({
          mode: "practice",
          label: `${META.topics[String(topicId)]} (${pool.length} câu)`,
          questions: pool,
          timedMinutes: 0,
          instantCheck: true,
        });
      });
    });
  }

  function buildMock35() {
    // Balanced 35-question exam across 5 topics, prioritizing past exams & curated AI/Odoo/BPMN
    const quotas = { 1: 6, 2: 5, 3: 9, 4: 8, 5: 7 }; // sum = 35
    const selected = [];
    const usedIds = new Set();

    Object.entries(quotas).forEach(([tKey, quota]) => {
      const tNum = Number(tKey);
      const past = shuffle(ALL_QUESTIONS.filter((q) => q.topic === tNum && q.isPastExam));
      const curated = shuffle(ALL_QUESTIONS.filter((q) => q.topic === tNum && q.id.startsWith("DC-")));
      const bank = shuffle(
        ALL_QUESTIONS.filter((q) => q.topic === tNum && !q.isPastExam && !q.id.startsWith("DC-"))
      );

      const pick = [
        ...past.slice(0, Math.min(2, past.length)),
        ...curated.slice(0, Math.min(3, curated.length)),
      ];
      const needMore = Math.max(0, quota - pick.length);
      pick.push(...bank.slice(0, needMore));

      pick.forEach((q) => {
        if (!usedIds.has(q.id) && pick.length >= 0) {
          usedIds.add(q.id);
          selected.push(q);
        }
      });
    });

    if (selected.length < 35) {
      const rest = shuffle(ALL_QUESTIONS.filter((q) => !usedIds.has(q.id)));
      selected.push(...rest.slice(0, 35 - selected.length));
    }
    return shuffle(selected).slice(0, 35);
  }

  function startSession({ mode, label, questions, timedMinutes, instantCheck }) {
    if (!questions.length) return;
    stopTimer();
    session = {
      mode,
      label,
      questions: prepareQuestions(questions),
      answers: {},
      recorded: {},
      currentIdx: 0,
      instantCheck,
      startedAt: Date.now(),
      remainingSec: timedMinutes * 60,
      isTimed: timedMinutes > 0,
    };

    $("quizModeBadge").textContent = label;
    $("quizTimer").classList.toggle("hidden", !session.isTimed);
    $("quizTimer").classList.remove("urgent");

    if (session.isTimed) {
      updateTimerDisplay();
      timerInterval = setInterval(() => {
        session.remainingSec -= 1;
        updateTimerDisplay();
        if (session.remainingSec <= 0) {
          stopTimer();
          finishSession();
        }
      }, 1000);
    }

    showView("viewQuiz");
    renderCurrentQuestion();
    renderNavigator();
  }

  function stopTimer() {
    if (timerInterval) {
      clearInterval(timerInterval);
      timerInterval = null;
    }
  }

  function updateTimerDisplay() {
    const s = Math.max(0, session.remainingSec);
    const mm = String(Math.floor(s / 60)).padStart(2, "0");
    const ss = String(s % 60).padStart(2, "0");
    $("quizTimer").textContent = `${mm}:${ss}`;
    if (s <= 300) $("quizTimer").classList.add("urgent");
  }

  function renderCurrentQuestion() {
    const idx = session.currentIdx;
    const q = session.questions[idx];
    const chosen = session.answers[idx];
    const hasAnswered = chosen !== undefined;

    $("quizProgressText").textContent = `Câu ${idx + 1} / ${session.questions.length}`;
    $("qTopicTag").textContent = q.topicName || `Mảng ${q.topic}`;
    $("qSourceTag").textContent = q.source || "Ngân hàng UIT";
    $("qIdTag").textContent = q.id;

    const refEl = $("qRefTag");
    if (q.examRef) {
      refEl.textContent = q.examRef;
      refEl.classList.remove("hidden");
    } else {
      refEl.classList.add("hidden");
    }

    $("qText").textContent = q.question;

    const listEl = $("optionsList");
    listEl.innerHTML = "";
    q.displayOptions.forEach((optText, oIdx) => {
      const btn = document.createElement("button");
      btn.className = "option-btn";
      btn.innerHTML = `<span class="option-letter">${LETTERS[oIdx]}</span><span>${escapeHtml(optText)}</span>`;

      if (session.instantCheck && hasAnswered) {
        btn.disabled = true;
        if (oIdx === q.correctDisplayIdx) btn.classList.add("correct");
        else if (oIdx === chosen) btn.classList.add("wrong");
      } else if (oIdx === chosen) {
        btn.classList.add("selected");
      }

      btn.addEventListener("click", () => selectOption(oIdx));
      listEl.appendChild(btn);
    });

    const fb = $("instantFeedback");
    if (session.instantCheck && hasAnswered) {
      const ok = chosen === q.correctDisplayIdx;
      fb.classList.remove("hidden", "ok", "err");
      fb.classList.add(ok ? "ok" : "err");
      const title = ok
        ? "✓ Chính xác! Bạn đã nắm chắc ý này."
        : `✕ Chưa đúng. Đáp án đúng là ${LETTERS[q.correctDisplayIdx]}: ${q.displayOptions[q.correctDisplayIdx]} (đã lưu vào Sổ tay câu sai).`;
      const expHtml = q.explanation
        ? `<div class="feedback-exp"><strong>Giải thích:</strong> ${escapeHtml(q.explanation)}</div>`
        : "";
      fb.innerHTML = `<div class="feedback-title">${escapeHtml(title)}</div>${expHtml}`;
    } else {
      fb.classList.add("hidden");
    }

    $("btnPrev").disabled = idx === 0;
    $("btnNext").textContent =
      idx === session.questions.length - 1 ? "Hoàn thành & Xem kết quả →" : "Câu tiếp theo →";
  }

  function selectOption(oIdx) {
    const idx = session.currentIdx;
    if (session.instantCheck && session.answers[idx] !== undefined) return;
    session.answers[idx] = oIdx;

    if (session.instantCheck && !session.recorded[idx]) {
      const q = session.questions[idx];
      const ok = oIdx === q.correctDisplayIdx;
      recordOutcome(q, ok);
      session.recorded[idx] = true;
    }

    renderCurrentQuestion();
    renderNavigator();
  }

  function renderNavigator() {
    const grid = $("questionGrid");
    grid.innerHTML = "";
    const answeredCount = Object.keys(session.answers).length;
    $("navSummary").textContent = `Đã chọn: ${answeredCount}/${session.questions.length}`;

    session.questions.forEach((q, idx) => {
      const b = document.createElement("button");
      b.className = "q-num";
      b.textContent = idx + 1;
      if (idx === session.currentIdx) b.classList.add("current");

      const chosen = session.answers[idx];
      if (chosen !== undefined) {
        if (session.instantCheck) {
          b.classList.add(chosen === q.correctDisplayIdx ? "correct" : "wrong");
        } else {
          b.classList.add("answered");
        }
      }
      b.addEventListener("click", () => {
        session.currentIdx = idx;
        renderCurrentQuestion();
        renderNavigator();
      });
      grid.appendChild(b);
    });
  }

  function finishSession() {
    stopTimer();
    let correct = 0;
    const wrongList = [];

    session.questions.forEach((q, idx) => {
      const chosen = session.answers[idx];
      const ok = chosen === q.correctDisplayIdx;
      if (ok) correct += 1;
      else wrongList.push(q);

      if (!session.recorded[idx]) {
        recordOutcome(q, ok);
        session.recorded[idx] = true;
      }
    });

    const total = session.questions.length;
    const score10 = ((correct / total) * 10).toFixed(2);
    const score7 = ((correct / total) * 7).toFixed(2);
    const elapsedSec = Math.max(1, Math.floor((Date.now() - session.startedAt) / 1000));
    const mm = String(Math.floor(elapsedSec / 60)).padStart(2, "0");
    const ss = String(elapsedSec % 60).padStart(2, "0");

    $("resModeLabel").textContent = session.label;
    $("resScore10").textContent = score10;
    $("resScore7").textContent = `${score7} / 7.0`;
    $("resCorrectCount").textContent = correct;
    $("resTotalCount").textContent = total;
    $("resTimeUsed").textContent = `${mm}:${ss}`;

    const pct = (correct / total) * 100;
    let verdict = "";
    if (pct >= 94) verdict = "🏆 XUẤT SẮC! Bạn đang ở phong độ 10/10 — sẵn sàng vào phòng thi!";
    else if (pct >= 85) verdict = "🔥 Rất tốt! Chỉ cần vá nốt vài câu sai bên dưới là khóa chặt điểm A+.";
    else if (pct >= 70) verdict = "👍 Khá ổn, nhưng cần cày lại Sổ tay câu sai để tránh mất điểm oan.";
    else verdict = "⚠️ Cần đọc kỹ lại 5 file tóm tắt Mảng Đề Cương rồi luyện lại từng mảng nhé!";
    $("resVerdict").textContent = verdict;

    session.lastWrongQuestions = wrongList;
    $("btnRetryMistakesFromResult").disabled = wrongList.length === 0;

    renderReviewList("wrong");
    showView("viewResult");
  }

  function renderReviewList(filter) {
    document.querySelectorAll("[data-review-filter]").forEach((btn) => {
      const active = btn.dataset.reviewFilter === filter;
      btn.classList.toggle("btn-secondary", active);
      btn.classList.toggle("btn-ghost", !active);
    });

    const container = $("reviewList");
    container.innerHTML = "";
    let shown = 0;

    session.questions.forEach((q, idx) => {
      const chosen = session.answers[idx];
      const ok = chosen === q.correctDisplayIdx;
      if (filter === "wrong" && ok) return;
      shown += 1;

      const item = document.createElement("div");
      item.className = `review-item ${ok ? "ok" : "err"}`;
      const yourAns =
        chosen === undefined
          ? "<em>Chưa chọn</em>"
          : `${LETTERS[chosen]}. ${escapeHtml(q.displayOptions[chosen])}`;
      const rightAns = `${LETTERS[q.correctDisplayIdx]}. ${escapeHtml(
        q.displayOptions[q.correctDisplayIdx]
      )}`;
      const expHtml = q.explanation
        ? `<div class="review-exp"><strong>Giải thích:</strong> ${escapeHtml(q.explanation)}</div>`
        : "";

      item.innerHTML = `
        <div class="review-q">Câu ${idx + 1} [${escapeHtml(q.examRef || q.topicName || "Mảng " + q.topic)}]: ${escapeHtml(q.question)}</div>
        <div class="review-ans"><strong>Bạn chọn:</strong> <span class="${ok ? "text-success" : "text-danger"}">${yourAns}</span></div>
        ${!ok ? `<div class="review-ans"><strong>Đáp án đúng:</strong> <span class="text-success">${rightAns}</span></div>` : ""}
        ${expHtml}
      `;
      container.appendChild(item);
    });

    if (shown === 0) {
      container.innerHTML = `<p class="text-success" style="font-weight:700;">🎉 Không có câu nào sai! Tuyệt đối 100%!</p>`;
    }
  }

  // ---------------- ESSAYS & AI PREDICTIONS ----------------
  function getFilteredEssays() {
    const q = essaySearchQuery.trim().toLowerCase();
    return ESSAY_DATA.items.filter((item) => {
      if (activeEssayGroup !== "ALL" && item.group !== activeEssayGroup) return false;
      if (!q) return true;
      const hay = [item.title, item.question, item.badge, ...(item.answerBullets || [])]
        .join(" ")
        .toLowerCase();
      return hay.includes(q);
    });
  }

  function renderEssays() {
    const items = ESSAY_DATA.items;
    const masteredCount = items.filter((e) => userState.masteredEssays[e.id]).length;
    const pct = items.length ? Math.round((masteredCount / items.length) * 100) : 0;

    $("essayProgressText").textContent = `${masteredCount} / ${items.length}`;
    $("essayProgressBar").style.width = `${pct}%`;

    const pillsEl = $("essayGroupPills");
    pillsEl.innerHTML = "";
    const allGroups = [{ id: "ALL", name: `Tất cả (${items.length})` }].concat(
      ESSAY_DATA.groups.map((g) => ({
        id: g.id,
        name: `${g.name} (${items.filter((i) => i.group === g.id).length})`,
      }))
    );

    allGroups.forEach((g) => {
      const btn = document.createElement("button");
      btn.className = `group-pill ${activeEssayGroup === g.id ? "active" : ""}`;
      btn.textContent = g.name;
      btn.addEventListener("click", () => {
        activeEssayGroup = g.id;
        renderEssays();
      });
      pillsEl.appendChild(btn);
    });

    const filtered = getFilteredEssays();
    const listEl = $("essayList");
    listEl.innerHTML = "";

    if (!filtered.length) {
      listEl.innerHTML = `<div class="card muted">Không tìm thấy câu tự luận phù hợp với từ khóa "<strong>${escapeHtml(essaySearchQuery)}</strong>".</div>`;
      return;
    }

    filtered.forEach((item) => {
      const isMastered = !!userState.masteredEssays[item.id];
      const isRevealed = revealedEssayIds.has(item.id);
      const card = document.createElement("article");
      card.className = `card essay-card ${isMastered ? "mastered" : ""}`;
      card.innerHTML = `
        <div class="essay-card-top">
          <div style="flex:1; min-width: 240px;">
            <div class="essay-badges">
              <span class="tag ${item.group === "PRED" ? "tag-warn" : ""}">${escapeHtml(item.badge)}</span>
              ${isMastered ? `<span class="tag" style="background:var(--success-bg);color:var(--success);">✓ Đã thuộc</span>` : ""}
            </div>
            <h3 class="essay-title">${escapeHtml(item.title)}</h3>
            <p class="essay-q">${escapeHtml(item.question)}</p>
          </div>
        </div>
        <div class="essay-actions">
          <button class="btn btn-xs ${isRevealed ? "btn-ghost" : "btn-primary"}" data-toggle-essay="${item.id}">
            ${isRevealed ? "🙈 Ẩn đáp án" : "👁 Hiện đáp án gợi ý"}
          </button>
          <button class="btn btn-xs ${isMastered ? "btn-success" : "btn-ghost"}" data-master-essay="${item.id}">
            ${isMastered ? "✓ Đã thuộc lòng" : "○ Đánh dấu đã thuộc"}
          </button>
        </div>
        ${
          isRevealed
            ? `<div class="essay-answer">
                <ul>${(item.answerBullets || []).map((b) => `<li>${escapeHtml(b)}</li>`).join("")}</ul>
              </div>`
            : ""
        }
      `;
      listEl.appendChild(card);
    });

    listEl.querySelectorAll("[data-toggle-essay]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.toggleEssay;
        if (revealedEssayIds.has(id)) revealedEssayIds.delete(id);
        else revealedEssayIds.add(id);
        renderEssays();
      });
    });

    listEl.querySelectorAll("[data-master-essay]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.masterEssay;
        if (userState.masteredEssays[id]) delete userState.masteredEssays[id];
        else userState.masteredEssays[id] = true;
        saveState();
        renderEssays();
      });
    });
  }

  function bindEvents() {
    $("btnTheme").addEventListener("click", () => {
      userState.theme = userState.theme === "dark" ? "light" : "dark";
      saveState();
      applyTheme();
    });

    $("btnHome").addEventListener("click", () => showView("viewDashboard"));
    $("btnBackDashboard").addEventListener("click", () => showView("viewDashboard"));
    $("btnNavEssays").addEventListener("click", () => showView("viewEssays"));
    $("btnOpenEssaysHero").addEventListener("click", () => {
      activeEssayGroup = "PRED";
      showView("viewEssays");
    });

    $("btnStartMock35").addEventListener("click", () => {
      startSession({
        mode: "exam",
        label: "Thi thử chuẩn UIT (35 câu – 75 phút)",
        questions: buildMock35(),
        timedMinutes: 75,
        instantCheck: false,
      });
    });

    $("btnStartPastExam").addEventListener("click", () => {
      const pool = shuffle(ALL_QUESTIONS.filter((q) => q.isPastExam));
      startSession({
        mode: "practice",
        label: `Đề thi thật UIT 2020–2022 (${pool.length} câu)`,
        questions: pool,
        timedMinutes: 0,
        instantCheck: true,
      });
    });

    $("btnStartCurated").addEventListener("click", () => {
      const curated = shuffle(ALL_QUESTIONS.filter((q) => q.id.startsWith("DC-")));
      startSession({
        mode: "practice",
        label: `Trọng tâm Đề cương, AI & Odoo 20 (${curated.length} câu)`,
        questions: curated,
        timedMinutes: 0,
        instantCheck: true,
      });
    });

    $("btnStartMistakes").addEventListener("click", () => {
      const ids = new Set(Object.keys(userState.mistakes));
      const pool = shuffle(ALL_QUESTIONS.filter((q) => ids.has(q.id)));
      startSession({
        mode: "mistakes",
        label: `Sổ tay câu sai (${pool.length} câu — Đúng 2 lần liên tiếp sẽ gỡ)`,
        questions: pool,
        timedMinutes: 0,
        instantCheck: true,
      });
    });

    $("btnResetStats").addEventListener("click", () => {
      if (confirm("Đặt lại toàn bộ thống kê, Sổ tay câu sai và tiến độ Tự luận?")) {
        userState = {
          mistakes: {},
          topicStats: {},
          masteredEssays: {},
          totalAnswered: 0,
          totalCorrect: 0,
          theme: userState.theme,
        };
        saveState();
        renderDashboard();
      }
    });

    $("btnPrev").addEventListener("click", () => {
      if (session.currentIdx > 0) {
        session.currentIdx -= 1;
        renderCurrentQuestion();
        renderNavigator();
      }
    });

    $("btnNext").addEventListener("click", () => {
      if (session.currentIdx < session.questions.length - 1) {
        session.currentIdx += 1;
        renderCurrentQuestion();
        renderNavigator();
      } else {
        finishSession();
      }
    });

    $("btnSubmitExam").addEventListener("click", () => finishSession());

    $("btnRetryMistakesFromResult").addEventListener("click", () => {
      const list = session.lastWrongQuestions || [];
      if (!list.length) return;
      startSession({
        mode: "mistakes",
        label: `Ôn lại ${list.length} câu vừa sai`,
        questions: shuffle(list),
        timedMinutes: 0,
        instantCheck: true,
      });
    });

    document.querySelectorAll("[data-review-filter]").forEach((btn) => {
      btn.addEventListener("click", () => renderReviewList(btn.dataset.reviewFilter));
    });

    $("essaySearchInput").addEventListener("input", (e) => {
      essaySearchQuery = e.target.value;
      renderEssays();
    });

    $("btnEssayShowAll").addEventListener("click", () => {
      getFilteredEssays().forEach((e) => revealedEssayIds.add(e.id));
      renderEssays();
    });

    $("btnEssayHideAll").addEventListener("click", () => {
      getFilteredEssays().forEach((e) => revealedEssayIds.delete(e.id));
      renderEssays();
    });
  }

  async function init() {
    applyTheme();
    bindEvents();

    if (window.ERP_ESSAY_DATA && Array.isArray(window.ERP_ESSAY_DATA.items)) {
      ESSAY_DATA = window.ERP_ESSAY_DATA;
    }

    if (window.ERP_QUIZ_DATA && Array.isArray(window.ERP_QUIZ_DATA.questions)) {
      META = window.ERP_QUIZ_DATA.meta || {};
      ALL_QUESTIONS = window.ERP_QUIZ_DATA.questions;
    } else {
      try {
        const res = await fetch("data/questions.json");
        const data = await res.json();
        META = data.meta || {};
        ALL_QUESTIONS = data.questions || [];
      } catch (e) {
        alert("Không tải được dữ liệu câu hỏi. Hãy đảm bảo file data/questions.js tồn tại.");
        return;
      }
    }

    renderDashboard();
  }

  init();
})();
