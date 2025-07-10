// Mission Andromeda - Spiel JavaScript
let currentChapter = 1;
let chapterData = {};
let hintCounts = {}; // Verfolgt wie viele Tipps pro Kapitel verwendet wurden

document.addEventListener('DOMContentLoaded', function() {
    console.log('Mission Andromeda initialisiert');
    
    // Event Listeners
    const runBtn = document.getElementById('run-sql');
    const clearBtn = document.getElementById('clear-sql');
    const hintBtn = document.getElementById('show-hint');
    const chapterSelect = document.getElementById('chapter-select');
    
    if (runBtn) runBtn.addEventListener('click', executeSQL);
    if (clearBtn) clearBtn.addEventListener('click', clearQuery);
    if (hintBtn) hintBtn.addEventListener('click', showHint);
    if (chapterSelect) {
        chapterSelect.addEventListener('change', function(e) {
            loadChapter(parseInt(e.target.value));
        });
    }
    
    // Initialisiere Spiel
    initGame();
});

async function initGame() {
    try {
        console.log('Initialisiere Spiel...');
        
        // Versuche zuerst gespeicherten Spielstand zu laden
        const progressLoaded = await loadProgress();
        
        if (!progressLoaded) {
            // Lade Spieldaten für neues Spiel
            const response = await fetch('/api/andromeda/game-data');
            const gameData = await response.json();
            
            console.log('Spieldaten geladen:', gameData);
            
            // Erstelle Kapitelauswahl für alle verfügbaren Kapitel
            populateChapterSelect(gameData.total_chapters || 19);
            
            // Lade erstes Kapitel
            await loadChapter(1);
        } else {
            // Spielstand wurde geladen, Kapitelauswahl aktualisieren
            const response = await fetch('/api/andromeda/game-data');
            const gameData = await response.json();
            populateChapterSelect(gameData.total_chapters || 19);
        }
        
        // Initialisiere Progress-Anzeige
        updateProgressDisplay();
        updatePlayerDisplay();
        
    } catch (error) {
        console.error('Fehler beim Initialisieren:', error);
        showError('Fehler beim Laden des Spiels');
    }
}

// Kapitel laden
async function loadChapter(chapterNum) {
    try {
        console.log(`Lade Kapitel ${chapterNum}...`);
        showTerminalStatus('Lade Kapitel...');
        
        const response = await fetch(`/api/story/${chapterNum}`);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        chapterData = await response.json();
        
        if (chapterData.error) {
            showError(chapterData.error);
            return;
        }
        
        currentChapter = chapterNum;
        
        // Tipp-System für neues Kapitel zurücksetzen
        resetHintSystem();
        
        // Aktualisiere UI
        updateChapterDisplay();
        updateNavigationButtons();
        clearResults();
        hideHint();
        
        showTerminalStatus('Bereit');
        
        console.log(`Kapitel ${chapterNum} geladen:`, chapterData);
        
    } catch (error) {
        console.error('Fehler beim Laden des Kapitels:', error);
        showError(`Fehler beim Laden von Kapitel ${chapterNum}: ${error.message}`);
    }
}

// Kapitelanzeige aktualisieren
function updateChapterDisplay() {
    console.log('Aktualisiere Chapter Display...', chapterData);
    
    // Kapitel-Nummer
    const chapterNumEl = document.getElementById('current-chapter-num');
    if (chapterNumEl) {
        chapterNumEl.textContent = currentChapter;
    }
    
    // Kapitel-Titel
    const titleEl = document.getElementById('chapter-title');
    if (titleEl) {
        titleEl.textContent = chapterData.titel || `Kapitel ${currentChapter}`;
    }
    
    // Story-Text
    const storyEl = document.getElementById('story-text');
    if (storyEl && chapterData.story) {
        storyEl.innerHTML = chapterData.story.split('\n').map(p => `<p>${p}</p>`).join('');
    }
    
    // Kapitel-Bild
    const imageEl = document.getElementById('chapter-image');
    if (imageEl && chapterData.bild) {
        imageEl.src = `/bilder3/${chapterData.bild}`;
        imageEl.alt = chapterData.titel || `Kapitel ${currentChapter}`;
    }
    
    // Aufgabenbeschreibung
    const taskEl = document.getElementById('task-description');
    if (taskEl && chapterData.aufgabe) {
        taskEl.textContent = chapterData.aufgabe;
    }
    
    // Kapitel-Auswahl aktualisieren
    const selectEl = document.getElementById('chapter-select');
    if (selectEl) {
        selectEl.value = currentChapter;
    }
    
    // Progress Bar aktualisieren
    updateProgressBar();
}

