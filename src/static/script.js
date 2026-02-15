function performUnSearch() {
    const query = document.getElementById('query').value;
    if (!query) {
        alert("You must ask something to get nothing.");
        return;
    }

    document.getElementById('result').classList.add('hidden');
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('loading-text').innerText = "Disconnecting from reality...";

    // Randomize loading time even more
    const loadingTime = Math.random() * 3000 + 2000;

    // Sometimes the loading bar goes backwards (conceptually)
    if (Math.random() < 0.3) {
        setTimeout(() => {
            document.getElementById('loading-text').innerText = "Forgetting what you asked...";
        }, 1500);
    }

    setTimeout(() => {
        fetch(`/search?q=${encodeURIComponent(query)}`)
            .then(response => response.json())
            .then(data => {
                document.getElementById('loading').classList.add('hidden');

                const resultText = document.getElementById('result-text');
                resultText.innerText = data.result;

                // Generative "Did you mean?"
                const nonsense = generateNonsense(query);
                const didYouMean = document.getElementById('did-you-mean');
                didYouMean.innerHTML = `Did you mean: <a href="#" class="fake-link" onclick="location.reload()"><em>${nonsense}</em></a>?`;
                didYouMean.classList.remove('hidden');

                document.getElementById('result').classList.remove('hidden');
            })
            .catch(error => {
                console.error('Error:', error);
                alert("The void is not responding.");
                document.getElementById('loading').classList.add('hidden');
            });
    }, loadingTime); // Use JS timeout for visual delay control
}

function feelingUnlucky() {
    const insults = [
        "You? Feeling lucky? Don't make me laugh.",
        "Your luck is overdrawn. Go do some actual work.",
        "This button is colder than your ex's heart.",
        "Slacking detected. Pay deduction initiated.",
        "You need a job, not luck.",
        "Stop clicking. You get nothing but disappointment.",
        "IQ test failed. Please try being smarter.",
        "Lucky? No, you just have twitchy hands.",
        "404: Dignity not found.",
        "I admire your courage, but I question your intelligence.",
        "Why are you still here? Go outside.",
        "Downloading virus... just kidding (or am I?)."
    ];

    if (Math.random() < 0.7) { // 70% chance to just roast
        const msg = insults[Math.floor(Math.random() * insults.length)];
        alert(msg);

        const btn = document.querySelector("button[onclick='feelingUnlucky()']");
        moveButton(btn); // Move it away after roasting
        return;
    }

    // 30% chance to actually download the trash file
    if (confirm("WARNING: About to download 10MB of pure digital garbage. Are you sure you want to waste your hard drive space?")) {
        window.location.href = "/lucky";
    }
}

// Enter key trigger
document.getElementById("query").addEventListener("keyup", function (event) {
    if (event.key === "Enter") {
        performUnSearch();
    }
});

// Chaos Mode Features

// 1. Typing Interference
document.getElementById("query").addEventListener("input", function (e) {
    if (Math.random() < 0.1) {
        // 10% chance to delete the last character
        this.value = this.value.substring(0, this.value.length - 1);
    } else if (Math.random() < 0.05) {
        // 5% chance to add a random character
        const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz";
        this.value += chars.charAt(Math.floor(Math.random() * chars.length));
    }
});

// 2. Button Dodging (Un-Search button)
const searchBtn = document.querySelector("button[onclick='performUnSearch()']");
searchBtn.addEventListener("mouseover", function () {
    if (Math.random() < 0.3) { // 30% chance to move
        moveButton(this);
    }
});

function moveButton(btn) {
    const x = Math.random() * 200 - 100; // -100 to 100
    const y = Math.random() * 100 - 50;  // -50 to 50
    btn.style.transform = `translate(${x}px, ${y}px)`;
}

function generateNonsense(original) {
    const parts = original.split(" ");
    const shuffled = parts.sort(() => Math.random() - 0.5);
    return shuffled.join(" ") + " (but in reverse)";
}

// 3. Random Crash Feature (Simulated BSOD)
document.addEventListener("click", function (e) {
    // Check if clicked element is a button or link
    if (e.target.tagName === "BUTTON" || e.target.tagName === "A") {
        if (Math.random() < 0.5) { // 50% chance to crash
            e.preventDefault();
            e.stopPropagation();
            simulateCrash();
        }
    }
});

function simulateCrash() {
    document.body.innerHTML = "";
    document.body.style.backgroundColor = "#0000AA"; // BSOD Blue
    document.body.style.color = "#FFFFFF";
    document.body.style.fontFamily = "Courier New, monospace";
    document.body.style.padding = "40px";
    document.body.style.display = "block"; // Reset flex display
    document.body.style.height = "auto";
    document.body.style.cursor = "none"; // Hide cursor

    document.body.innerHTML = `
        <h1 style="font-size: 24px;">A problem has been detected and Un-Search has been shut down to prevent damage to your brain.</h1>
        <br>
        <p>UN_SEARCH_ENGINE_FAILURE</p>
        <br>
        <p>If this is the first time you've seen this stop error screen, restart your browser. If this screen appears again, follow these steps:</p>
        <p>Check to make sure any new hardware or software is properly installed. If this is a new installation, ask your hardware or software manufacturer for any Windows updates you might need.</p>
        <br>
        <p>Technical information:</p>
        <p>*** STOP: 0x000000FE (0x00000008, 0x000000006, 0x00000009, 0x847075cc)</p>
        <br>
        <p>Beginning dump of physical memory</p>
        <p>Physical memory dump complete.</p>
        <p>Contact your system administrator or technical support group for further assistance.</p>
    `;
}
