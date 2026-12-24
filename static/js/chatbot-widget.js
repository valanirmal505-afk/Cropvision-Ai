
document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.getElementById("cv-chat-toggle");
    const chatWindow = document.getElementById("cv-chat-window");
    const close = document.getElementById("cv-chat-close");
    const clear = document.getElementById("cv-chat-clear");
    const form = document.getElementById("cv-chat-form");
    const input = document.getElementById("cv-chat-input");
    const messages = document.getElementById("cv-chat-messages");
    const send = document.getElementById("cv-chat-send");
    const mic = document.getElementById("cv-chat-mic");
    const status = document.getElementById("cv-chat-status");

    const languageButtons = document.querySelectorAll("[data-cv-lang]");

    if (!toggle || !chatWindow) {
        console.error("Chatbot HTML elements are missing.");
        return;
    }

    // LANGUAGE
    let selectedLanguage = "en";

    function setStatus(text) {
        if (status) status.textContent = text;
    }

    function updateLanguageButtons() {
        languageButtons.forEach(button => {
            const selected = button.dataset.cvLang === selectedLanguage;

            button.classList.toggle("active", selected);
            button.setAttribute("aria-pressed", String(selected));
        });

        document.documentElement.lang = selectedLanguage;
    }

    languageButtons.forEach(button => {
        button.addEventListener("click", () => {
            const language = button.dataset.cvLang;

            if (!["en", "gu"].includes(language)) return;

            selectedLanguage = language;
            updateLanguageButtons();

            setStatus(
                language === "gu"
                    ? "ગુજરાતી ભાષા પસંદ કરવામાં આવી છે."
                    : "English language selected."
            );

            setTimeout(() => setStatus(""), 2000);
        });
    });

    updateLanguageButtons();

    // OPEN CHAT
    toggle.addEventListener("click", () => {
        chatWindow.classList.remove("cv-chat-hidden");
        chatWindow.classList.add("cv-chat-visible");
        toggle.setAttribute("aria-expanded", "true");

        if (input) input.focus();
    });

    // CLOSE CHAT
    if (close) {
        close.addEventListener("click", () => {
            chatWindow.classList.remove("cv-chat-visible");
            chatWindow.classList.add("cv-chat-hidden");
            toggle.setAttribute("aria-expanded", "false");
        });
    }

    // SAFE INLINE FORMATTING
    function addInlineFormatting(parent, text) {
        const pattern = /(\*\*[^*]+\*\*|\*[^*]+\*)/g;
        const parts = text.split(pattern);

        parts.forEach(part => {
            if (
                part.startsWith("**") &&
                part.endsWith("**")
            ) {
                const strong = document.createElement("strong");
                strong.textContent = part.slice(2, -2);
                parent.appendChild(strong);

            } else if (
                part.startsWith("*") &&
                part.endsWith("*")
            ) {
                const italic = document.createElement("em");
                italic.textContent = part.slice(1, -1);
                parent.appendChild(italic);

            } else {
                parent.appendChild(document.createTextNode(part));
            }
        });
    }

    // FORMATTED AI RESPONSE
    function formatBotMessage(container, text) {
        const content = document.createElement("div");
        content.className = "cv-chat-content";

        const lines = String(text || "").replace(/\r/g, "").split("\n");

        let currentList = null;
        let currentListType = null;

        function finishList() {
            currentList = null;
            currentListType = null;
        }

        function addParagraph(line) {
            const paragraph = document.createElement("p");
            paragraph.className = "cv-chat-paragraph";

            addInlineFormatting(paragraph, line);

            content.appendChild(paragraph);
        }

        function addHeading(line, level = 3) {
            const heading = document.createElement(`h${level}`);
            heading.className = "cv-chat-heading";

            addInlineFormatting(heading, line);

            content.appendChild(heading);
        }

        function addListItem(line, type, number = null) {
            if (currentListType !== type) {
                finishList();

                currentList = document.createElement(
                    type === "number" ? "ol" : "ul"
                );

                currentList.className = "cv-chat-list";
                content.appendChild(currentList);
                currentListType = type;
            }

            const item = document.createElement("li");

            if (number !== null) {
                item.value = number;
            }

            addInlineFormatting(item, line);
            currentList.appendChild(item);
        }

        lines.forEach(rawLine => {
            const line = rawLine.trim();

            if (!line) {
                finishList();
                return;
            }

            // Markdown headings: #, ##, ###
            const markdownHeading = line.match(/^#{1,3}\s+(.+)$/);

            if (markdownHeading) {
                finishList();
                addHeading(markdownHeading[1], 3);
                return;
            }

            // Horizontal separators
            if (/^[-*_]{3,}$/.test(line)) {
                finishList();

                const divider = document.createElement("hr");
                divider.className = "cv-chat-divider";
                content.appendChild(divider);

                return;
            }

            // Bullet lists
            const bullet = line.match(/^(?:[-*•])\s+(.+)$/);

            if (bullet) {
                addListItem(bullet[1], "bullet");
                return;
            }

            // Numbered lists
            const numbered = line.match(/^(\d+)[.)]\s+(.+)$/);

            if (numbered) {
                addListItem(
                    numbered[2],
                    "number",
                    Number(numbered[1])
                );
                return;
            }

            // Bold standalone headings
            const boldHeading = line.match(/^\*\*(.+)\*\*[:：]?$/);

            if (boldHeading) {
                finishList();
                addHeading(boldHeading[1]);
                return;
            }

            finishList();
            addParagraph(line);
        });

        container.appendChild(content);
    }

    // DISPLAY MESSAGE
    function addMessage(text, sender) {
        if (!messages) return;

        const wrapper = document.createElement("div");
        wrapper.className = "cv-chat-message";

        if (sender === "user") {
            wrapper.classList.add("cv-user-message");
        } else {
            wrapper.classList.add("cv-bot-message");
        }

        const avatar = document.createElement("div");
        avatar.className = "cv-chat-avatar";
        avatar.textContent = sender === "user" ? "👨" : "🌱";

        const bubble = document.createElement("div");
        bubble.className = "cv-chat-bubble";

        if (sender === "bot") {
            formatBotMessage(bubble, text);
        } else {
            bubble.textContent = text;
        }

        wrapper.appendChild(avatar);
        wrapper.appendChild(bubble);

        messages.appendChild(wrapper);

        messages.scrollTop = messages.scrollHeight;
    }

    // SEND MESSAGE
    async function sendMessage(text) {
        text = text.trim();

        if (!text || (send && send.disabled)) return;

        addMessage(text, "user");

        if (input) input.value = "";

        setStatus(
            selectedLanguage === "gu"
                ? "CropVision AI જવાબ તૈયાર કરી રહ્યું છે..."
                : "CropVision AI is thinking..."
        );

        if (send) send.disabled = true;

        try {
            const response = await fetch("/api/chatbot", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: text,
                    language: selectedLanguage
                })
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(data.error || "Chatbot request failed.");
            }

            addMessage(data.answer, "bot");

        } catch (error) {
            console.error("Chatbot error:", error);

            addMessage(
                selectedLanguage === "gu"
                    ? "માફ કરશો! હાલમાં AI સહાયક સાથે જોડાઈ શકાતું નથી. ફરી પ્રયાસ કરો."
                    : "Sorry! I couldn't connect to CropVision AI. Please try again.",
                "bot"
            );

        } finally {
            setStatus("");

            if (send) send.disabled = false;
            if (input) input.focus();
        }
    }

    // FORM
    if (form) {
        form.addEventListener("submit", event => {
            event.preventDefault();

            if (input) sendMessage(input.value);
        });
    }

    // CLEAR CHAT
    if (clear) {
        clear.addEventListener("click", async () => {
            try {
                const response = await fetch("/api/chatbot/clear", {
                    method: "POST"
                });

                if (!response.ok) {
                    throw new Error("Unable to clear chat.");
                }

                if (messages) messages.innerHTML = "";

                setStatus("");

            } catch (error) {
                console.error(error);
                setStatus("Unable to clear conversation.");
            }
        });
    }

    // MICROPHONE
    if (mic) {
        const SpeechRecognition =
            window.SpeechRecognition ||
            window.webkitSpeechRecognition;

        if (SpeechRecognition) {
            const recognition = new SpeechRecognition();

            recognition.interimResults = false;
            recognition.continuous = false;

            mic.addEventListener("click", () => {
                recognition.lang =
                    selectedLanguage === "gu" ? "gu-IN" : "en-IN";

                try {
                    recognition.start();

                    setStatus(
                        selectedLanguage === "gu"
                            ? "સાંભળી રહ્યું છે..."
                            : "Listening..."
                    );
                } catch (error) {
                    console.error(error);
                    setStatus("Microphone is already active.");
                }
            });

            recognition.onresult = event => {
                if (input) {
                    input.value = event.results[0][0].transcript;
                }

                setStatus(
                    selectedLanguage === "gu"
                        ? "અવાજ પ્રાપ્ત થયો."
                        : "Voice captured."
                );
            };

            recognition.onerror = () => {
                setStatus(
                    selectedLanguage === "gu"
                        ? "માઇક્રોફોન ઉપલબ્ધ નથી."
                        : "Microphone unavailable."
                );
            };

            recognition.onend = () => {
                setTimeout(() => setStatus(""), 1500);
            };

        } else {
            mic.disabled = true;
            mic.title = "Speech recognition is not supported.";
        }
    }

    console.log("CropVision AI formatted chatbot loaded.");
});
