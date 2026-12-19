(() => {
    const menuButton = document.querySelector("[data-menu-toggle]");
    const menu = document.querySelector("[data-menu]");
    if (menuButton && menu) {
        menuButton.addEventListener("click", () => {
            const expanded = menuButton.getAttribute("aria-expanded") === "true";
            menuButton.setAttribute("aria-expanded", String(!expanded));
            menu.classList.toggle("is-open", !expanded);
        });
    }

    document.querySelectorAll("[data-elapsed]").forEach((clock) => {
        const start = new Date(clock.dataset.elapsed).getTime();
        const update = () => {
            const seconds = Math.max(0, Math.floor((Date.now() - start) / 1000));
            const hours = String(Math.floor(seconds / 3600)).padStart(2, "0");
            const minutes = String(Math.floor((seconds % 3600) / 60)).padStart(2, "0");
            const remainder = String(seconds % 60).padStart(2, "0");
            clock.textContent = `${hours}:${minutes}:${remainder}`;
        };
        update();
        window.setInterval(update, 1000);
    });

    const breathRoot = document.querySelector("[data-breathing]");
    if (breathRoot) {
        const orb = breathRoot.querySelector("[data-breath-orb]");
        const label = breathRoot.querySelector("[data-breath-label]");
        const count = breathRoot.querySelector("[data-breath-count]");
        const startButton = breathRoot.querySelector("[data-breath-start]");
        const stopButton = breathRoot.querySelector("[data-breath-stop]");
        let timer = null;
        const phases = [
            { name: "Tarik napas", seconds: 4, className: "inhale" },
            { name: "Tahan lembut", seconds: 2, className: "hold" },
            { name: "Hembuskan", seconds: 6, className: "exhale" },
        ];
        let phaseIndex = 0;
        let remaining = 0;
        const stop = () => {
            window.clearInterval(timer);
            timer = null;
            orb.className = "breath-orb";
            label.textContent = "Siap";
            count.textContent = "Ikuti ritmemu sendiri.";
            startButton.hidden = false;
            stopButton.hidden = true;
        };
        const tick = () => {
            if (remaining <= 0) {
                phaseIndex = (phaseIndex + 1) % phases.length;
                const phase = phases[phaseIndex];
                remaining = phase.seconds;
                orb.className = `breath-orb ${phase.className}`;
                label.textContent = phase.name;
            }
            count.textContent = `Lanjutkan selama ${remaining} detik`;
            remaining -= 1;
        };
        startButton.addEventListener("click", () => {
            phaseIndex = phases.length - 1;
            remaining = 0;
            startButton.hidden = true;
            stopButton.hidden = false;
            tick();
            timer = window.setInterval(tick, 1000);
        });
        stopButton.addEventListener("click", stop);
    }

    const soundButton = document.querySelector("[data-sound-toggle]");
    if (soundButton) {
        const status = document.querySelector("[data-sound-status]");
        const wave = document.querySelector(".sound-wave");
        const volume = document.querySelector("[data-sound-volume]");
        let audioContext = null;
        let oscillators = [];
        let gain = null;
        const stopSound = () => {
            oscillators.forEach((oscillator) => oscillator.stop());
            oscillators = [];
            if (gain && audioContext) gain.disconnect();
            gain = null;
        };
        soundButton.addEventListener("click", async () => {
            if (soundButton.getAttribute("aria-pressed") === "true") {
                stopSound();
                soundButton.setAttribute("aria-pressed", "false");
                soundButton.textContent = "▶ Putar suara";
                status.textContent = "Suara ambient dijeda.";
                wave.classList.remove("playing");
                return;
            }
            const AudioContext = window.AudioContext || window.webkitAudioContext;
            if (!AudioContext) {
                status.textContent = "Browser ini belum mendukung suara ambient.";
                return;
            }
            audioContext = audioContext || new AudioContext();
            await audioContext.resume();
            gain = audioContext.createGain();
            gain.gain.value = Number(volume.value);
            gain.connect(audioContext.destination);
            [110, 164.81, 220].forEach((frequency, index) => {
                const oscillator = audioContext.createOscillator();
                const layerGain = audioContext.createGain();
                oscillator.type = "sine";
                oscillator.frequency.value = frequency;
                layerGain.gain.value = index === 0 ? 0.45 : 0.13;
                oscillator.connect(layerGain).connect(gain);
                oscillator.start();
                oscillators.push(oscillator);
            });
            soundButton.setAttribute("aria-pressed", "true");
            soundButton.textContent = "Ⅱ Jeda suara";
            status.textContent = "Suara lembut aktif di perangkatmu. Atur volume sesuai kenyamanan.";
            wave.classList.add("playing");
        });
        volume.addEventListener("input", () => {
            if (gain && audioContext) gain.gain.setTargetAtTime(Number(volume.value), audioContext.currentTime, .08);
        });
        window.addEventListener("pagehide", stopSound);
    }

    document.querySelectorAll("[data-counter]").forEach((counter) => {
        const field = document.getElementById(counter.dataset.counter);
        if (!field) return;
        const update = () => { counter.textContent = `${field.value.length} / 2000 karakter`; };
        field.addEventListener("input", update);
        update();
    });

    const body = document.body;
    let reminderTimer = null;
    const scheduleReminder = () => {
        if (body.dataset.reminderEnabled !== "true" || !("Notification" in window) || Notification.permission !== "granted") return;
        window.clearTimeout(reminderTimer);
        const [hours, minutes] = (body.dataset.reminderTime || "22:00").split(":").map(Number);
        const nextReminder = new Date();
        nextReminder.setHours(hours, minutes, 0, 0);
        if (nextReminder <= new Date()) nextReminder.setDate(nextReminder.getDate() + 1);
        reminderTimer = window.setTimeout(() => {
            new Notification("Waktunya mulai melambat", {
                body: "Pengingat dari SOMNIA. Beri dirimu waktu untuk bersiap istirahat.",
            });
            scheduleReminder();
        }, nextReminder.getTime() - Date.now());
    };
    scheduleReminder();
    const notificationButton = document.querySelector("[data-enable-notifications]");
    if (notificationButton) {
        const notificationStatus = document.querySelector("[data-notification-status]");
        if (!("Notification" in window)) {
            notificationStatus.textContent = "Browser ini tidak mendukung notifikasi.";
            notificationButton.hidden = true;
        } else if (Notification.permission === "granted") {
            notificationStatus.textContent = "Notifikasi browser sudah diizinkan.";
            notificationButton.hidden = true;
        } else {
            notificationButton.addEventListener("click", async () => {
                const permission = await Notification.requestPermission();
                if (permission === "granted") {
                    notificationStatus.textContent = "Notifikasi aktif selama aplikasi terbuka.";
                    notificationButton.hidden = true;
                    scheduleReminder();
                } else {
                    notificationStatus.textContent = "Izin notifikasi belum diberikan.";
                }
            });
        }
    }
})();
