// SQL Adventure Game JavaScript
class SQLAdventureGame {
    constructor() {
        this.currentChapter = 1;
        this.currentTask = 1;
        this.score = 0;
        this.completedTasks = [];
        
        this.init();
    }
      init() {
        this.loadStory();
        this.updateProgress();
        this.setupEventListeners();
        this.updateNavigationButtons();
    }
    
    setupEventListeners() {
        // Enter-Taste im Textarea für schnelle Ausführung
        document.getElementById('sqlQuery').addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'Enter') {
                e.preventDefault();
                this.executeQuery();
            }
        });
        
        // Auto-resize für Textarea
        const textarea = document.getElementById('sqlQuery');
        textarea.addEventListener('input', () => {
            textarea.style.height = 'auto';
            textarea.style.height = textarea.scrollHeight + 'px';
        });
    }    async loadStory() {
        try {
            const response = await fetch(`/api/story/${this.currentChapter}`);
            const storyData = await response.json();
            
            document.getElementById('storyTitle').textContent = storyData.title;
            document.getElementById('storyText').textContent = storyData.text;
              // SQL-Editor und Feedback leeren beim Kapitelwechsel
            const sqlQueryElement = document.getElementById('sqlQuery');
            sqlQueryElement.value = '';
            sqlQueryElement.style.height = 'auto'; // Reset textarea height
            document.getElementById('queryResult').innerHTML = '';
            document.getElementById('feedback').style.display = 'none';
            
            // Lade das entsprechende Bild für das Kapitel
            this.loadChapterImage();
            
            this.updateTask(storyData.tasks);
            this.updateHexeSpeech();
            
        } catch (error) {
            console.error('Fehler beim Laden der Story:', error);
            this.showFeedback('Fehler beim Laden der Geschichte.', 'error');
        }
    }
      loadChapterImage() {
        // Erweiterte Bildmapping für alle 40 Kapitel
        let imageNumber;
        
        // Spezielle Behandlung für Kapitel 40 (Abschluss)
        if (this.currentChapter === 40) {
            imageNumber = 'Abschied'; // Nutze Abschied.png
        } else {
            // Für andere Kapitel verwende Bild1.png bis Bild40.png
            imageNumber = Math.min(this.currentChapter, 40);
        }
        
        const imageElement = document.getElementById('chapterImage');
        
        if (imageNumber) {
            const imageSrc = imageNumber === 'Abschied' ? 
                '/bilder/Abschied.png' : 
                `/bilder/Bild${imageNumber}.png`;
                
            imageElement.src = imageSrc;
            imageElement.alt = `Adventure Scene - Kapitel ${this.currentChapter}`;
            imageElement.style.display = 'block';
            
            // Füge einen kleinen Fade-In-Effekt hinzu
            imageElement.style.opacity = '0';
            setTimeout(() => {
                imageElement.style.opacity = '1';
                imageElement.style.transition = 'opacity 0.5s ease-in-out';
            }, 100);
            
            // Spezielle Abschlussbehandlung für Kapitel 40
            if (this.currentChapter === 40) {
                this.showFinaleMessage();
            }
        } else {
            imageElement.style.display = 'none';
        }
    }
    
    showFinaleMessage() {
        setTimeout(() => {
            // Zeige spezielle Abschlussnachricht
            const orakelSpeech = document.getElementById('orakelSpeech');
            orakelSpeech.innerHTML = '🎉 Herzlichen Glückwunsch! Ihr habt alle 40 Kapitel gemeistert und seid wahre SQL-Meisterinnen geworden! Das Amulett der Freundschaft und des Wissens gehört nun euch!';
            orakelSpeech.style.background = 'linear-gradient(45deg, #ffd700, #ff69b4)';
            orakelSpeech.style.fontSize = '1.2em';
            orakelSpeech.style.padding = '20px';
            orakelSpeech.style.borderRadius = '15px';
            orakelSpeech.style.animation = 'sparkle 2s infinite';
        }, 1000);
    }
    
    updateTask(tasks) {
        if (tasks && tasks.length > 0) {
            const currentTaskData = tasks.find(task => task.id === this.currentTask) || tasks[0];
            
            document.getElementById('taskDescription').textContent = currentTaskData.description;
            document.getElementById('hintText').textContent = currentTaskData.hint;
        }
    }
      updateHexeSpeech() {
        const speeches = {
            1: {
                1: "Willkommen im SQL-Wald! Ich bin der Orakel-Kristall. Fragt mich nach dem Ort mit dem Stern auf der Karte!",
                2: "Wunderbar! Ihr habt die Murmelwiese gefunden. Zeigt mir nun alle Geheimnisse dieses Ortes!",
                3: "Hier ist Wibilia! *kicher* Helft mir, den Mondstaub in meiner Höhle zu finden!",
                4: "Großartig! Nun brauche ich ein blaues Kraut gegen Schluckauf. Kombiniert zwei Bedingungen!",
                5: "Ein hungriges Irrlicht! Es möchte Früchte - süß oder sauer, egal welche!",
                6: "Sammelt drei spezielle Kräuter für meinen Wachstumstrank. Nutzt die IN-Zauberformel!"
            }
        };
        
        const speech = speeches[this.currentChapter]?.[this.currentTask] || 
                      "Nutze deine SQL-Magie, um das Rätsel zu lösen!";
        
        document.getElementById('orakelSpeech').textContent = speech;
    }
    
    async executeQuery() {
        const query = document.getElementById('sqlQuery').value.trim();
        
        if (!query) {
            this.showFeedback('Bitte gib eine SQL-Abfrage ein!', 'error');
            return;
        }
        
        this.showLoading(true);
        
        try {
            // Zuerst die Lösung überprüfen
            const checkResponse = await fetch('/api/check_solution', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    query: query,
                    chapter: this.currentChapter,
                    task: this.currentTask
                })
            });
            
            const result = await checkResponse.json();
            
            if (result.correct) {
                this.handleCorrectSolution(result);
            } else {
                this.handleIncorrectSolution(result);
            }
            
        } catch (error) {
            console.error('Fehler bei der Abfrage:', error);
            this.showFeedback('Ein Fehler ist aufgetreten. Versuche es erneut!', 'error');
        } finally {
            this.showLoading(false);
        }
    }
    
    async testQuery() {
        const query = document.getElementById('sqlQuery').value.trim();
        
        if (!query) {
            this.showFeedback('Bitte gib eine SQL-Abfrage ein!', 'error');
            return;
        }
        
        this.showLoading(true);
        
        try {
            const response = await fetch('/api/execute', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query: query })
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.displayQueryResult(result.result);
                this.showFeedback('Abfrage erfolgreich ausgeführt! Überprüfe das Ergebnis.', 'info');
            } else {
                this.showFeedback(result.result, 'error');
            }
            
        } catch (error) {
            console.error('Fehler beim Testen:', error);
            this.showFeedback('Ein Fehler ist aufgetreten beim Testen.', 'error');
        } finally {
            this.showLoading(false);
        }
    }
    
    handleCorrectSolution(result) {
        this.score += result.points || 10;
        this.completedTasks.push({ chapter: this.currentChapter, task: this.currentTask });
        
        document.getElementById('score').textContent = this.score;
        
        this.displayQueryResult(result.result);
        this.showFeedback(`🎉 ${result.message} (+${result.points || 10} Punkte)`, 'success');
        
        // Nächste Aufgabe verfügbar machen
        document.getElementById('nextBtn').style.display = 'inline-block';
        
        this.updateProgress();
        this.celebrateSuccess();
    }
    
    handleIncorrectSolution(result) {
        this.displayQueryResult(result.result);
        
        let feedbackMessage = result.message;
        if (result.hint) {
            feedbackMessage += `\n\n💡 Tipp: ${result.hint}`;
        }
        
        this.showFeedback(feedbackMessage, 'error');
    }
    
    displayQueryResult(data) {
        const resultDiv = document.getElementById('queryResult');
        
        if (!data || data.length === 0) {
            resultDiv.innerHTML = '<p><em>Keine Ergebnisse gefunden.</em></p>';
            return;
        }
        
        // Tabelle erstellen
        let table = '<table class="query-result-table">';
        
        // Header
        const headers = Object.keys(data[0]);
        table += '<thead><tr>';
        headers.forEach(header => {
            table += `<th>${header}</th>`;
        });
        table += '</tr></thead>';
        
        // Daten
        table += '<tbody>';
        data.forEach(row => {
            table += '<tr>';
            headers.forEach(header => {
                table += `<td>${row[header] !== null ? row[header] : '<em>NULL</em>'}</td>`;
            });
            table += '</tr>';
        });
        table += '</tbody></table>';
        
        resultDiv.innerHTML = table;
    }
    
    showFeedback(message, type) {
        const feedbackDiv = document.getElementById('feedback');
        const feedbackContent = document.getElementById('feedbackContent');
        
        feedbackContent.textContent = message;
        feedbackDiv.className = `feedback ${type}`;
        feedbackDiv.style.display = 'block';
        
        // Auto-hide nach 5 Sekunden bei Info-Nachrichten
        if (type === 'info') {
            setTimeout(() => {
                feedbackDiv.style.display = 'none';
            }, 5000);
        }
    }
    
    showLoading(show) {
        const buttons = document.querySelectorAll('.editor-buttons button');
        buttons.forEach(btn => {
            btn.disabled = show;
            if (show) {
                btn.style.opacity = '0.6';
            } else {
                btn.style.opacity = '1';
            }
        });
    }
      updateProgress() {
        // Berechne Fortschritt basierend auf aktuellen Kapitel
        const totalChapters = 40; // Alle 40 Kapitel
        const progressPercent = (this.currentChapter / totalChapters) * 100;
        
        document.getElementById('progress').style.width = `${progressPercent}%`;
    }
      celebrateSuccess() {
        // Kleine Celebration Animation für alle Charaktere
        const characters = document.querySelectorAll('.character-emoji');
        const crystal = document.querySelector('.crystal-emoji');
        
        characters.forEach(char => {
            char.style.animation = 'none';
            setTimeout(() => {
                char.style.animation = 'celebrate 1s ease-in-out';
            }, 10);
        });
        
        if (crystal) {
            crystal.style.animation = 'none';
            setTimeout(() => {
                crystal.style.animation = 'celebrate-glow 1s ease-in-out';
            }, 10);
        }
        
        // Füge CSS für celebrate Animation hinzu
        const style = document.createElement('style');
        style.textContent = `
            @keyframes celebrate {
                0%, 100% { transform: translateY(0px) rotate(0deg) scale(1); }
                25% { transform: translateY(-20px) rotate(-10deg) scale(1.1); }
                50% { transform: translateY(-30px) rotate(0deg) scale(1.2); }
                75% { transform: translateY(-20px) rotate(10deg) scale(1.1); }
            }
            @keyframes celebrate-glow {
                0%, 100% { 
                    transform: scale(1); 
                    text-shadow: 0 0 10px #667eea;
                }
                50% { 
                    transform: scale(1.3); 
                    text-shadow: 0 0 20px #764ba2, 0 0 30px #764ba2, 0 0 40px #764ba2;
                }
            }
        `;
        document.head.appendChild(style);
        
        // Füge temporäre Erfolgs-Partikel hinzu
        this.showSuccessParticles();
    }
    
    showSuccessParticles() {
        const particles = ['✨', '🌟', '💫', '⭐'];
        
        for (let i = 0; i < 8; i++) {
            const particle = document.createElement('div');
            particle.textContent = particles[Math.floor(Math.random() * particles.length)];
            particle.style.position = 'fixed';
            particle.style.left = Math.random() * window.innerWidth + 'px';
            particle.style.top = Math.random() * window.innerHeight + 'px';
            particle.style.fontSize = '2rem';
            particle.style.pointerEvents = 'none';
            particle.style.zIndex = '9999';
            particle.style.animation = 'float-away 2s ease-out forwards';
            
            document.body.appendChild(particle);
            
            setTimeout(() => {
                particle.remove();
            }, 2000);
        }
        
        // CSS für Partikel-Animation
        if (!document.getElementById('particle-styles')) {
            const particleStyle = document.createElement('style');
            particleStyle.id = 'particle-styles';
            particleStyle.textContent = `
                @keyframes float-away {
                    0% {
                        opacity: 1;
                        transform: translateY(0px) scale(0.5);
                    }
                    50% {
                        opacity: 1;
                        transform: translateY(-100px) scale(1);
                    }
                    100% {
                        opacity: 0;
                        transform: translateY(-200px) scale(0.5);
                    }
                }
            `;
            document.head.appendChild(particleStyle);
        }
    }
      nextTask() {
        // Prüfe ob es mehr Aufgaben in diesem Kapitel gibt
        const maxTasksPerChapter = {
            1: 6,  // Kapitel 1 hat 6 Aufgaben
            2: 8,  // Kapitel 2 hat 8 Aufgaben (Beispiel)
            3: 7   // etc.
        };
        
        const maxTasks = maxTasksPerChapter[this.currentChapter] || 6;
        
        if (this.currentTask < maxTasks) {
            this.currentTask++;
        } else {
            // Nächstes Kapitel
            this.currentChapter++;
            this.currentTask = 1;
        }
        
        this.loadStory();
        document.getElementById('nextBtn').style.display = 'none';
        document.getElementById('sqlQuery').value = '';
        document.getElementById('queryResult').innerHTML = '';
        document.getElementById('feedback').style.display = 'none';
        
        // Scrolle nach oben für bessere UX
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
      previousTask() {
        if (this.currentTask > 1) {
            this.currentTask--;
        } else if (this.currentChapter > 1) {
            this.currentChapter--;
            // Für alle Kapitel - setze auf Aufgabe 1 (alle Kapitel haben mindestens 1 Aufgabe)
            this.currentTask = 1;
        }
        
        this.loadStory();
        document.getElementById('sqlQuery').value = '';
        document.getElementById('queryResult').innerHTML = '';
        document.getElementById('feedback').style.display = 'none';
        
        // Navigation-Buttons aktualisieren
        this.updateNavigationButtons();
    }
    
    nextTask() {
        // Nächste Aufgabe oder nächstes Kapitel
        if (this.currentChapter < 40) {
            this.currentChapter++;
            this.currentTask = 1;
        }
        
        this.loadStory();
        document.getElementById('sqlQuery').value = '';
        document.getElementById('queryResult').innerHTML = '';
        document.getElementById('feedback').style.display = 'none';
        
        // Navigation-Buttons aktualisieren
        this.updateNavigationButtons();
    }
    
    updateNavigationButtons() {
        const prevBtn = document.getElementById('prevBtn');
        const nextBtn = document.getElementById('nextBtn');
        
        // Vorherige Button
        if (this.currentChapter === 1 && this.currentTask === 1) {
            prevBtn.style.display = 'none';        } else {
            prevBtn.style.display = 'inline-block';
        }
        
        // Nächste Button
        if (this.currentChapter >= 40) {
            nextBtn.style.display = 'none';
        } else {
            nextBtn.style.display = 'inline-block';
        }
    }
}

