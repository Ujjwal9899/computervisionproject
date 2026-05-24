// NeuroHire AI - Main JavaScript

// Theme Toggle
const themeToggle = document.getElementById('themeToggle');
themeToggle.addEventListener('click', () => {
    document.body.dataset.theme = document.body.dataset.theme === 'dark' ? 'light' : 'dark';
    themeToggle.innerHTML = document.body.dataset.theme === 'dark' 
        ? '<i class="fas fa-sun"></i>' 
        : '<i class="fas fa-moon"></i>';
});

// Smooth Scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// Active Navigation
const sections = document.querySelectorAll('section');
const navLinks = document.querySelectorAll('.nav-link');

window.addEventListener('scroll', () => {
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        if (scrollY >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });

    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
});

// Webcam Functionality
let webcamStream = null;
const webcam = document.getElementById('webcam');
const overlay = document.getElementById('overlay');
const toggleCamera = document.getElementById('toggleCamera');

async function startWebcam() {
    try {
        webcamStream = await navigator.mediaDevices.getUserMedia({ 
            video: { width: 1280, height: 720 } 
        });
        webcam.srcObject = webcamStream;
        toggleCamera.innerHTML = '<i class="fas fa-video-slash"></i>';
        startEmotionDetection();
    } catch (error) {
        console.error('Webcam access denied:', error);
        alert('Please allow camera access to use emotion detection');
    }
}

function stopWebcam() {
    if (webcamStream) {
        webcamStream.getTracks().forEach(track => track.stop());
        webcam.srcObject = null;
        toggleCamera.innerHTML = '<i class="fas fa-video"></i>';
    }
}

toggleCamera.addEventListener('click', () => {
    if (webcamStream) {
        stopWebcam();
    } else {
        startWebcam();
    }
});

// Simulated Emotion Detection
function startEmotionDetection() {
    setInterval(() => {
        updateEmotions();
    }, 2000);
}

function updateEmotions() {
    const emotions = [
        { name: 'Happy', value: Math.random() * 100 },
        { name: 'Neutral', value: Math.random() * 50 },
        { name: 'Surprised', value: Math.random() * 30 },
        { name: 'Sad', value: Math.random() * 20 },
        { name: 'Angry', value: Math.random() * 15 }
    ];

    // Normalize to 100%
    const total = emotions.reduce((sum, e) => sum + e.value, 0);
    emotions.forEach(emotion => {
        emotion.value = (emotion.value / total) * 100;
    });

    // Update UI
    const emotionItems = document.querySelectorAll('.emotion-item');
    emotionItems.forEach((item, index) => {
        const value = emotions[index].value.toFixed(0);
        item.querySelector('.emotion-value').textContent = `${value}%`;
        item.querySelector('.progress-fill').style.width = `${value}%`;
    });
}

// Personality Radar Chart
const ctx = document.getElementById('personalityChart');
if (ctx) {
    const personalityChart = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Openness', 'Conscientiousness', 'Extraversion', 'Agreeableness', 'Neuroticism'],
            datasets: [{
                label: 'Your Personality',
                data: [85, 72, 68, 78, 45],
                backgroundColor: 'rgba(102, 126, 234, 0.2)',
                borderColor: 'rgba(102, 126, 234, 1)',
                borderWidth: 2,
                pointBackgroundColor: 'rgba(102, 126, 234, 1)',
                pointBorderColor: '#fff',
                pointHoverBackgroundColor: '#fff',
                pointHoverBorderColor: 'rgba(102, 126, 234, 1)'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        stepSize: 20,
                        color: 'rgba(255, 255, 255, 0.7)'
                    },
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    pointLabels: {
                        color: 'rgba(255, 255, 255, 0.9)',
                        font: {
                            size: 12,
                            weight: 'bold'
                        }
                    }
                }
            },
            plugins: {
                legend: {
                    display: false
                }
            }
        }
    });
}