// Kapitelauswahl erstellen
function populateChapterSelect(totalChapters) {
    const select = document.getElementById('chapter-select');
    if (!select) return;
    
    select.innerHTML = '';
    for (let i = 1; i <= totalChapters; i++) {
        const option = document.createElement('option');
        option.value = i;
        option.textContent = `Kapitel ${i}`;
        select.appendChild(option);
    }
}

// Navigationsbuttons aktualisieren
function updateNavigationButtons() {
    const prevBtn = document.getElementById('prev-chapter');
    const nextBtn = document.getElementById('next-chapter');
    
    if (prevBtn) {
        // Vorheriges Kapitel Button nur ab Kapitel 2 aktivieren
        prevBtn.disabled = currentChapter <= 1;
        prevBtn.style.opacity = currentChapter <= 1 ? '0.5' : '1';
        prevBtn.onclick = () => {
            if (currentChapter > 1) {
                loadChapter(currentChapter - 1);
            }
        };
    }
    
    if (nextBtn) {
        // Nächstes Kapitel Button bis Kapitel 19 aktivieren
        nextBtn.disabled = currentChapter >= 19;
        nextBtn.style.opacity = currentChapter >= 19 ? '0.5' : '1';
        nextBtn.onclick = () => {
            if (currentChapter < 19) {
                loadChapter(currentChapter + 1);
            }
        };
    }
}

// Progress Bar aktualisieren
function updateProgressBar() {
    const progress = document.getElementById('progress-fill');
    if (progress) {
        const percentage = (currentChapter / 19) * 100; // 19 Kapitel total
        progress.style.width = `${percentage}%`;
    }
}

// SQL ausführen
async function executeSQL() {
    console.log('SQL wird ausgeführt...');
    
    const sqlInput = document.getElementById('sql-input');
    if (!sqlInput) {
        showError('SQL-Eingabefeld nicht gefunden');
        return;
    }
    
    const query = sqlInput.value.trim();
    
    if (!query) {
        showError('Bitte gib eine SQL-Abfrage ein');
        return;
    }
    
    try {
        showTerminalStatus('Führe Abfrage aus...');
        console.log('Sende SQL:', query);
        
        const response = await fetch('/api/execute_sql', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query: query })
        });
        
        console.log('Response Status:', response.status);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const result = await response.json();
        console.log('SQL Result:', result);
        
        if (result.success) {
            displayResults(result);
            showTerminalStatus('Abfrage erfolgreich');
            
            // Prüfe ob Lösung korrekt (einfache Überprüfung)
            if (chapterData.sql_loesung) {
                const userQuery = query.toLowerCase().trim();
                const solutionQuery = chapterData.sql_loesung.toLowerCase().trim();
                
                if (userQuery === solutionQuery) {
                    // Exakte Lösung - zeige Success Modal
                    showSuccessModal('🎉 Perfekt! Du hast die Aufgabe exakt gelöst!', 
                                   'Du kannst SQL wirklich gut! Bereit für das nächste Abenteuer?');
                } else if (userQuery.includes('select') && result.data && result.data.length > 0) {
                    showSuccess('✅ Gute Abfrage! Du kommst der Lösung näher.');
                }
            }
        } else {
            showError(result.error || 'Unbekannter Fehler');
            showTerminalStatus('Fehler');
        }
        
        // Prüfe auf neue Skills nach erfolgreichem Level-Abschluss
        if (result.success && result.level_completed) {
            // Hole neue Skills und zeige Animation
            setTimeout(() => {
                fetch(`/api/skill-tree/${result.new_level}`)
                    .then(response => response.json())
                    .then(skillData => {
                        const newSkills = skillData.naechste;
                        if (newSkills && newSkills.length > 0) {
                            showSkillUnlockedAnimation(newSkills);
                        }
                    });
            }, 1000);
        }
        
    } catch (error) {
        console.error('SQL Fehler:', error);
        showError(`Fehler beim Ausführen der Abfrage: ${error.message}`);
        showTerminalStatus('Fehler');
    }
}

// Ergebnisse anzeigen
function displayResults(result) {
    const resultsContent = document.getElementById('results-content');
    const resultsMeta = document.getElementById('results-meta');
    
    if (!resultsContent) {
        console.error('Results content element nicht gefunden');
        return;
    }
    
    if (!result.data || result.data.length === 0) {
        resultsContent.innerHTML = '<div class="no-results">Keine Ergebnisse gefunden</div>';
        if (resultsMeta) resultsMeta.textContent = 'Keine Daten';
        return;
    }
    
    // Tabelle erstellen
    let html = '<table class="results-table">';
    
    // Header
    html += '<thead><tr>';
    result.columns.forEach(col => {
        html += `<th>${col}</th>`;
    });
    html += '</tr></thead>';
    
    // Daten
    html += '<tbody>';
    result.data.forEach(row => {
        html += '<tr>';
        result.columns.forEach(col => {
            const value = row[col];
            html += `<td>${value !== null && value !== undefined ? value : 'NULL'}</td>`;
        });
        html += '</tr>';
    });
    html += '</tbody></table>';
    
    resultsContent.innerHTML = html;
    if (resultsMeta) {
        resultsMeta.textContent = `${result.data.length} Zeile(n) gefunden`;
    }
}

