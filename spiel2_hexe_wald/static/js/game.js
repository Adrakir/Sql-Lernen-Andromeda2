// ==============================================
// Maja & Sophie: SQL-Wald Spiel JavaScript
// ==============================================

let currentChapter = 1;
let gameData = null;
let totalChapters = 40;

// ==============================================
// INITIALISIERUNG
// ==============================================

document.addEventListener('DOMContentLoaded', function() {
    console.log('Maja & Sophie SQL-Wald Spiel gestartet');
    
    // Wenn wir auf der Spielseite sind, lade das erste Kapitel
    if (document.getElementById('current-chapter')) {
        loadChapter(1);
    }
});

// ==============================================
// NAVIGATION FUNKTIONEN
// ==============================================

function startGame() {
    console.log('Spiel wird gestartet...');
    window.location.href = '/game';
}

function goHome() {
    if (confirm('Möchtest du wirklich zum Hauptmenü zurückkehren? Ungespeicherter Fortschritt geht verloren.')) {
        window.location.href = '/';
    }
}

function previousChapter() {
    if (currentChapter > 1) {
        loadChapter(currentChapter - 1);
    }
}

function nextChapter() {
    if (currentChapter < totalChapters) {
        loadChapter(currentChapter + 1);
    }
}

// ==============================================
// KAPITEL LADEN
// ==============================================

