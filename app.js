// ===================================
// PROJECT DATA
// ===================================
const projectsData = [
    {
        id: 1,
        name: "YT Music / Video Downloader",
        icon: "fab fa-youtube",
        version: "v2.1.0",
        size: "12.4 MB",
        shortDesc: "High-speed YouTube downloader with playlist support and format selection.",
        fullDesc: "A powerful desktop application that leverages yt-dlp to download videos and audio from YouTube at maximum quality. Features include MP3/MP4 format selection, batch playlist downloads, real-time progress tracking, and an intuitive GUI built with Tkinter.",
        features: [
            "Download videos in highest quality",
            "Extract audio as MP3 files",
            "Support for entire playlists",
            "Real-time download progress",
            "Format and quality selection",
            "Clean and intuitive interface"
        ],
        tech: ["Python", "yt-dlp", "Tkinter", "FFmpeg"],
        requirements: ["Windows 10/11", "Python 3.8+", "4GB RAM", "FFmpeg installed"],
        file: "yt_downloader.py"
    },
    {
        id: 2,
        name: "Input Recorder & Player",
        icon: "fas fa-keyboard",
        version: "v1.0.5",
        size: "4.2 MB",
        shortDesc: "Record and replay keyboard and mouse actions for automation and testing.",
        fullDesc: "Automate repetitive tasks by recording your keyboard inputs and mouse movements with precision. This tool captures every action and allows you to replay them exactly as performed, making it perfect for automation, software testing, and productivity enhancement.",
        features: [
            "Record keyboard inputs",
            "Track mouse movements and clicks",
            "High-precision replay",
            "Save and load recordings",
            "Loop playback support",
            "Hotkey controls"
        ],
        tech: ["Python", "pynput", "JSON", "Tkinter"],
        requirements: ["Windows 10/11", "Python 3.8+", "2GB RAM"],
        file: "recorder.py"
    },
    {
        id: 3,
        name: "Eye Detection Alarm",
        icon: "fas fa-eye",
        version: "v1.2.0",
        size: "45.8 MB",
        shortDesc: "AI-powered drowsiness detection system with customizable alerts.",
        fullDesc: "Stay alert and focused with this computer vision-powered tool that monitors your eyes in real-time. Using OpenCV and dlib, it detects when your eyes are closed for extended periods and triggers a loud alarm to prevent drowsiness during study sessions or late-night work.",
        features: [
            "Real-time face detection",
            "Eye state monitoring",
            "Customizable alarm sounds",
            "Sensitivity adjustment",
            "Live camera feed display",
            "Low resource usage"
        ],
        tech: ["Python", "OpenCV", "dlib", "pygame"],
        requirements: ["Windows 10/11", "Python 3.8+", "Webcam", "4GB RAM"],
        file: "eye_alarm.py"
    },
    {
        id: 4,
        name: "Ad-Free Music Player",
        icon: "fas fa-music",
        version: "v2.0.1",
        size: "15.1 MB",
        shortDesc: "Stream YouTube music without ads with full playback controls.",
        fullDesc: "Your personal music hub that streams audio directly from YouTube without any advertisements. Built with yt-dlp and pygame, it provides a clean listening experience with standard playback controls, queue management, shuffle functionality, and a minimalist interface.",
        features: [
            "Ad-free music streaming",
            "Queue management system",
            "Skip and shuffle controls",
            "High-quality audio playback",
            "Search and play instantly",
            "Minimalist user interface"
        ],
        tech: ["Python", "yt-dlp", "pygame", "Tkinter"],
        requirements: ["Windows 10/11", "Python 3.8+", "Internet connection", "4GB RAM"],
        file: "music_player.py"
    },
    {
        id: 5,
        name: "Voice-to-Notes Tool",
        icon: "fas fa-microphone",
        version: "v1.1.0",
        size: "8.9 MB",
        shortDesc: "High-accuracy speech-to-text application for productive note-taking.",
        fullDesc: "Transform your spoken words into clean, organized text notes instantly. Inspired by Windows+H, this tool uses advanced speech recognition to provide high-accuracy dictation with auto-formatting, making it perfect for writers, students, and professionals who prefer voice input.",
        features: [
            "High-accuracy speech recognition",
            "Real-time dictation",
            "Auto-formatting and punctuation",
            "Export to TXT/DOCX formats",
            "Multi-language support",
            "Continuous listening mode"
        ],
        tech: ["Python", "SpeechRecognition", "pyaudio", "Tkinter"],
        requirements: ["Windows 10/11", "Python 3.8+", "Microphone", "2GB RAM"],
        file: "voice_notes.py"
    }
];

