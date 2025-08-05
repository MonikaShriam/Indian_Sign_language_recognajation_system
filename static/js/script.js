const imageContainer = document.getElementById('image-container');
const buttonContainer = document.getElementById('button-container');
let isImageVisible = true;

// Add CSS transitions for smooth effect
imageContainer.style.transition = 'opacity 1s ease-in-out'; // Adjust duration as needed
buttonContainer.style.transition = 'opacity 1s ease-in-out';

function toggleElements() {
    if (isImageVisible) {
        imageContainer.style.opacity = 0; // Fade out the image
        setTimeout(() => { // Use a timeout to fully hide the image before showing the buttons
            imageContainer.style.display = 'none';
            buttonContainer.style.display = 'flex';
            buttonContainer.style.opacity = 1; // Fade in the buttons
        }, 1000); // Wait for the fade-out to complete (1s)
    } else {
        buttonContainer.style.opacity = 0; // Fade out the buttons
        setTimeout(() => { // Use a timeout to fully hide the buttons before showing the image
            buttonContainer.style.display = 'none';
            imageContainer.style.display = 'block';
            imageContainer.style.opacity = 1; // Fade in the image
        }, 1000); // Wait for the fade-out to complete (1s)
    }
    isImageVisible = !isImageVisible;
}

setTimeout(toggleElements, 5000);
setInterval(toggleElements, 10000);