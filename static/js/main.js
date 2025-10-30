// RT-LAB MATLAB Web Application - Main JavaScript
// Python 2.6 compatible (ES3 syntax)

// RT-LAB Status Update
function updateRTLabStatus() {
  var xhr = new XMLHttpRequest();
  xhr.open("GET", "/rtlab/status", true);

  xhr.onreadystatechange = function () {
    if (xhr.readyState === 4) {
      if (xhr.status === 200) {
        var data = JSON.parse(xhr.responseText);
        displayStatus(data);
      } else {
        showError("Failed to get RT-LAB status");
      }
    }
  };

  xhr.send();
}

function displayStatus(data) {
  var statusDiv = document.getElementById("rtlab-status");
  if (!statusDiv) return;

  var html = '<table class="info-table">';
  html +=
    "<tr><td><strong>API Available:</strong></td><td>" +
    (data.api_available ? "Yes" : "No") +
    "</td></tr>";
  html +=
    "<tr><td><strong>Connected:</strong></td><td>" +
    (data.connected ? "Yes" : "No") +
    "</td></tr>";
  html +=
    "<tr><td><strong>Model Loaded:</strong></td><td>" +
    (data.model_loaded ? "Yes" : "No") +
    "</td></tr>";
  if (data.current_model) {
    html +=
      "<tr><td><strong>Current Model:</strong></td><td>" +
      data.current_model +
      "</td></tr>";
  }
  if (data.rtlab_path) {
    html +=
      "<tr><td><strong>RT-LAB Path:</strong></td><td>" +
      data.rtlab_path +
      "</td></tr>";
  }
  html += "</table>";

  statusDiv.innerHTML = html;
}

// Load model to RT-LAB
function loadModel(uploadId) {
  if (!confirm("Load this model to RT-LAB?")) {
    return;
  }

  showMessage("Loading model...", "info");

  var xhr = new XMLHttpRequest();
  xhr.open("POST", "/rtlab/load/" + uploadId, true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onreadystatechange = function () {
    if (xhr.readyState === 4) {
      if (xhr.status === 200) {
        var data = JSON.parse(xhr.responseText);
        if (data.success) {
          showMessage(data.message, "success");
          setTimeout(function () {
            window.location.reload();
          }, 2000);
        } else {
          showMessage(data.message, "error");
        }
      } else {
        showMessage("Failed to load model", "error");
      }
    }
  };

  xhr.send();
}

// RT-LAB Build
function rtlabBuild() {
  if (!confirm("Build the loaded model?")) {
    return;
  }

  rtlabAction("/rtlab/build", "Building...");
}

// RT-LAB Start
function rtlabStart() {
  if (!confirm("Start the simulation?")) {
    return;
  }

  rtlabAction("/rtlab/start", "Starting...");
}

// RT-LAB Stop
function rtlabStop() {
  if (!confirm("Stop the simulation?")) {
    return;
  }

  rtlabAction("/rtlab/stop", "Stopping...");
}

// RT-LAB Reset
function rtlabReset() {
  if (!confirm("Reset the simulation?")) {
    return;
  }

  rtlabAction("/rtlab/reset", "Resetting...");
}

// Generic RT-LAB action
function rtlabAction(url, loadingMsg) {
  showMessage(loadingMsg, "info");

  var xhr = new XMLHttpRequest();
  xhr.open("POST", url, true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onreadystatechange = function () {
    if (xhr.readyState === 4) {
      if (xhr.status === 200) {
        var data = JSON.parse(xhr.responseText);
        if (data.success) {
          showMessage(data.message, "success");
          updateRTLabStatus();
        } else {
          showMessage(data.message || data.error, "error");
        }
      } else {
        var errorData = JSON.parse(xhr.responseText);
        showMessage(errorData.error || "Operation failed", "error");
      }
    }
  };

  xhr.send();
}

// Show message
function showMessage(msg, type) {
  var messageDiv = document.getElementById("rtlab-message");
  if (!messageDiv) {
    alert(msg);
    return;
  }

  var className = "alert alert-" + type;
  messageDiv.className = className;
  messageDiv.textContent = msg;
  messageDiv.style.display = "block";

  // Auto-hide after 5 seconds for success messages
  if (type === "success") {
    setTimeout(function () {
      messageDiv.style.display = "none";
    }, 5000);
  }
}

function showError(msg) {
  showMessage(msg, "error");
}

// Load to RT-LAB (from validation page)
function loadToRTLab(uploadId) {
  loadModel(uploadId);
}

// Initialize on page load
if (document.addEventListener) {
  document.addEventListener("DOMContentLoaded", function () {
    // Auto-update status every 5 seconds if on dashboard
    if (document.getElementById("rtlab-status")) {
      setInterval(updateRTLabStatus, 5000);
    }
  });
}
