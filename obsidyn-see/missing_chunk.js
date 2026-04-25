function renderSecurityPolicy(status) {
    if (!status) {
        return;
    }

    if ($("operator-training-target")) {
        $("operator-training-target").value = String(status.minimum_training_samples || 5);
    }
    if ($("operator-threshold")) {
        $("operator-threshold").value = String(status.threshold || 3.4);
    }

    if ($("operator-auth-policy")) {
        const mode = status.enforcement_ready
            ? `Enforcing after ${status.sample_count || 0} samples`
            : `Training ${status.sample_count || 0}/${status.minimum_training_samples || 5}`;
        $("operator-auth-policy").textContent = `Rhythm Lock ${mode}. Sensitivity ${status.threshold || 3.4}. Visual recovery is ${isVisualRecoveryEnabled() ? "available on login" : "disabled in settings"}.`;
    }

    renderRecoveryStatus(status.visual_recovery);
}

function renderRecoveryStatus(recoveryStatus) {
    if (!recoveryStatus) {
        return;
    }

    state.recoveryReady = Boolean(recoveryStatus.configured);
    state.recoveryConfigured = Boolean(recoveryStatus.configured);
    if (state.authStatus) {
        state.authStatus.visual_recovery = {
            ...(state.authStatus.visual_recovery || {}),
            ...recoveryStatus,
        };
        state.authStatus.visual_recovery_allowed = Boolean(recoveryStatus.configured) && (recoveryStatus.enabled ?? isVisualRecoveryEnabled());
    }
    if ($("recovery-gesture-label") && recoveryStatus.gesture_label) {
        $("recovery-gesture-label").value = recoveryStatus.gesture_label;
    }
    updateLoginRecoveryButton(state.authStatus);
    const recoveryEnabled = recoveryStatus.enabled ?? isVisualRecoveryEnabled();
    const recoveryButton = $("btn-start-recovery-enroll");
    if (recoveryButton) {
        recoveryButton.textContent = state.recoveryReady ? "Update Enrollment" : "Capture Enrollment";
    }
    if ($("btn-delete-recovery-profile")) {
        $("btn-delete-recovery-profile").disabled = !state.recoveryReady;
    }
    if ($("operator-recovery-status")) {
        $("operator-recovery-status").textContent = !state.recoveryReady
            ? "Visual recovery not enrolled."
            : recoveryEnabled
                ? `Visual recovery enrolled and active${recoveryStatus.gesture_label ? ` | ${recoveryStatus.gesture_label}` : ""}.`
                : `Visual recovery enrolled but disabled${recoveryStatus.gesture_label ? ` | ${recoveryStatus.gesture_label}` : ""}.`;
    }
    if ($("operator-recovery-metrics")) {
        $("operator-recovery-metrics").innerHTML = state.recoveryReady
            ? `
                <div class="ops-item">
                    <div class="ops-item-head">
                        <strong>Face + Hand Signature</strong>
                        <span class="vault-pill ${recoveryEnabled ? "is-ok" : "is-warn"}">${recoveryEnabled ? "ACTIVE" : "DISABLED"}</span>
                    </div>
                    <div class="ops-item-meta">${escapeHtml(recoveryStatus.gesture_label || "Custom signature")}</div>
                    <div class="ops-item-submeta">Updated ${formatTimestamp(recoveryStatus.updated_at)} | ${recoveryEnabled ? "Available on every login screen" : "Stored but unavailable until re-enabled"}</div>
                </div>
            `
            : '<div class="activity-empty">Capture a face frame and your chosen hand signature to enable recovery.</div>';
    }
    if ($("settings-recovery-status")) {
        $("settings-recovery-status").textContent = !state.recoveryReady
            ? "No visual recovery signature stored."
            : recoveryEnabled
                ? `Visual recovery signature is active${recoveryStatus.gesture_label ? ` | ${recoveryStatus.gesture_label}` : ""}.`
                : `Visual recovery signature is stored but disabled${recoveryStatus.gesture_label ? ` | ${recoveryStatus.gesture_label}` : ""}.`;
    }
    syncSettingsUi();
}

function handleRecoveryToggleSync(event) {
    const enabled = Boolean(event?.target?.checked);
    if ($("settings-visual-recovery-enabled") && event?.target?.id !== "settings-visual-recovery-enabled") {
        $("settings-visual-recovery-enabled").checked = enabled;
    }
    if ($("operator-recovery-enabled") && event?.target?.id !== "operator-recovery-enabled") {
        $("operator-recovery-enabled").checked = enabled;
    }

    state.appSettings = {
        ...(state.appSettings || {}),
        visual_recovery_enabled: enabled,
    };
    applyUiSettings();
    if ($("settings-status")) {
        $("settings-status").textContent = "Applying visual recovery preference...";
    }
    updateLoginRecoveryButton(state.authStatus);
    renderRecoveryStatus({
        configured: state.recoveryReady,
        gesture_label: $("recovery-gesture-label")?.value || "Custom signature",
        updated_at: state.authStatus?.visual_recovery?.updated_at || state.appSettings?.updated_at || null,
        enabled,
    });
    sendCommand("UPDATE_APP_SETTINGS", { visual_recovery_enabled: enabled });
}