// Globale Funktionen für HTML-Event-Handler
function showHint() {
    const hintDiv = document.getElementById('hintText');
    if (hintDiv.style.display === 'none') {
        hintDiv.style.display = 'block';
    } else {
        hintDiv.style.display = 'none';
    }
}

function showTables() {
    document.getElementById('tablesModal').style.display = 'block';
}

function hideTables() {
    document.getElementById('tablesModal').style.display = 'none';
}

function executeQuery() {
    game.executeQuery();
}

function testQuery() {
    game.testQuery();
}

function nextTask() {
    game.nextTask();
}

function previousTask() {
    game.previousTask();
}

// Modal Event Handlers
window.onclick = function(event) {
    const modal = document.getElementById('tablesModal');
    if (event.target == modal) {
        modal.style.display = 'none';
    }
}

// Spiel initialisieren wenn DOM geladen ist
document.addEventListener('DOMContentLoaded', function() {
    window.game = new SQLAdventureGame();
});

// Keyboard Shortcuts
document.addEventListener('keydown', function(e) {
    // Escape zum Schließen von Modals
    if (e.key === 'Escape') {
        document.getElementById('tablesModal').style.display = 'none';
    }
    
    // F1 für Hilfe
    if (e.key === 'F1') {
        e.preventDefault();
        showTables();
    }
});
