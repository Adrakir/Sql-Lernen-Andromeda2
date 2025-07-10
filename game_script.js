        // Globale Variablen
        let currentChapter = 1;
        let currentTask = 1;
        let totalScore = 0;

        // Spiel initialisieren - einfache Version
        window.addEventListener('load', function() {
            console.log('Window loaded - Initializing game');
            
            // Navigation initial verstecken
            const prevBtn = document.getElementById('prevBtn');
            const nextBtn = document.getElementById('nextBtn');
            if (prevBtn) prevBtn.style.display = 'none';
            if (nextBtn) nextBtn.style.display = 'none';
            
            // Story für Kapitel 1 direkt setzen
            loadStoryChapter1();
            updateProgress();
        });

        function loadStoryChapter1() {
            console.log('Loading story for chapter 1 directly');
            
            // Direkte Werte für Kapitel 1 setzen
            const titleElement = document.getElementById('storyTitle');
            const textElement = document.getElementById('storyText');
            const taskElement = document.getElementById('taskDescription');
            const imgElement = document.getElementById('chapterImage');
            
            if (titleElement) {
                titleElement.textContent = 'Die geheimnisvolle Karte';
                console.log('Title set');
            }
            
            if (textElement) {
                textElement.textContent = 'An einem sonnigen Nachmittag entdecken die besten Freundinnen Maja und Sophie eine alte Pergamentrolle in einer Eiche im verwunschenen Fliederwald. Auf der Karte ist ein Pfad zu einem Stern gezeichnet, mit den Worten: "Wo die Logik spricht, das Dunkel bricht." Der Pfad führt sie zu einem Steinsockel, auf dem ein milchig-weißer Kristall ruht. Als sie ihn berühren, erwacht er zum Leben. "Ich bin der Orakel-Kristall", flüstert eine Stimme in ihren Köpfen. "Stellt mir Fragen in der alten Sprache, um eure Reise zu beginnen." Sophie hat eine Idee: "Fragen wir ihn, wohin uns der Stern auf der Karte führen soll!"';
                console.log('Text set');
            }
            
            if (taskElement) {
                taskElement.textContent = 'Orakel, zeige uns den Namen des Ortes, der auf der Karte mit einem "Stern" markiert ist.';
                console.log('Task set');
            }
            
            if (imgElement) {
                imgElement.src = '/bilder/Bild1.png';
                imgElement.style.display = 'block';
                console.log('Image set to:', imgElement.src);
            }
            
            // Charaktere für Kapitel 1 anzeigen
            updateCharacters(['Maja', 'Sophie', 'Orakelkristall']);
        }

        // Story laden (für andere Kapitel)
        function loadStory(chapter) {
            if (chapter === 1) {
                loadStoryChapter1();
                return;
            }
            
            console.log('Loading story for chapter:', chapter);
            fetch(`/api/story/${chapter}`)
                .then(response => {
                    console.log('Response status:', response.status);
                    return response.json();
                })
                .then(data => {
                    console.log('Story data received:', data);
                    
                    // Elemente holen und prüfen
                    const titleElement = document.getElementById('storyTitle');
                    const textElement = document.getElementById('storyText');
                    const taskElement = document.getElementById('taskDescription');
                    
                    // Inhalte setzen
                    if (titleElement) {
                        titleElement.textContent = data.title || 'Kapitel ' + chapter;
                    }
                    
                    if (textElement) {
                        textElement.textContent = data.text || 'Story wird geladen...';
                    }
                    
                    if (taskElement) {
                        taskElement.textContent = data.task || 'Aufgabe wird geladen...';
                    }
                    
                    // Bild anzeigen
                    if (data.image) {
                        const img = document.getElementById('chapterImage');
                        if (img) {
                            img.src = `/bilder/${data.image}`;
                            img.style.display = 'block';
                        }
                    }
                    
                    // Charaktere anzeigen/verstecken
                    updateCharacters(data.characters || []);
                    
                    // Hints und Lösungsbuttons zurücksetzen
                    const hintElement = document.getElementById('hintText');
                    if (hintElement) hintElement.style.display = 'none';
                    
                    const solutionElement = document.getElementById('solutionText');
                    if (solutionElement) solutionElement.style.display = 'none';
                    
                    // Navigation aktualisieren
                    updateNavigation();
                })
                .catch(error => {
                    console.error('Fehler beim Laden der Story:', error);
                    const titleElement = document.getElementById('storyTitle');
                    const textElement = document.getElementById('storyText');
                    
                    if (titleElement) titleElement.textContent = 'Fehler beim Laden';
                    if (textElement) textElement.textContent = 'Fehler beim Laden der Story: ' + error.message;
                });
        }

        // Charaktere aktualisieren
        function updateCharacters(characters) {
            const allCharacters = document.querySelectorAll('.character');
            allCharacters.forEach(char => {
                char.style.opacity = '0.3';
            });
            
            characters.forEach(charName => {
                const charElement = document.querySelector(`.character.${charName.toLowerCase()}`);
                if (charElement) {
                    charElement.style.opacity = '1.0';
                }
            });
        }

        // Fortschritt aktualisieren
        function updateProgress() {
            const progress = (currentChapter / 40) * 100;
            const progressElement = document.getElementById('progress');
            if (progressElement) {
                progressElement.style.width = progress + '%';
            }
        }

        // Navigation aktualisieren
        function updateNavigation() {
            const prevBtn = document.getElementById('prevBtn');
            const nextBtn = document.getElementById('nextBtn');
            
            if (prevBtn) {
                if (currentChapter <= 1) {
                    prevBtn.style.display = 'none';
                } else {
                    prevBtn.style.display = 'inline-block';
                    prevBtn.textContent = `⬅️ Kapitel ${currentChapter - 1}`;
                }
            }
            
            if (nextBtn) {
                nextBtn.style.display = 'none'; // Verstecken bis Aufgabe gelöst
            }
        }

        // Tipp anzeigen
        function showHint() {
            fetch(`/api/hint/${currentChapter}`)
                .then(response => response.json())
                .then(data => {
                    const hintDiv = document.getElementById('hintText');
                    hintDiv.innerHTML = `<h4>💡 Tipp:</h4><p>${data.hint || 'Kein Tipp verfügbar.'}</p>`;
                    hintDiv.style.display = 'block';
                })
                .catch(error => {
                    console.error('Fehler beim Laden des Tipps:', error);
                    document.getElementById('hintText').innerHTML = '<h4>💡 Tipp:</h4><p>Fehler beim Laden des Tipps.</p>';
                    document.getElementById('hintText').style.display = 'block';
                });
        }

        function showSolution() {
            fetch(`/api/solution/${currentChapter}`)
                .then(response => response.json())
                .then(data => {
                    const solutionDiv = document.getElementById('solutionText');
                    solutionDiv.innerHTML = `
                        <h4>💡 Lösung:</h4>
                        <div class="sql-code">${data.sql}</div>
                        <p><strong>Erklärung:</strong> ${data.explanation}</p>
                        <button class="btn btn-copy" onclick="copySolution('${data.sql}')">📋 Code kopieren</button>
                    `;
                    solutionDiv.style.display = 'block';
                })
                .catch(error => {
                    console.error('Fehler beim Laden der Lösung:', error);
                    document.getElementById('solutionText').innerHTML = '<p>Fehler beim Laden der Lösung.</p>';
                    document.getElementById('solutionText').style.display = 'block';
                });
        }

        // SQL-Code kopieren
        function copySolution(sql) {
            document.getElementById('sqlQuery').value = sql;
            alert('✅ SQL-Code wurde in den Editor eingefügt!');
        }

        // SQL-Query ausführen
        function executeQuery() {
            const query = document.getElementById('sqlQuery').value.trim();
            if (!query) {
                alert('Bitte gib eine SQL-Abfrage ein!');
                return;
            }
            
            // Orakel-Sprech-Bubble aktualisieren
            document.getElementById('orakelSpeech').textContent = 'Ich analysiere deine Abfrage...';
            
            fetch('/api/check_solution', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    query: query,
                    chapter: currentChapter,
                    task: currentTask
                })
            })
            .then(response => response.json())
            .then(data => {
                showResult(data);
                if (data.correct) {
                    totalScore += data.points || 10;
                    document.getElementById('score').textContent = totalScore;
                    document.getElementById('orakelSpeech').textContent = data.message;
                    
                    // Zeige "Weiter" Button
                    setTimeout(() => {
                        const nextBtn = document.getElementById('nextBtn');
                        if (nextBtn && currentChapter < 40) {
                            nextBtn.style.display = 'inline-block';
                            nextBtn.textContent = `Weiter zu Kapitel ${currentChapter + 1} ➡️`;
                        }
                    }, 2000);
                } else {
                    document.getElementById('orakelSpeech').textContent = 'Versuche es nochmal! ' + (data.message || '');
                }
            })
            .catch(error => {
                console.error('Fehler beim Überprüfen der Lösung:', error);
                showResult({success: false, error: 'Verbindungsfehler'});
            });
        }

        // Query testen
        function testQuery() {
            const query = document.getElementById('sqlQuery').value.trim();
            if (!query) {
                alert('Bitte gib eine SQL-Abfrage ein!');
                return;
            }
            
            fetch('/api/execute', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({query: query})
            })
            .then(response => response.json())
            .then(data => {
                showResult(data);
            })
            .catch(error => {
                console.error('Fehler beim Ausführen der Abfrage:', error);
                showResult({success: false, error: 'Verbindungsfehler'});
            });
        }

        // Ergebnis anzeigen
        function showResult(data) {
            const resultDiv = document.getElementById('queryResult');
            const feedbackDiv = document.getElementById('feedback');
            
            if (data.success || data.correct) {
                let html = '<div class="result-success">';
                if (data.result && data.result.length > 0) {
                    html += '<table border="1"><thead><tr>';
                    for (let key in data.result[0]) {
                        html += `<th>${key}</th>`;
                    }
                    html += '</tr></thead><tbody>';
                    data.result.forEach(row => {
                        html += '<tr>';
                        for (let key in row) {
                            html += `<td>${row[key]}</td>`;
                        }
                        html += '</tr>';
                    });
                    html += '</tbody></table>';
                } else {
                    html += '<p>Abfrage erfolgreich ausgeführt, aber keine Ergebnisse gefunden.</p>';
                }
                html += '</div>';
                resultDiv.innerHTML = html;
                
                if (data.correct) {
                    feedbackDiv.innerHTML = `<div class="feedback-success">${data.message}</div>`;
                    feedbackDiv.style.display = 'block';
                }
            } else {
                resultDiv.innerHTML = `<div class="result-error">Fehler: ${data.error}</div>`;
            }
        }

        // Navigation
        function nextTask() {
            if (currentChapter < 40) {
                currentChapter++;
                loadStory(currentChapter);
                updateProgress();
                updateNavigation();
                
                // Eingabefeld leeren
                document.getElementById('sqlQuery').value = '';
                
                // Feedback verstecken
                document.getElementById('feedback').style.display = 'none';
                document.getElementById('queryResult').innerHTML = '';
            }
        }

        function previousTask() {
            if (currentChapter > 1) {
                currentChapter--;
                loadStory(currentChapter);
                updateProgress();
                updateNavigation();
                
                // Eingabefeld leeren
                document.getElementById('sqlQuery').value = '';
                
                // Feedback verstecken
                document.getElementById('feedback').style.display = 'none';
                document.getElementById('queryResult').innerHTML = '';
            }
        }

        // Tabellen anzeigen
        function showTables() {
            window.open('/api/tables', '_blank');
        }