// Ergebnisse löschen
function clearResults() {
    const resultsContent = document.getElementById('results-content');
    const resultsMeta = document.getElementById('results-meta');
    
    if (resultsContent) {
        resultsContent.innerHTML = '<div class="no-results">Noch keine Abfrage ausgeführt</div>';
    }
    if (resultsMeta) {
        resultsMeta.textContent = '';
    }
}

// Abfrage löschen
function clearQuery() {
    const sqlInput = document.getElementById('sql-input');
    if (sqlInput) {
        sqlInput.value = '';
        sqlInput.focus();
    }
}

// 3-stufiges Tipp-System
function showHint() {
    console.log('Zeige Hinweis...', chapterData);
    
    if (!chapterData.hinweis && !chapterData.sql_loesung) {
        showError('Für dieses Kapitel ist kein Tipp verfügbar');
        return;
    }
    
    // Initialisiere Tipp-Zähler für dieses Kapitel wenn noch nicht vorhanden
    if (!hintCounts[currentChapter]) {
        hintCounts[currentChapter] = 0;
    }
    
    // Erhöhe Tipp-Zähler
    hintCounts[currentChapter]++;
    
    const hintSection = document.getElementById('hint-section');
    const hintText = document.getElementById('hint-text');
    const hintBtn = document.getElementById('show-hint');
    
    let hintContent = '';
    let buttonText = 'Tipp';
    
    // 3 Stufen der Tipps
    switch(hintCounts[currentChapter]) {
        case 1:
            // Erster Tipp: Allgemeiner Hinweis (bereits im chapterData.hinweis)
            hintContent = `
                <div style="background: rgba(0, 150, 255, 0.1); padding: 15px; border-radius: 8px; border-left: 4px solid #0096ff;">
                    <h4 style="color: #0096ff; margin-bottom: 10px;">💡 Tipp 1/3 - Allgemeiner Hinweis</h4>
                    <p style="margin: 0; line-height: 1.6;">${chapterData.hinweis || 'Verwende SQL-Grundlagen für diese Aufgabe.'}</p>
                </div>
            `;
            buttonText = 'Detaillierter Tipp';
            break;
            
        case 2:
            // Zweiter Tipp: Detaillierte Antwort
            hintContent = `
                <div style="background: rgba(255, 150, 0, 0.1); padding: 15px; border-radius: 8px; border-left: 4px solid #ff9600;">
                    <h4 style="color: #ff9600; margin-bottom: 10px;">🔍 Tipp 2/3 - Detaillierte Hilfe</h4>
                    <p style="margin: 0; line-height: 1.6;">${generateDetailedHint(chapterData)}</p>
                </div>
            `;
            buttonText = 'Noch mehr Hilfe';
            break;
            
        case 3:
            // Dritter Tipp: Fast die komplette Lösung
            hintContent = `
                <div style="background: rgba(255, 100, 100, 0.1); padding: 15px; border-radius: 8px; border-left: 4px solid #ff6464;">
                    <h4 style="color: #ff6464; margin-bottom: 10px;">🚨 Tipp 3/3 - Sehr detailliert</h4>
                    <p style="margin: 0; line-height: 1.6;">${generateAdvancedHint(chapterData)}</p>
                </div>
            `;
            buttonText = 'Lösung anzeigen';
            break;
            
        default:
            // Nach 3 Tipps: Zeige Lösung im SQL-Terminal
            showSolutionInTerminal();
            return;
    }
    
    if (hintText) {
        hintText.innerHTML = hintContent;
    }
    if (hintSection) {
        hintSection.style.display = 'block';
    }
    if (hintBtn) {
        hintBtn.textContent = buttonText;
        hintBtn.innerHTML = `<span class="btn-icon">💡</span>${buttonText}`;
    }
}

