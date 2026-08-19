/**
 * review_session.js
 *
 * Reads the live session report from sessionStorage (set by today_session.js)
 * and renders it on the review page. When the user clicks Save, it POSTs to
 * /submit-session/ and then redirects to /progress/ (not profile, not session-report).
 *
 * After save, the data is in the database and can be viewed at /session-report/
 */

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + "=")) {
                cookieValue = decodeURIComponent(cookie.slice(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function badge(status) {
    if (status === "completed") return `<span class="badge bg-success">Completed</span>`;
    if (status === "partial") return `<span class="badge bg-info">Partial</span>`;
    if (status === "skipped") return `<span class="badge bg-warning text-dark">Skipped</span>`;
    if (status === "not_planned") return `<span class="badge bg-light text-dark border">Not in plan</span>`;
    return `<span class="badge bg-secondary">Pending</span>`;
}

function addItems(containerId, items) {
    const box = document.getElementById(containerId);
    box.innerHTML = "";
    if (!items || items.length === 0) {
        box.innerHTML = `<div class="text-muted">No items</div>`;
        return;
    }
    items.forEach(it => {
        const valueText = it.unit === "min" ? `${it.value} min` : `${it.value}x`;
        const row = document.createElement("div");
        row.className = "list-group-item d-flex justify-content-between align-items-center";
        row.innerHTML = `
          <div>
            <div class="fw-semibold">${it.name}</div>
            <small class="text-muted">${valueText}</small>
          </div>
          ${badge(it.status)}
        `;
        box.appendChild(row);
    });
}

// ---- LOAD REPORT FROM sessionStorage ----
const raw = sessionStorage.getItem("sessionReport");
let report = null;

if (!raw) {
    document.getElementById("progressPct").innerText = "0%";
    document.getElementById("saveSessionBtn").disabled = true;
    const msg = document.getElementById("saveBlockMsg");
    msg.innerText = "No session data found. Please complete a session first.";
    msg.classList.remove("d-none");
} else {
    try {
        report = JSON.parse(raw);
    } catch (e) {
        report = null;
        document.getElementById("progressPct").innerText = "0%";
        document.getElementById("saveSessionBtn").disabled = true;
    }
}

if (report) {
    const cappedProgress = Math.min(parseInt(report.progress || 0), 100);
    const cappedPoints = Math.min(parseInt(report.points || 0), 100);
    const cappedTime = Math.max(parseInt(report.time_minutes || 0), 0);

    const saveBtn = document.getElementById("saveSessionBtn");

    if (cappedProgress < 50) {
        saveBtn.disabled = true;
        const msg = document.getElementById("saveBlockMsg");
        msg.innerText = "Saving is blocked: progress must be at least 50%. You can still view the report.";
        msg.classList.remove("d-none");
    } else {
        saveBtn.disabled = false;
    }

    document.getElementById("progressPct").innerText = cappedProgress + "%";
    document.getElementById("pointsEarned").innerText = cappedPoints;
    document.getElementById("timeTaken").innerText = cappedTime + " min";

    const med = report.meditation || { planned_minutes: 0, spent_minutes: 0, status: "not_planned" };
    document.getElementById("medPlanned").innerText = med.planned_minutes || 0;
    document.getElementById("medSpent").innerText = med.spent_minutes || 0;
    document.getElementById("medStatusBadge").innerHTML = badge(med.status || "not_planned");

    addItems("meditationList", report.meditation_items || []);
    addItems("physicalList", report.physical || []);
    addItems("yogaList", report.yoga || []);
}

// ---- SAVE SESSION ----
document.getElementById("saveSessionBtn").addEventListener("click", async () => {
    if (!report) {
        alert("No report found to save.");
        return;
    }

    const saveBtn = document.getElementById("saveSessionBtn");
    saveBtn.disabled = true;
    saveBtn.textContent = "Saving...";

    try {
        const res = await fetch("/submit-session/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },
            body: JSON.stringify({ report })
        });

        const data = await res.json().catch(() => ({}));

        if (!res.ok) {
            saveBtn.disabled = false;
            saveBtn.textContent = "Save Session";
            alert(data.message || "Unable to save session.");
            return;
        }

        // Clear sessionStorage now that data is safely in the DB
        sessionStorage.removeItem("sessionReport");

        // Show success message then redirect to progress page
        const msg = document.getElementById("saveMsg");
        msg.innerText = data.message || "Session saved! Redirecting to progress...";
        msg.classList.remove("d-none");

        // Redirect to progress dashboard (not profile, not session-report)
        setTimeout(() => {
            window.location.replace("/progress/");
        }, 1200);

    } catch (err) {
        console.error(err);
        saveBtn.disabled = false;
        saveBtn.textContent = "Save Session";
        alert("Network error while saving session. Please try again.");
    }
});