function deleteVisualRecoveryProfile() {
    if (!state.recoveryReady) {
        showNotification("No visual recovery signature is stored.", "info");
        return;
    }
    if (!window.confirm("Delete the enrolled face and gesture signature?")) {
        return;
    }
    sendCommand("DELETE_VISUAL_RECOVERY", {});
}

function rotateMasterKey() {
    const currentPassword = $("operator-current-password")?.value || "";
    const newPassword = $("operator-new-password")?.value || "";
    const confirmPassword = $("operator-confirm-password")?.value || "";

    if (!currentPassword || !newPassword) {
        showNotification("Enter the current and new master keys.", "error");
        return;
    }
    if (newPassword !== confirmPassword) {
        showNotification("New master key confirmation does not match.", "error");
        return;
    }

    sendCommand("ROTATE_MASTER_KEY", {
        current_password_hash: hashPassword(currentPassword),
        new_password_hash: hashPassword(newPassword)
    });
}

async function openCameraWorkflow(mode) {
    state.cameraMode = mode;
    resetCameraCaptures();
    clearRecoveryPipeline();

    $("camera-modal-title").textContent =
        mode === "enroll" ? "Enroll Visual Recovery" : "Visual Recovery Override";
    $("camera-modal-subtitle").textContent =
        mode === "enroll"
            ? "Capture your face and your chosen hand signature."
            : "Capture live face and gesture, then submit them for verification.";
    if ($("btn-camera-submit")) {
        $("btn-camera-submit").textContent =
            mode === "enroll" ? "Enable Visual Recovery" : "Submit & Verify";
    }
    $("camera-capture-status").className = "status-message info";
    $("camera-capture-status").textContent = "Opening camera feed...";
    $("camera-capture-modal")?.classList.remove("hidden");

    try {
        if (!navigator.mediaDevices?.getUserMedia) {
            throw new Error("Camera API unavailable");
        }
        state.cameraStream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 1280 },
                height: { ideal: 720 },
                facingMode: "user"
            },
            audio: false
        });
        const video = $("camera-preview");
        if (video) {
            video.srcObject = state.cameraStream;
            await video.play();
        }
        $("camera-capture-status").textContent = "Camera online. Capture face first, then the hand signature.";
        updateCameraCaptureUi();
    } catch (_error) {
        $("camera-capture-status").textContent = "Camera unavailable. Check desktop camera permissions.";
        showNotification("Unable to access the camera.", "error");
    }
}

function closeCameraWorkflow() {
    clearRecoveryPipeline();
    if (state.cameraStream) {
        state.cameraStream.getTracks().forEach((track) => track.stop());
        state.cameraStream = null;
    }
    state.cameraMode = null;
    resetCameraCaptures();
    $("camera-capture-modal")?.classList.add("hidden");
}

function captureCameraFrame(kind) {
    const video = $("camera-preview");
    const canvas = kind === "face" ? $("camera-face-canvas") : $("camera-gesture-canvas");
    if (!video || !canvas || !video.videoWidth) {
        showNotification("Camera feed is not ready yet.", "error");
        return;
    }

    const context = canvas.getContext("2d");
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    state.captures[kind] = canvas.toDataURL("image/png");
    $("camera-capture-status").textContent =
        kind === "face"
            ? "Face frame captured. Now capture the hand signature."
            : "Gesture frame captured. Submit when ready.";
    updateCameraCaptureUi();
}

function submitCameraWorkflow() {
    if (!state.captures.face || !state.captures.gesture) {
        showNotification("Capture both face and gesture frames first.", "error");
        return;
    }

    if (state.cameraMode === "enroll") {
        startRecoveryPipeline("enroll");
        sendCommand("ENROLL_VISUAL_RECOVERY", {
            face_image: state.captures.face,
            gesture_image: state.captures.gesture,
            gesture_label: $("recovery-gesture-label")?.value || "Custom signature"
        });
    } else if (state.cameraMode === "login-recovery") {
        startRecoveryPipeline("login-recovery");
        showLoginStatus("Submitting passwordless visual recovery...", "info");
        sendCommand("AUTH_VISUAL_RECOVERY", {
            recovery_payload: {
                face_image: state.captures.face,
                gesture_image: state.captures.gesture
            }
        });
    }
}