// Start Analysis Button
function startAnalysis() {
    document.getElementById('analysis').scrollIntoView({ behavior: 'smooth' });
    setTimeout(() => {
        if (!webcamStream) {
            startWebcam();
        }
    }, 500);
}

// Face Detection Simulation (using Canvas)
function drawFaceDetection() {
    if (!overlay || !webcam) return;
    
    const ctx = overlay.getContext('2d');
    overlay.width = webcam.videoWidth;
    overlay.height = webcam.videoHeight;
    
    function draw() {
        if (!webcamStream) return;
        
        ctx.clearRect(0, 0, overlay.width, overlay.height);
        
        // Simulate face detection box
        const centerX = overlay.width / 2;
        const centerY = overlay.height / 2;
        const boxWidth = 300;
        const boxHeight = 400;
        
        ctx.strokeStyle = '#667eea';
        ctx.lineWidth = 3;
        ctx.strokeRect(
            centerX - boxWidth / 2,
            centerY - boxHeight / 2,
            boxWidth,
            boxHeight
        );
        
        // Draw corner markers
        const cornerLength = 20;
        ctx.strokeStyle = '#f093fb';
        ctx.lineWidth = 4;
        
        // Top-left
        ctx.beginPath();
        ctx.moveTo(centerX - boxWidth / 2, centerY - boxHeight / 2 + cornerLength);
        ctx.lineTo(centerX - boxWidth / 2, centerY - boxHeight / 2);
        ctx.lineTo(centerX - boxWidth / 2 + cornerLength, centerY - boxHeight / 2);
        ctx.stroke();
        
        // Top-right
        ctx.beginPath();
        ctx.moveTo(centerX + boxWidth / 2 - cornerLength, centerY - boxHeight / 2);
        ctx.lineTo(centerX + boxWidth / 2, centerY - boxHeight / 2);
        ctx.lineTo(centerX + boxWidth / 2, centerY - boxHeight / 2 + cornerLength);
        ctx.stroke();
        
        // Bottom-left
        ctx.beginPath();
        ctx.moveTo(centerX - boxWidth / 2, centerY + boxHeight / 2 - cornerLength);
        ctx.lineTo(centerX - boxWidth / 2, centerY + boxHeight / 2);
        ctx.lineTo(centerX - boxWidth / 2 + cornerLength, centerY + boxHeight / 2);
        ctx.stroke();
        
        // Bottom-right
        ctx.beginPath();
        ctx.moveTo(centerX + boxWidth / 2 - cornerLength, centerY + boxHeight / 2);
        ctx.lineTo(centerX + boxWidth / 2, centerY + boxHeight / 2);
        ctx.lineTo(centerX + boxWidth / 2, centerY + boxHeight / 2 - cornerLength);
        ctx.stroke();
        
        requestAnimationFrame(draw);
    }
    
    webcam.addEventListener('loadeddata', () => {
        draw();
    });
}

drawFaceDetection();

// Career Card Interactions
document.querySelectorAll('.btn-career').forEach(btn => {
    btn.addEventListener('click', function() {
        const careerName = this.parentElement.querySelector('h3').textContent;
        alert(`Detailed information for ${careerName} coming soon!`);
    });
});

// Interview Coach
document.querySelector('.btn-coach')?.addEventListener('click', function() {
    const questions = [
        "Tell me about a time when you solved a complex problem.",
        "How do you handle working under pressure?",
        "Describe your ideal work environment.",
        "What are your long-term career goals?",
        "How do you approach learning new technologies?"
    ];
    
    const randomQuestion = questions[Math.floor(Math.random() * questions.length)];
    alert(`Practice Question:\n\n${randomQuestion}\n\nTake 2 minutes to prepare your answer!`);
});

// Animate on Scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

document.querySelectorAll('.glass-card, .career-card').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'all 0.6s ease-out';
    observer.observe(el);
});

// Initialize
console.log('NeuroHire AI initialized successfully!');
console.log('Features: Emotion Detection, Personality Analysis, Career Matching');