async function loadChapter(chapterNum) {
    try {
        console.log(`Lade Kapitel ${chapterNum}...`);
        
        const response = await fetch(`/api/chapter/${chapterNum}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        if (data.success) {
            currentChapter = chapterNum;
            gameData = data.chapter;
            displayChapter(data.chapter);
            updateProgress();
            updateNavigation();
        } else {
            throw new Error(data.error || 'Fehler beim Laden des Kapitels');
        }
    } catch (error) {
        console.error('Fehler beim Laden des Kapitels:', error);
        showError('Fehler beim Laden des Kapitels: ' + error.message);
    }
}

function displayChapter(chapter) {
    // Titel und SQL-Konzept
    document.getElementById('chapter-title').textContent = chapter.title;
    document.getElementById('sql-concept').textContent = `SQL-Lernziel: ${chapter.sql_concept}`;
    
    // Story Text
    document.getElementById('story-text').textContent = chapter.story;
    
    // Story Bild
    const storyImage = document.getElementById('story-image');
    if (chapter.image) {
        storyImage.src = chapter.image;
        storyImage.style.display = 'block';
    } else {
        storyImage.style.display = 'none';
    }
    
    // Aufgabe
    document.getElementById('task-description').textContent = chapter.task;
    
    // SQL Input leeren
    document.getElementById('sql-input').value = '';
    
    // Ergebnisse zurücksetzen
    clearResults();
}

function updateProgress() {
    document.getElementById('current-chapter').textContent = currentChapter;
    const progressFill = document.getElementById('progress-fill');
    const progressPercent = (currentChapter / totalChapters) * 100;
    progressFill.style.width = `${progressPercent}%`;
}

function updateNavigation() {
    const prevBtn = document.getElementById('prev-btn');
    const nextBtn = document.getElementById('next-btn');
    
    // Vorheriges Kapitel Button
    if (currentChapter > 1) {
        prevBtn.disabled = false;
    } else {
        prevBtn.disabled = true;
    }
    
    // Nächstes Kapitel Button - wird erst aktiviert nach korrekter Lösung
    nextBtn.disabled = true;
}

// ==============================================
// SQL AUSFÜHRUNG
// ==============================================

async function executeQuery() {
    const sqlInput = document.getElementById('sql-input').value.trim();
    
    if (!sqlInput) {
        showError('Bitte gib eine SQL-Abfrage ein!');
        return;
    }
    
    try {
        console.log('Führe SQL-Abfrage aus:', sqlInput);
        
        const response = await fetch('/api/execute', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                query: sqlInput,
                chapter: currentChapter
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        displayResults(data);
        
    } catch (error) {
        console.error('Fehler bei SQL-Ausführung:', error);
        showError('Fehler bei der Ausführung: ' + error.message);
    }
}

function displayResults(data) {
    const resultsContent = document.getElementById('results-content');
    const resultStatus = document.getElementById('result-status');
    
    if (data.success) {
        if (data.correct) {
            // Korrekte Lösung
            resultStatus.textContent = '✅ Richtig!';
            resultStatus.className = 'result-status success';
            
            // Nächstes Kapitel freischalten
            document.getElementById('next-btn').disabled = false;
            
            // Erfolgsmeldung
            resultsContent.innerHTML = `
                <div style="background: linear-gradient(135deg, #00b894, #00cec9); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                    <h4>🎉 Glückwunsch!</h4>
                    <p>Deine Lösung ist korrekt! Du kannst nun zum nächsten Kapitel wechseln.</p>
                </div>
            `;
            
            // Ergebnisse anzeigen
            if (data.results && data.results.length > 0) {
                resultsContent.innerHTML += '<h4>📊 Abfrageergebnis:</h4>' + formatResults(data.results);
            }
            
        } else {
            // Falsche Lösung
            resultStatus.textContent = '❌ Nicht ganz richtig';
            resultStatus.className = 'result-status error';
            
            resultsContent.innerHTML = `
                <div style="background: linear-gradient(135deg, #fd79a8, #e84393); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                    <h4>🤔 Fast geschafft!</h4>
                    <p>Deine Abfrage läuft, aber das Ergebnis ist noch nicht ganz richtig. Versuche es nochmal oder nutze den Tipp-Button!</p>
                </div>
            `;
            
            // Ergebnisse anzeigen
            if (data.results && data.results.length > 0) {
                resultsContent.innerHTML += '<h4>📊 Dein Ergebnis:</h4>' + formatResults(data.results);
            }
        }
    } else {
        // SQL Fehler
        resultStatus.textContent = '❌ SQL Fehler';
        resultStatus.className = 'result-status error';
        
        resultsContent.innerHTML = `
            <div style="background: linear-gradient(135deg, #fd79a8, #e84393); color: white; padding: 20px; border-radius: 10px;">
                <h4>⚠️ SQL Fehler</h4>
                <p><strong>Fehlermeldung:</strong> ${data.error}</p>
                <p>Überprüfe deine SQL-Syntax und versuche es erneut. Nutze den Hilfe-Button, wenn du Unterstützung brauchst!</p>
            </div>
        `;
    }
}

function formatResults(results) {
    if (!results || results.length === 0) {
        return '<p>Keine Ergebnisse gefunden.</p>';
    }
    
    // Tabelle erstellen
    let html = '<table class="results-table">';
    
    // Header
    const headers = Object.keys(results[0]);
    html += '<thead><tr>';
    headers.forEach(header => {
        html += `<th>${header}</th>`;
    });
    html += '</tr></thead>';
    
    // Daten
    html += '<tbody>';
    results.forEach(row => {
        html += '<tr>';
        headers.forEach(header => {
            html += `<td>${row[header] !== null ? row[header] : 'NULL'}</td>`;
        });
        html += '</tr>';
    });
    html += '</tbody></table>';
    
    return html;
}

// ==============================================
// HILFSFUNKTIONEN
// ==============================================

async function showHint() {
    if (!gameData) return;
    
    try {
        const response = await fetch(`/api/hint/${currentChapter}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        if (data.success) {
            document.getElementById('hint-content').innerHTML = `
                <div style="background: linear-gradient(135deg, #fdcb6e, #e17055); color: white; padding: 20px; border-radius: 10px;">
                    <h4>💡 Tipp für dich:</h4>
                    <p>${data.hint}</p>
                </div>
            `;
            document.getElementById('hint-modal').style.display = 'block';
        }
    } catch (error) {
        console.error('Fehler beim Laden des Tipps:', error);
        showError('Tipp konnte nicht geladen werden.');
    }
}

async function showSolution() {
    if (!gameData) return;
    
    if (!confirm('Möchtest du wirklich die Lösung sehen? Dadurch lernst du weniger!')) {
        return;
    }
    
    try {
        const response = await fetch(`/api/solution/${currentChapter}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        if (data.success) {
            document.getElementById('solution-content').innerHTML = `
                <div style="background: linear-gradient(135deg, #a29bfe, #6c5ce7); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                    <h4>🔍 Die Lösung:</h4>
                    <pre style="background: rgba(0,0,0,0.2); padding: 15px; border-radius: 8px; margin-top: 10px;"><code>${data.solution}</code></pre>
                </div>
                <button onclick="insertSolution('${data.solution.replace(/'/g, "\\'")}'); closeModal('solution-modal');" 
                        style="background: linear-gradient(135deg, #00b894, #00cec9); color: white; border: none; padding: 10px 20px; border-radius: 8px; cursor: pointer;">
                    📝 Lösung in Eingabefeld einfügen
                </button>
            `;
            document.getElementById('solution-modal').style.display = 'block';
        }
    } catch (error) {
        console.error('Fehler beim Laden der Lösung:', error);
        showError('Lösung konnte nicht geladen werden.');
    }
}

function insertSolution(solution) {
    document.getElementById('sql-input').value = solution;
}

function showHelp() {
    document.getElementById('help-modal').style.display = 'block';
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

// Modal schließen bei Klick außerhalb
window.onclick = function(event) {
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        if (event.target === modal) {
            modal.style.display = 'none';
        }
    });
}

// ==============================================
// SPIEL SPEICHERN/LADEN
// ==============================================

async function saveGame() {
    try {
        const response = await fetch('/api/save', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                chapter: currentChapter,
                timestamp: new Date().toISOString()
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        if (data.success) {
            showSuccess('Spiel erfolgreich gespeichert! 💾');
        } else {
            throw new Error(data.error || 'Fehler beim Speichern');
        }
    } catch (error) {
        console.error('Fehler beim Speichern:', error);
        showError('Fehler beim Speichern: ' + error.message);
    }
}

async function loadGame() {
    try {
        const response = await fetch('/api/load');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        if (data.success && data.save_data) {
            const savedChapter = data.save_data.chapter;
            if (confirm(`Gespeichertes Spiel gefunden (Kapitel ${savedChapter}). Laden?`)) {
                loadChapter(savedChapter);
                showSuccess('Spiel erfolgreich geladen! 📁');
            }
        } else {
            showInfo('Kein gespeichertes Spiel gefunden.');
        }
    } catch (error) {
        console.error('Fehler beim Laden:', error);
        showError('Fehler beim Laden: ' + error.message);
    }
}

// ==============================================
// UTILITY FUNKTIONEN
// ==============================================

function clearInput() {
    document.getElementById('sql-input').value = '';
}

function clearResults() {
    document.getElementById('results-content').innerHTML = 'Führe eine Abfrage aus, um Ergebnisse zu sehen...';
    document.getElementById('result-status').textContent = '';
    document.getElementById('result-status').className = 'result-status';
}

function showError(message) {
    alert('❌ ' + message);
}

function showSuccess(message) {
    alert('✅ ' + message);
}

function showInfo(message) {
    alert('ℹ️ ' + message);
}

// ==============================================
// KEYBOARD SHORTCUTS
// ==============================================

document.addEventListener('keydown', function(event) {
    // Ctrl + Enter oder F5 = SQL ausführen
    if ((event.ctrlKey && event.key === 'Enter') || event.key === 'F5') {
        event.preventDefault();
        executeQuery();
    }
    
    // F1 = Hilfe
    if (event.key === 'F1') {
        event.preventDefault();
        showHelp();
    }
    
    // Ctrl + S = Speichern
    if (event.ctrlKey && event.key === 's') {
        event.preventDefault();
        saveGame();
    }
});

console.log('🌸 Maja & Sophie SQL-Wald Spiel JavaScript geladen! 🧙‍♀️');