function resetCameraCaptures() {
    state.captures.face = null;
    state.captures.gesture = null;
    clearRecoveryPipeline();
    if ($("camera-face-canvas")) {
        clearCameraCanvas($("camera-face-canvas"));
    }
    if ($("camera-gesture-canvas")) {
        clearCameraCanvas($("camera-gesture-canvas"));
    }
    updateCameraCaptureUi();
}

function updateCameraCaptureUi() {
    const hasFace = Boolean(state.captures.face);
    const hasGesture = Boolean(state.captures.gesture);
    const ready = hasFace && hasGesture;
    const busy = state.recoveryPipelineActive;

    if ($("btn-camera-submit")) {
        $("btn-camera-submit").disabled = !ready || busy;
    }
    if ($("btn-camera-reset")) {
        $("btn-camera-reset").disabled = busy;
    }
    if ($("btn-capture-face")) {
        $("btn-capture-face").disabled = busy;
    }
    if ($("btn-capture-gesture")) {
        $("btn-capture-gesture").disabled = busy;
    }
    if ($("btn-camera-close")) {
        $("btn-camera-close").disabled = busy;
    }

    const summary = $("camera-enrollment-summary");
    if (summary) {
        if (busy) {
            summary.textContent =
                state.cameraMode === "enroll"
                    ? "Enrollment package submitted. Awaiting secure commit."
                    : "Verification package submitted. Awaiting secure verdict.";
        } else if (ready) {
            summary.textContent =
                state.cameraMode === "enroll"
                    ? "Both captures ready. Enable visual recovery to save enrollment."
                    : "Both captures ready. Submit and verify recovery now.";
        } else if (hasFace || hasGesture) {
            summary.textContent = `Waiting for ${hasFace ? "gesture" : "face"} capture.`;
        } else {
            summary.textContent = "Waiting for face and gesture capture.";
        }
    }

    updateCameraStepState("camera-step-face", hasFace);
    updateCameraStepState("camera-step-gesture", hasGesture);
    updateCameraStepState("camera-step-enable", ready);
}

function updateCameraStepState(id, complete) {
    const element = $(id);
    if (!element) {
        return;
    }
    element.classList.toggle("is-complete", complete);
}

function getRecoveryPipelineStages(mode) {
    if (mode === "enroll") {
        return [
            { target: 12, label: "Ingesting face frame", detail: "Packaging enrollment capture" },
            { target: 28, label: "Extracting face signature", detail: "Normalizing facial contrast map" },
            { target: 46, label: "Extracting gesture contour", detail: "Tracing hand silhouette geometry" },
            { target: 64, label: "Matching pixel topology", detail: "Reducing frame into secure feature vectors" },
            { target: 82, label: "Sealing recovery profile", detail: "Encrypting visual recovery enrollment" },
            { target: 96, label: "Awaiting backend commit", detail: "Writing protected recovery artifact" }
        ];
    }
    return [
        { target: 10, label: "Submitting recovery package", detail: "Face and gesture frames transferred" },
        { target: 24, label: "Processing face image", detail: "Reading luminance and boundary features" },
        { target: 41, label: "Matching facial signature", detail: "Comparing live frame against enrolled vector" },
        { target: 58, label: "Processing gesture image", detail: "Normalizing posture and contour geometry" },
        { target: 75, label: "Matching gesture signature", detail: "Computing gesture similarity confidence" },
        { target: 90, label: "Correlating combined trust score", detail: "Binding face and gesture confidence" },
        { target: 97, label: "Awaiting engine verdict", detail: "Final secure decision pending" }
    ];
}

function renderRecoveryPipeline() {
    const panel = $("camera-processing-panel");
    if (!panel) {
        return;
    }

    const active = state.recoveryPipelineActive;
    panel.classList.toggle("hidden", !active && state.recoveryPipelineProgress <= 0);

    const label = $("camera-processing-label");
    const value = $("camera-processing-value");
    const bar = $("camera-processing-bar");
    const feed = $("camera-processing-feed");
    const progress = Math.max(0, Math.min(100, state.recoveryPipelineProgress || 0));
    const stages = state.recoveryPipelineStages || [];
    const activeStageIndex = stages.findIndex((stage) => progress < stage.target);
    const currentIndex = activeStageIndex === -1 ? stages.length - 1 : activeStageIndex;

    if (label) {
        label.textContent = stages[currentIndex]?.label || "Recovery pipeline idle";
    }
    if (value) {
        value.textContent = `${Math.round(progress)}%`;
    }
    if (bar) {
        bar.style.width = `${progress}%`;
    }
    if (feed) {
        feed.innerHTML = stages.map((stage, index) => {
            const stageState = progress >= stage.target
                ? "is-complete"
                : index === currentIndex && active
                    ? "is-active"
                    : "is-pending";
            return `
                <div class="camera-processing-item ${stageState}">
                    <strong>${escapeHtml(stage.label)}</strong>
                    <span>${escapeHtml(stage.detail)}</span>
                </div>
            `;
        }).join("");
    }
}