// Generiere detaillierten Hinweis (Tipp 2)
function generateDetailedHint(data) {
    const query = data.sql_loesung || '';
    const hints = [];
    
    if (query.includes('SELECT *')) {
        hints.push('Du benötigst SELECT * um alle Spalten einer Tabelle anzuzeigen.');
    } else if (query.includes('SELECT')) {
        hints.push('Verwende SELECT um bestimmte Spalten auszuwählen.');
    }
    
    if (query.includes('WHERE')) {
        hints.push('Du brauchst eine WHERE-Bedingung um Daten zu filtern.');
    }
    
    if (query.includes('ORDER BY')) {
        hints.push('Mit ORDER BY kannst du die Ergebnisse sortieren.');
    }
    
    if (query.includes('COUNT')) {
        hints.push('Die COUNT()-Funktion zählt Zeilen in einer Tabelle.');
    }
    
    if (query.includes('FROM crew')) {
        hints.push('Du musst Daten aus der "crew"-Tabelle abfragen.');
    } else if (query.includes('FROM systeme')) {
        hints.push('Du musst Daten aus der "systeme"-Tabelle abfragen.');
    } else if (query.includes('FROM ressourcen')) {
        hints.push('Du musst Daten aus der "ressourcen"-Tabelle abfragen.');
    } else if (query.includes('FROM signale')) {
        hints.push('Du musst Daten aus der "signale"-Tabelle abfragen.');
    } else if (query.includes('FROM planeten')) {
        hints.push('Du musst Daten aus der "planeten"-Tabelle abfragen.');
    }
    
    return hints.length > 0 ? hints.join(' ') : 'Schaue dir die verfügbaren Tabellen genau an und überlege, welche SQL-Befehle du benötigst.';
}

// Generiere erweiterten Hinweis (Tipp 3)
function generateAdvancedHint(data) {
    const query = data.sql_loesung || '';
    
    // Verstecke nur ein kleines Detail der Lösung
    let almostSolution = query;
    
    // Ersetze Werte durch Platzhalter
    almostSolution = almostSolution.replace(/= '[^']*'/g, "= '...'");
    almostSolution = almostSolution.replace(/= \d+/g, "= ...");
    almostSolution = almostSolution.replace(/> \d+/g, "> ...");
    almostSolution = almostSolution.replace(/< \d+/g, "< ...");
    
    return `Fast die komplette Lösung: <code style="background: rgba(0,0,0,0.5); padding: 2px 6px; border-radius: 3px; font-family: monospace;">${almostSolution}</code><br><br>Du musst nur noch die richtigen Werte einsetzen!`;
}

// Lösung ins SQL-Terminal schreiben
function showSolutionInTerminal() {
    const sqlInput = document.getElementById('sql-input');
    const hintBtn = document.getElementById('show-hint');
    
    if (sqlInput && chapterData.sql_loesung) {
        sqlInput.value = chapterData.sql_loesung;
        sqlInput.focus();
        
        // Zeige Bestätigungsnachricht
        showNotification('✅ Lösung wurde ins Terminal eingefügt!', 'success');
        
        // Button deaktivieren
        if (hintBtn) {
            hintBtn.textContent = '✅ Lösung verwendet';
            hintBtn.disabled = true;
            hintBtn.style.opacity = '0.5';
        }
        
        // Verstecke Tipp-Bereich
        hideHint();
    } else {
        showError('Keine Lösung verfügbar');
    }
}

// Tipp verbergen
function hideHint() {
    const hintSection = document.getElementById('hint-section');
    if (hintSection) {
        hintSection.style.display = 'none';
    }
}

// Status-Nachrichten
function showTerminalStatus(message) {
    const status = document.getElementById('terminal-status');
    if (status) {
        status.textContent = message;
        status.className = 'terminal-status';
    }
    console.log('Status:', message);
}

function showError(message) {
    const status = document.getElementById('terminal-status');
    if (status) {
        status.textContent = `❌ ${message}`;
        status.className = 'terminal-status error';
    }
    console.error('Error:', message);
}

function showSuccess(message) {
    const status = document.getElementById('terminal-status');
    if (status) {
        status.textContent = `${message}`;
        status.className = 'terminal-status success';
    }
    console.log('Success:', message);
}

// Success Modal anzeigen wenn Aufgabe gelöst wurde
function showSuccessModal(title, message) {
    const modal = document.getElementById('success-modal');
    const messageEl = document.getElementById('success-message');
    
    if (modal && messageEl) {
        messageEl.innerHTML = `
            <h3>${title}</h3>
            <p>${message}</p>
        `;
        modal.style.display = 'block';
    }
    
    console.log('Success Modal:', title, message);
}

// Navigation
function goHome() {
    window.location.href = '/andromeda';
}

// Nächstes Kapitel laden
function nextChapter() {
    console.log(`Gehe zu nächstem Kapitel von ${currentChapter}`);
    
    // Bestimme nächstes Kapitel (max 30 Kapitel)
    const nextChapterNum = currentChapter + 1;
    
    if (nextChapterNum <= 30) {
        loadChapter(nextChapterNum);
    } else {
        // Spiel beendet
        showSuccess('🎉 Herzlichen Glückwunsch! Du hast alle Kapitel abgeschlossen!');
        // Optional: Zurück zum Hauptmenü oder Spiel-Ende-Screen
        setTimeout(() => {
            goHome();
        }, 3000);
    }
}

