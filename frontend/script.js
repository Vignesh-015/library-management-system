const queryInput = document.getElementById('query-input');
const searchBtn = document.getElementById('search-btn');
const loadingDiv = document.getElementById('loading');
const resultsArea = document.getElementById('results-area');
const aiText = document.getElementById('ai-text');
const bookCardsContainer = document.getElementById('book-cards');

// Add Book Elements
const newTitleInput = document.getElementById('new-title');
const newAuthorInput = document.getElementById('new-author');
const newDescInput = document.getElementById('new-desc');
const addBtn = document.getElementById('add-btn');
const addStatus = document.getElementById('add-status');

async function performSearch() {
    const query = queryInput.value.trim();
    if (!query) return;

    // Clear previous results
    resultsArea.classList.add('hidden');
    bookCardsContainer.innerHTML = '';
    aiText.textContent = '';
    loadingDiv.classList.remove('hidden');
    loadingDiv.textContent = "Checking the library archives...";

    try {
        const response = await fetch('/api/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query: query })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Show answer
        aiText.textContent = data.answer;

        // Show sources
        if (data.results && data.results.length > 0) {
            data.results.forEach(book => {
                const card = document.createElement('div');
                card.className = 'book-card';
                card.innerHTML = `
                    <div class="book-title">${book.title}</div>
                    <div class="book-author">by ${book.author}</div>
                    <div class="book-desc">${book.description}</div>
                `;
                bookCardsContainer.appendChild(card);
            });
        }

        resultsArea.classList.remove('hidden');
    } catch (error) {
        console.error("Search failed:", error);
        aiText.textContent = "Sorry, I encountered an error while searching the library.";
        resultsArea.classList.remove('hidden');
    } finally {
        loadingDiv.classList.add('hidden');
    }
}

async function addBook() {
    const title = newTitleInput.value.trim();
    const author = newAuthorInput.value.trim();
    const description = newDescInput.value.trim();

    if (!title || !description) {
        showStatus("Title and Description are required.", "error");
        return;
    }

    addBtn.disabled = true;
    addBtn.textContent = "Adding...";

    try {
        const response = await fetch('/api/add', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title, author, description })
        });

        if (!response.ok) throw new Error();

        showStatus("Book added successfully!", "success");
        // Clear form
        newTitleInput.value = '';
        newAuthorInput.value = '';
        newDescInput.value = '';
    } catch (error) {
        showStatus("Failed to add book.", "error");
    } finally {
        addBtn.disabled = false;
        addBtn.textContent = "Add to Library";
    }
}

function showStatus(msg, type) {
    addStatus.textContent = msg;
    addStatus.className = type;
    addStatus.classList.remove('hidden');
    setTimeout(() => {
        addStatus.classList.add('hidden');
    }, 3000);
}

searchBtn.addEventListener('click', performSearch);
queryInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') performSearch();
});
addBtn.addEventListener('click', addBook);