function startRecoveryPipeline(mode) {
    clearRecoveryPipeline();
    state.recoveryPipelineActive = true;
    state.recoveryPipelineMode = mode;
    state.recoveryPipelineProgress = 3;
    state.recoveryPipelineStages = getRecoveryPipelineStages(mode);
    if ($("camera-capture-status")) {
        $("camera-capture-status").textContent =
            mode === "enroll"
                ? "Submitting enrollment captures into secure recovery pipeline..."
                : "Submitting recovery captures for live verification...";
    }
    renderRecoveryPipeline();
    updateCameraCaptureUi();

    state.recoveryPipelineTimer = setInterval(() => {
        if (!state.recoveryPipelineActive) {
            return;
        }
        const nextStage = state.recoveryPipelineStages.find((stage) => state.recoveryPipelineProgress < stage.target);
        const ceiling = nextStage ? nextStage.target : 97;
        const delta = state.recoveryPipelineProgress < 40 ? 4 : state.recoveryPipelineProgress < 80 ? 3 : 1;
        state.recoveryPipelineProgress = Math.min(ceiling, state.recoveryPipelineProgress + delta);
        renderRecoveryPipeline();
    }, 180);
}

function clearRecoveryPipeline() {
    if (state.recoveryPipelineTimer) {
        clearInterval(state.recoveryPipelineTimer);
        state.recoveryPipelineTimer = null;
    }
    state.recoveryPipelineActive = false;
    state.recoveryPipelineMode = null;
    state.recoveryPipelineProgress = 0;
    state.recoveryPipelineStages = [];
    renderRecoveryPipeline();
    updateCameraCaptureUi();
}

function finalizeRecoveryPipeline(success, message, onDone) {
    if (!state.recoveryPipelineActive && state.recoveryPipelineProgress <= 0) {
        onDone?.();
        return;
    }

    if (state.recoveryPipelineTimer) {
        clearInterval(state.recoveryPipelineTimer);
        state.recoveryPipelineTimer = null;
    }
    state.recoveryPipelineActive = false;
    state.recoveryPipelineProgress = 100;
    renderRecoveryPipeline();
    if ($("camera-capture-status")) {
        $("camera-capture-status").textContent = message;
        $("camera-capture-status").className = `status-message ${success ? "success" : "error"}`;
    }

    setTimeout(() => {
        clearRecoveryPipeline();
        if ($("camera-capture-status")) {
            $("camera-capture-status").className = "status-message info";
        }
        onDone?.();
    }, success ? 520 : 380);
}

function updateLoginRecoveryButton(authStatus) {
    const button = $("btn-login-recovery");
    if (!button) {
        return;
    }

    const configured = Boolean(
        authStatus?.visual_recovery?.configured || state.recoveryConfigured
    );
    const enabled = authStatus?.visual_recovery?.enabled ?? isVisualRecoveryEnabled();
    const allowed = Boolean(authStatus?.visual_recovery_allowed);

    button.classList.toggle("hidden", !configured || !enabled || !allowed);
    if (!configured || !enabled || !allowed) {
        button.disabled = true;
        const required = Number(authStatus?.visual_recovery_min_failed_attempts ?? 3);
        button.textContent = !enabled
            ? "Visual Recovery Disabled"
            : allowed
                ? "Engage Visual Recovery"
                : `Available after ${required} failed attempt(s)`;
        return;
    }

    state.recoveryConfigured = true;
    button.disabled = false;
    button.textContent = "Engage Visual Recovery";
}

function clearCameraCanvas(canvas) {
    const context = canvas.getContext("2d");
    context.fillStyle = "#050816";
    context.fillRect(0, 0, canvas.width, canvas.height);
}

function startPolling() {
    stopPolling();
    state.pollTimer = setInterval(() => {
        if (!state.authenticated) {
            return;
        }

        if (state.currentSection === "vault" || state.vaultItems.length === 0) {
            loadVaultList();
        }
        if (state.currentSection === "operator") {
            loadAuthStatus();
        }
        loadDecoyStatus();
        if (state.monitorActive || state.currentSection === "signals") {
            loadMonitorStatus();
        }
    }, 5000);
}

function stopPolling() {
    if (state.pollTimer) {
        clearInterval(state.pollTimer);
        state.pollTimer = null;
    }
}

function syncProfileUi() {
    if (appEl.profile) {
        appEl.profile.textContent = state.profile;
    }
    if ($("settings-profile")) {
        $("settings-profile").value = state.profile;
    }
    if (loginEl.mode) {
        loginEl.mode.value = state.profile;
    }
    if ($("operator-security-profile")) {
        $("operator-security-profile").value = state.profile;
    }
}