// Vorheriges Kapitel laden
function previousChapter() {
    console.log(`Gehe zu vorherigem Kapitel von ${currentChapter}`);
    
    if (currentChapter > 1) {
        loadChapter(currentChapter - 1);
    }
}

// Hilfe-Modal anzeigen  
function showHelp() {
    showHandbook(); // Verwende das vollständige Handbuch
}

// Modal schließen
function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}

// Tabellen-Funktionalität
async function showTable(tableName) {
    try {
        console.log(`Lade Tabelle: ${tableName}`);
        showTerminalStatus(`Lade Tabelle ${tableName}...`);
        
        const response = await fetch(`/api/andromeda/table/${tableName}`);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const tableData = await response.json();
        
        if (tableData.error) {
            showError(tableData.error);
            return;
        }
        
        displayTableStructure(tableData);
        showTerminalStatus('Tabelle geladen');
        
    } catch (error) {
        console.error('Fehler beim Laden der Tabelle:', error);
        showError(`Fehler beim Laden der Tabelle ${tableName}: ${error.message}`);
    }
}

// Tabellenstruktur anzeigen
function displayTableStructure(tableData) {
    const resultsContent = document.getElementById('results-content');
    const resultsMeta = document.getElementById('results-meta');
    
    if (!resultsContent) {
        console.error('Results content element nicht gefunden');
        return;
    }
    
    // Tabellen-Info Header
    let html = `<div class="table-structure">
        <h3>📋 Tabelle: ${tableData.table_name}</h3>
        <div class="table-columns">
            <h4>Spalten:</h4>
            <table class="structure-table">
                <thead>
                    <tr>
                        <th>Spalte</th>
                        <th>Typ</th>
                        <th>Null erlaubt</th>
                        <th>Primärschlüssel</th>
                    </tr>
                </thead>
                <tbody>`;
    
    // Spalten-Definitionen
    tableData.columns.forEach(col => {
        html += `<tr>
            <td><strong>${col.name}</strong></td>
            <td>${col.type}</td>
            <td>${col.not_null ? 'Nein' : 'Ja'}</td>
            <td>${col.primary_key ? 'Ja' : 'Nein'}</td>
        </tr>`;
    });
    
    html += `</tbody></table></div>`;
    
    // Beispieldaten
    if (tableData.sample_data && tableData.sample_data.length > 0) {
        html += `<div class="sample-data">
            <h4>Beispieldaten (erste 5 Zeilen):</h4>
            <table class="results-table">
                <thead><tr>`;
        
        // Header für Beispieldaten
        tableData.columns.forEach(col => {
            html += `<th>${col.name}</th>`;
        });
        html += `</tr></thead><tbody>`;
        
        // Beispieldaten-Zeilen
        tableData.sample_data.forEach(row => {
            html += '<tr>';
            tableData.columns.forEach(col => {
                const value = row[col.name];
                html += `<td>${value !== null && value !== undefined ? value : 'NULL'}</td>`;
            });
            html += '</tr>';
        });
        
        html += `</tbody></table></div>`;
    }
    
    html += `</div>`;
    
    resultsContent.innerHTML = html;
    
    if (resultsMeta) {
        resultsMeta.textContent = `Tabellenstruktur für ${tableData.table_name}`;
    }
}

// Spieler-Profil Dropdown Funktionalität
function toggleProfileMenu() {
    const dropdown = document.getElementById('profileDropdown');
    const button = document.querySelector('.profile-button');
    
    if (dropdown.style.display === 'none' || !dropdown.style.display) {
        dropdown.style.display = 'block';
        button.classList.add('active');
    } else {
        dropdown.style.display = 'none';
        button.classList.remove('active');
    }
}

// Schließe Dropdown wenn außerhalb geklickt wird
document.addEventListener('click', function(event) {
    const profileMenu = document.querySelector('.player-profile-menu');
    if (profileMenu && !profileMenu.contains(event.target)) {
        const dropdown = document.getElementById('profileDropdown');
        const button = document.querySelector('.profile-button');
        if (dropdown && button) {
            dropdown.style.display = 'none';
            button.classList.remove('active');
        }
    }
});