// ===================================
// DOM ELEMENTS
// ===================================
const projectsGrid = document.getElementById('projectsGrid');
const modal = document.getElementById('projectModal');
const modalContent = document.getElementById('modalContent');
const modalClose = document.getElementById('modalClose');
const themeToggle = document.getElementById('themeToggle');
const mobileToggle = document.getElementById('mobileToggle');
const navMenu = document.getElementById('navMenu');

// ===================================
// RENDER PROJECTS
// ===================================
function renderProjects() {
    projectsGrid.innerHTML = projectsData.map(project => `
        <div class="project-card" onclick="openModal(${project.id})">
            <div class="project-header">
                <div class="project-icon">
                    <i class="${project.icon}"></i>
                </div>
                <span class="project-version">${project.version}</span>
            </div>
            
            <h3 class="project-title">${project.name}</h3>
            <p class="project-description">${project.shortDesc}</p>
            
            <div class="project-features">
                ${project.features.slice(0, 3).map(feature =>
        `<span class="feature-tag"><i class="fas fa-check"></i> ${feature}</span>`
    ).join('')}
            </div>
            
            <div class="project-tech">
                ${project.tech.map(tech =>
        `<span class="tech-badge">${tech}</span>`
    ).join('')}
            </div>
            
            <div class="project-actions">
                <button class="btn btn-primary btn-small" onclick="event.stopPropagation(); openModal(${project.id})">
                    <i class="fas fa-info-circle"></i>
                    <span>Details</span>
                </button>
                <a href="downloads/${project.file}" download class="btn btn-secondary btn-small" onclick="event.stopPropagation()">
                    <i class="fas fa-download"></i>
                    <span>Download</span>
                </a>
            </div>
        </div>
    `).join('');
}

