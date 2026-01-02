// PWA and Mobile Features

let deferredPrompt;
let qrCodeGenerated = false;

// Register Service Worker
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/static/js/service-worker.js')
            .then((registration) => {
                console.log('Service Worker registered:', registration);
            })
            .catch((error) => {
                console.log('Service Worker registration failed:', error);
            });
    });
}

// Install Prompt
window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    const installBtn = document.getElementById('installBtn');
    if (installBtn) {
        installBtn.style.display = 'block';
    }
});

// Show Install Prompt
function showInstallPrompt() {
    if (deferredPrompt) {
        deferredPrompt.prompt();
        deferredPrompt.userChoice.then((choiceResult) => {
            if (choiceResult.outcome === 'accepted') {
                console.log('User accepted the install prompt');
            }
            deferredPrompt = null;
            document.getElementById('installBtn').style.display = 'none';
        });
    } else {
        // Show instructions modal
        const modal = new bootstrap.Modal(document.getElementById('installModal'));
        modal.show();
    }
}

// Generate QR Code
function showQRCode() {
    const modal = new bootstrap.Modal(document.getElementById('qrCodeModal'));
    modal.show();
    
    if (!qrCodeGenerated) {
        const currentUrl = window.location.origin + window.location.pathname;
        document.getElementById('shareLink').textContent = currentUrl;
        
        // Clear previous QR code
        document.getElementById('qrcode').innerHTML = '';
        
        // Generate QR Code
        new QRCode(document.getElementById('qrcode'), {
            text: currentUrl,
            width: 256,
            height: 256,
            colorDark: '#000000',
            colorLight: '#ffffff',
            correctLevel: QRCode.CorrectLevel.H
        });
        
        qrCodeGenerated = true;
    }
}

// Share Link
function shareLink() {
    const url = window.location.origin + window.location.pathname;
    
    if (navigator.share) {
        navigator.share({
            title: 'Restaurant Billing System',
            text: 'Access the Restaurant Billing System',
            url: url
        }).catch((error) => {
            console.log('Error sharing:', error);
            copyToClipboard(url);
        });
    } else {
        copyToClipboard(url);
    }
}

// Copy to Clipboard
function copyToClipboard(text) {
    if (navigator.clipboard) {
        navigator.clipboard.writeText(text).then(() => {
            alert('Link copied to clipboard!');
        });
    } else {
        // Fallback for older browsers
        const textarea = document.createElement('textarea');
        textarea.value = text;
        textarea.style.position = 'fixed';
        document.body.appendChild(textarea);
        textarea.select();
        try {
            document.execCommand('copy');
            alert('Link copied to clipboard!');
        } catch (err) {
            alert('Please copy manually: ' + text);
        }
        document.body.removeChild(textarea);
    }
}

// Detect if running as PWA
if (window.matchMedia('(display-mode: standalone)').matches) {
    document.body.classList.add('pwa-mode');
    console.log('Running as PWA');
}

// Handle online/offline status
window.addEventListener('online', () => {
    showNotification('Connection restored!', 'success');
});

window.addEventListener('offline', () => {
    showNotification('You are offline. Some features may not work.', 'warning');
});

// Show Notification
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(notification);
    
    // Auto remove after 3 seconds
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Add to Home Screen detection
let isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent);
let isInStandaloneMode = ('standalone' in window.navigator) && (window.navigator.standalone);

if (isIOS && !isInStandaloneMode) {
    // Show iOS install instructions
    setTimeout(() => {
        const iosPrompt = document.createElement('div');
        iosPrompt.className = 'alert alert-info alert-dismissible fade show position-fixed';
        iosPrompt.style.cssText = 'bottom: 20px; left: 20px; right: 20px; z-index: 9999;';
        iosPrompt.innerHTML = `
            <strong><i class="bi bi-apple"></i> Install App:</strong> Tap Share → Add to Home Screen
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        document.body.appendChild(iosPrompt);
        
        setTimeout(() => {
            iosPrompt.remove();
        }, 10000);
    }, 2000);
}

