let stopRequested = false; // Flag to control stopping the display loop

// Start Button functionality
document.getElementById("startBtn").addEventListener("click", function () {
  stopRequested = false; // Reset stop flag when the start button is clicked

  const inputText = document.getElementById("inputText").value;
  if (!inputText || inputText.trim() === "") {
    alert("Please enter valid text.");
    return;
  }

  // Send POST request to Flask backend with the entered text
  fetch("/convert", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: inputText }),
  })
    .then((response) => {
      if (!response.ok) {
        throw new Error("Failed to fetch data from the server");
      }
      return response.json();
    })
    .then((data) => {
      const outputDiv = document.getElementById("outputTextArea");
      outputDiv.innerHTML = ""; // Clear previous content

      // Ensure the response contains images data
      if (data && data.imagesPerWord && data.imagesPerWord.length > 0) {
        let delay = 0; // Start with no delay

        // Iterate over each word's images
        data.imagesPerWord.forEach((wordImages) => {
          setTimeout(() => {
            if (stopRequested) return; // Stop further execution if stop button is clicked

            // Clear previous images
            outputDiv.innerHTML = "";

            // Add images for the current word
            wordImages.forEach((imgPath) => {
              const img = document.createElement("img");
              img.src = imgPath; // Set image path
              img.alt = "Sign Language Gesture";
              img.style.width = "100px"; // Resize image
              img.style.height = "100px";
              img.style.margin = "10px";
              outputDiv.appendChild(img);
            });
          }, delay);

          // Add delay for the next word
          delay += 3000; // 2 seconds to show images + 1 second pause
        });
      } else {
        outputDiv.innerHTML = "<p style='color: red;'>No images found for the input text.</p>";
      }
    })
    .catch((error) => {
      console.error("Error:", error);
      alert("An error occurred while processing your request.");
    });
});

// Stop Button functionality
document.getElementById("stopBtn").addEventListener("click", function () {
  stopRequested = true; // Set the flag to true when stop button is clicked
});