// ===================================
// MODAL FUNCTIONS
// ===================================
function openModal(projectId) {
    const project = projectsData.find(p => p.id === projectId);
    if (!project) return;

    modalContent.innerHTML = `
        <div class="modal-header" style="margin-bottom: 2rem;">
            <div style="display: flex; align-items: center; gap: 1.5rem; margin-bottom: 1rem;">
                <div class="project-icon">
                    <i class="${project.icon}"></i>
                </div>
                <div>
                    <h2 style="font-size: 2rem; margin-bottom: 0.5rem;">${project.name}</h2>
                    <p style="color: var(--text-secondary);">Version ${project.version} • ${project.size}</p>
                </div>
            </div>
        </div>
        
        <div style="display: grid; grid-template-columns: 1.5fr 1fr; gap: 2rem; margin-bottom: 2rem;">
            <div>
                <h3 style="margin-bottom: 1rem; color: var(--primary);">Overview</h3>
                <p style="color: var(--text-secondary); line-height: 1.8; margin-bottom: 2rem;">${project.fullDesc}</p>
                
                <h3 style="margin-bottom: 1rem; color: var(--primary);">Key Features</h3>
                <ul style="list-style: none; padding: 0;">
                    ${project.features.map(feature => `
                        <li style="display: flex; align-items: start; gap: 0.75rem; margin-bottom: 0.75rem;">
                            <i class="fas fa-check-circle" style="color: var(--primary); margin-top: 0.25rem;"></i>
                            <span style="color: var(--text-secondary);">${feature}</span>
                        </li>
                    `).join('')}
                </ul>
            </div>
            
            <div>
                <h3 style="margin-bottom: 1rem; color: var(--primary);">System Requirements</h3>
                <ul style="list-style: none; padding: 0; margin-bottom: 2rem;">
                    ${project.requirements.map(req => `
                        <li style="display: flex; align-items: center; gap: 0.75rem; margin-bottom: 0.5rem; color: var(--text-secondary);">
                            <i class="fas fa-circle" style="font-size: 0.5rem; color: var(--primary);"></i>
                            <span>${req}</span>
                        </li>
                    `).join('')}
                </ul>
                
                <div style="background: var(--bg-secondary); padding: 1.5rem; border-radius: 12px; border: 1px solid var(--border);">
                    <h4 style="margin-bottom: 1rem;">Download Options</h4>
                    <div style="display: flex; flex-direction: column; gap: 0.75rem;">
                        <a href="downloads/${project.file}" download class="btn btn-primary" style="justify-content: center; width: 100%;">
                            <i class="fas fa-file-code"></i>
                            <span>Download Source (.py)</span>
                        </a>
                        <button class="btn btn-secondary" style="justify-content: center; width: 100%; opacity: 0.5; cursor: not-allowed;" disabled>
                            <i class="fas fa-file-archive"></i>
                            <span>Executable (Coming Soon)</span>
                        </button>
                    </div>
                    <p style="font-size: 0.75rem; color: var(--text-muted); margin-top: 1rem; text-align: center; font-style: italic;">
                        Watermark: Nikhil from Anurag University
                    </p>
                </div>
                
                <div style="margin-top: 1.5rem; padding: 1rem; background: rgba(99, 102, 241, 0.1); border-radius: 8px; border: 1px solid var(--primary);">
                    <p style="font-size: 0.875rem; color: var(--text-secondary); margin: 0;">
                        <i class="fas fa-info-circle" style="color: var(--primary);"></i>
                        For educational and personal use only
                    </p>
                </div>
            </div>
        </div>
        
        <div style="background: var(--bg-secondary); padding: 1.5rem; border-radius: 12px; border: 1px solid var(--border);">
            <h4 style="margin-bottom: 1rem;">Tech Stack</h4>
            <div style="display: flex; flex-wrap: wrap; gap: 0.75rem;">
                ${project.tech.map(tech => `
                    <span class="tech-badge" style="padding: 0.5rem 1rem; font-size: 0.875rem;">${tech}</span>
                `).join('')}
            </div>
        </div>
    `;

    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeModal() {
    modal.classList.remove('active');
    document.body.style.overflow = '';
}

// ===================================
// THEME TOGGLE
// ===================================
function toggleTheme() {
    document.body.classList.toggle('light-theme');
    const isLight = document.body.classList.contains('light-theme');
    themeToggle.innerHTML = `<i class="fas fa-${isLight ? 'moon' : 'sun'}"></i>`;
    localStorage.setItem('theme', isLight ? 'light' : 'dark');
}

function loadTheme() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        document.body.classList.add('light-theme');
        themeToggle.innerHTML = '<i class="fas fa-moon"></i>';
    }
}

// ===================================
// MOBILE MENU
// ===================================
function toggleMobileMenu() {
    navMenu.classList.toggle('active');
    mobileToggle.classList.toggle('active');
}

// ===================================
// SMOOTH SCROLL
// ===================================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            // Close mobile menu if open
            navMenu.classList.remove('active');
            mobileToggle.classList.remove('active');
        }
    });
});

// ===================================
// EVENT LISTENERS
// ===================================
themeToggle.addEventListener('click', toggleTheme);
mobileToggle.addEventListener('click', toggleMobileMenu);
modalClose.addEventListener('click', closeModal);
modal.querySelector('.modal-overlay').addEventListener('click', closeModal);

// Close modal on escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('active')) {
        closeModal();
    }
});

// ===================================
// INITIALIZATION
// ===================================
document.addEventListener('DOMContentLoaded', () => {
    renderProjects();
    loadTheme();
});