// Profil-Funktionen
function saveProgress() {
    const playerName = document.getElementById('player-name')?.textContent || 'Elara Renner';
    const currentLevel = getCurrentLevel();
    const completedChapters = getCompletedChapters();
    
    const progressData = {
        player_name: playerName,
        current_chapter: currentLevel,
        completed_chapters: completedChapters
    };
    
    fetch('/api/save_progress', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(progressData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Spielstand erfolgreich gespeichert! 💾', 'success');
        } else {
            showNotification('Fehler beim Speichern: ' + data.error, 'error');
        }
    })
    .catch(error => {
        console.error('Speicher-Fehler:', error);
        showNotification('Fehler beim Speichern des Spielstands', 'error');
    });
    
    toggleProfileMenu(); // Schließe Menü
}

// Optimiertes loadProgress - verhindere Memory-Leaks
function loadProgress() {
    return fetch('/api/load_progress')
    .then(response => response.json())
    .then(data => {
        if (data.success && data.data) {
            const progress = data.data;
            
            // Spielstand laden
            localStorage.setItem('playerName', progress.player_name);
            localStorage.setItem('currentLevel', progress.current_chapter);
            localStorage.setItem('completedChapters', JSON.stringify(progress.completed_chapters));
            
            // UI aktualisieren
            updatePlayerDisplay();
            loadChapter(progress.current_chapter);
            
            if (typeof showNotification === 'function') {
                showNotification(`Spielstand geladen! Weiter bei Level ${progress.current_chapter}`, 'success');
            }
            return true; // Erfolgreich geladen
        } else {
            if (typeof showNotification === 'function') {
                showNotification('Kein gespeicherter Spielstand gefunden', 'info');
            }
            return false; // Kein Spielstand
        }
    })
    .catch(error => {
        console.error('Lade-Fehler:', error);
        if (typeof showNotification === 'function') {
            showNotification('Fehler beim Laden des Spielstands', 'error');
        }
        return false; // Fehler
    })
    .finally(() => {
        // Schließe Menü wenn es existiert
        if (typeof toggleProfileMenu === 'function') {
            const dropdown = document.getElementById('profileDropdown');
            if (dropdown && dropdown.style.display === 'block') {
                toggleProfileMenu();
            }
        }
    });
}

function showHandbook() {
    // Handbuch-Modal erstellen
    const modal = document.createElement('div');
    modal.className = 'handbook-modal';
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        z-index: 1001;
        display: flex;
        align-items: center;
        justify-content: center;
    `;
    
    modal.innerHTML = `
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 2px solid #00ffff;
            border-radius: 15px;
            padding: 30px;
            max-width: 80%;
            max-height: 80%;
            overflow-y: auto;
            color: white;
        ">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
                <h2 style="color: #00ffff; margin: 0;">📖 SQL-Handbuch</h2>
                <span onclick="this.closest('.handbook-modal').remove()" style="
                    color: #00ffff;
                    font-size: 24px;
                    cursor: pointer;
                    padding: 5px;
                ">&times;</span>
            </div>
            
            <div style="line-height: 1.6;">
                <h3 style="color: #ff6b35; margin-top: 20px;">🚀 Grundlagen</h3>
                <p><strong>SELECT:</strong> Wählt Daten aus einer Tabelle aus</p>
                <p><strong>FROM:</strong> Gibt die Tabelle an, aus der gelesen wird</p>
                <p><strong>WHERE:</strong> Filtert Daten nach Bedingungen</p>
                
                <h3 style="color: #ff6b35; margin-top: 20px;">🔍 Erweiterte Befehle</h3>
                <p><strong>ORDER BY:</strong> Sortiert Ergebnisse aufsteigend (ASC) oder absteigend (DESC)</p>
                <p><strong>COUNT():</strong> Zählt die Anzahl der Zeilen</p>
                <p><strong>SUM():</strong> Summiert numerische Werte</p>
                
                <h3 style="color: #ff6b35; margin-top: 20px;">📊 Verfügbare Tabellen</h3>
                <p><strong>crew:</strong> Besatzungsmitglieder mit Status und Spezialisierung</p>
                <p><strong>systeme:</strong> Schiffssysteme mit Energielevel und Priorität</p>
                <p><strong>ressourcen:</strong> Materialien mit Mengen und Standorten</p>
                <p><strong>planeten:</strong> Planetendaten mit Atmosphäre und Bewohnbarkeit</p>
                <p><strong>signale:</strong> Kommunikationssignale mit Frequenz und Status</p>
                
                <h3 style="color: #ff6b35; margin-top: 20px;">💡 Tipps</h3>
                <p>• Verwende die Tabellen-Buttons um die Struktur zu erkunden</p>
                <p>• Teste deine Abfragen schrittweise</p>
                <p>• Nutze die Hinweise wenn du nicht weiterkommst</p>
                <p>• Experimentiere mit verschiedenen SQL-Befehlen</p>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    toggleProfileMenu(); // Schließe Menü
}

function showSettings() {
    // Settings-Modal erstellen
    const modal = document.createElement('div');
    modal.className = 'settings-modal';
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        z-index: 1001;
        display: flex;
        align-items: center;
        justify-content: center;
    `;
    
    const currentName = document.getElementById('player-name')?.textContent || 'Elara Renner';
    
    modal.innerHTML = `
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 2px solid #00ffff;
            border-radius: 15px;
            padding: 30px;
            max-width: 400px;
            color: white;
        ">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
                <h2 style="color: #00ffff; margin: 0;">⚙️ Einstellungen</h2>
                <span onclick="this.closest('.settings-modal').remove()" style="
                    color: #00ffff;
                    font-size: 24px;
                    cursor: pointer;
                    padding: 5px;
                ">&times;</span>
            </div>
            
            <div style="margin-bottom: 20px;">
                <label style="display: block; margin-bottom: 5px;">Spielername:</label>
                <input type="text" id="playerNameInput" value="${currentName}" style="
                    width: 100%;
                    padding: 8px;
                    border: 1px solid #00ffff;
                    border-radius: 5px;
                    background: rgba(255, 255, 255, 0.1);
                    color: white;
                ">
            </div>
            
            <div style="text-align: center;">
                <button onclick="saveSettings()" style="
                    background: linear-gradient(135deg, #ff6b35, #f7931e);
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 5px;
                    cursor: pointer;
                    margin-right: 10px;
                ">Speichern</button>
                <button onclick="this.closest('.settings-modal').remove()" style="
                    background: #666;
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 5px;
                    cursor: pointer;
                ">Abbrechen</button>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    toggleProfileMenu(); // Schließe Menü
}

function saveSettings() {
    const newName = document.getElementById('playerNameInput')?.value || 'Elara Renner';
    localStorage.setItem('playerName', newName);
    updatePlayerDisplay();
    document.querySelector('.settings-modal')?.remove();
    showNotification('Einstellungen gespeichert! ⚙️', 'success');
}

function confirmLogout() {
    if (confirm('Möchtest du wirklich zum Hauptmenü zurückkehren?')) {
        window.location.href = '/';
    }
    toggleProfileMenu(); // Schließe Menü
}

// Notification System
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        border-radius: 5px;
        color: white;
        font-weight: bold;
        z-index: 1002;
        min-width: 250px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        ${type === 'success' ? 'background: linear-gradient(135deg, #4caf50, #45a049);' : ''}
        ${type === 'error' ? 'background: linear-gradient(135deg, #f44336, #da190b);' : ''}
        ${type === 'info' ? 'background: linear-gradient(135deg, #2196f3, #0b7dda);' : ''}
    `;
    
    notification.textContent = message;
    document.body.appendChild(notification);
    
    // Automatisch entfernen nach 3 Sekunden
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Update der Spieler-Anzeige - Memory-optimiert
function updatePlayerDisplay() {
    const currentLevel = getCurrentLevel();
    const playerNameElement = document.getElementById('player-name');
    const currentLevelElement = document.getElementById('current-level');
    
    if (playerNameElement) {
        const savedName = localStorage.getItem('playerName') || 'Elara Renner';
        playerNameElement.textContent = savedName;
    }
    
    if (currentLevelElement) {
        currentLevelElement.textContent = `Level ${currentLevel}`;
    }
}

// Hilfsfunktion - Level abrufen
function getCurrentLevel() {
    return parseInt(localStorage.getItem('currentLevel')) || currentChapter || 1;
}

// Progress-Anzeige aktualisieren
function updateProgressDisplay() {
    const currentLevel = getCurrentLevel();
    const progressElement = document.getElementById('progress-fill');
    
    if (progressElement) {
        const percentage = (currentLevel / 19) * 100;
        progressElement.style.width = `${percentage}%`;
    }
}

// Tabellen-Struktur anzeigen (für Spiel - verwendet echte Spieldaten)
function showTableStructure(tableName) {
    // Lade echte Spieldaten aus der Andromeda-Datenbank
    fetch(`/api/andromeda/table/${tableName}`)
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                showNotification(`Fehler: ${data.error}`, 'error');
                return;
            }
            
            // Erstelle Spiel-spezifisches Modal für echte Tabellendaten
            showGameTableModal(data);
        })
        .catch(error => {
            console.error('Fehler beim Laden der Tabellenstruktur:', error);
            showNotification('Fehler beim Laden der Tabellenstruktur', 'error');
        });
}

// Modal für Spiel-Tabellen (echte Daten)
function showGameTableModal(tableData) {
    const modal = document.createElement('div');
    modal.className = 'game-table-modal';
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.9);
        z-index: 1000;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 20px;
    `;
    
    modal.innerHTML = `
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 2px solid #00ffff;
            border-radius: 15px;
            width: 90%;
            max-width: 700px;
            max-height: 80%;
            display: flex;
            flex-direction: column;
            color: white;
            overflow: hidden;
        ">
            <!-- Header -->
            <div style="
                padding: 20px 30px;
                border-bottom: 1px solid rgba(0, 255, 255, 0.3);
                display: flex;
                justify-content: space-between;
                align-items: center;
                background: rgba(0, 0, 0, 0.2);
            ">
                <h2 style="color: #00ffff; margin: 0;">📊 ${tableData.table_name} - Spieldaten</h2>
                <span onclick="this.closest('.game-table-modal').remove()" style="
                    color: #00ffff;
                    font-size: 28px;
                    cursor: pointer;
                    padding: 5px;
                    line-height: 1;
                ">&times;</span>
            </div>
            
            <!-- Content -->
            <div style="
                flex: 1;
                padding: 20px;
                overflow-y: auto;
            ">
                <div style="margin-bottom: 20px;">
                    <h3 style="color: #ff6b35; margin-bottom: 15px;">📋 Spalten-Struktur</h3>
                    ${tableData.columns.map(col => `
                        <div style="
                            background: rgba(255, 255, 255, 0.1);
                            padding: 10px;
                            margin: 8px 0;
                            border-radius: 5px;
                            border-left: 3px solid #00ffff;
                        ">
                            <strong style="color: #00ffff;">${col.name}</strong> 
                            <span style="color: #ff6b35;">(${col.type})</span>
                            ${col.primary_key ? '<span style="color: #ffd700; margin-left: 10px;">🔑 PRIMARY KEY</span>' : ''}
                            ${col.not_null ? '<span style="color: #90EE90; margin-left: 10px;">NOT NULL</span>' : ''}
                        </div>
                    `).join('')}
                </div>
                
                ${tableData.sample_data && tableData.sample_data.length > 0 ? `
                    <div>
                        <h3 style="color: #ff6b35; margin-bottom: 15px;">🎮 Aktuelle Spieldaten</h3>
                        <div style="overflow-x: auto; max-height: 300px;">
                            <table style="
                                width: 100%;
                                border-collapse: collapse;
                                background: rgba(255, 255, 255, 0.05);
                                border-radius: 5px;
                                overflow: hidden;
                            ">
                                <thead>
                                    <tr style="background: rgba(0, 255, 255, 0.2);">
                                        ${tableData.columns.map(col => `
                                            <th style="
                                                padding: 12px 8px;
                                                text-align: left;
                                                color: #00ffff;
                                                font-size: 0.9em;
                                                position: sticky;
                                                top: 0;
                                                background: rgba(0, 255, 255, 0.2);
                                            ">${col.name}</th>
                                        `).join('')}
                                    </tr>
                                </thead>
                                <tbody>
                                    ${tableData.sample_data.map(row => `
                                        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.1);">
                                            ${tableData.columns.map(col => `
                                                <td style="
                                                    padding: 8px;
                                                    font-size: 0.85em;
                                                    color: #e0e0e0;
                                                ">${row[col.name] !== undefined ? row[col.name] : ''}</td>
                                            `).join('')}
                                        </tr>
                                    `).join('')}
                                </tbody>
                            </table>
                        </div>
                    </div>
                ` : '<div style="color: #ccc;">Keine Daten verfügbar</div>'}
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    // Event-Listener für Schließen beim Klick außerhalb
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.remove();
        }
    });
}

// Tipp-System für neues Kapitel zurücksetzen
function resetHintSystem() {
    const hintBtn = document.getElementById('show-hint');
    
    if (hintBtn) {
        hintBtn.textContent = 'Tipp';
        hintBtn.innerHTML = '<span class="btn-icon">💡</span>Tipp';
        hintBtn.disabled = false;
        hintBtn.style.opacity = '1';
    }
    
    // Verstecke Tipp-Bereich
    hideHint();
}

// Debug-Funktionen
window.debugAndromeda = {
    loadChapter: loadChapter,
    getCurrentChapter: () => currentChapter,
    getChapterData: () => chapterData,
    showHint: showHint,
    executeSQL: executeSQL,
    showTable: showTable,
    testAPI: async () => {
        try {
            const response = await fetch('/api/story/1');
            const data = await response.json();
            console.log('API Test:', data);
            return data;
        } catch (error) {
            console.error('API Test Error:', error);
            return error;
        }
    },
    testTable: async (tableName = 'crew') => {
        try {
            const response = await fetch(`/api/andromeda/table/${tableName}`);
            const data = await response.json();
            console.log('Table Test:', data);
            return data;
        } catch (error) {
            console.error('Table Test Error:', error);
            return error;
        }
    }
};
