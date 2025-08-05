const captureButton = document.getElementById("capture-btn");
        const spaceButton = document.getElementById("space-btn");
        const outputTextarea = document.getElementById("output-text");

        let currentOutput = "";

        // Function to capture and send the frame with delay
        captureButton.addEventListener("click", async () => {
            captureButton.disabled = true;
            captureButton.innerText = "Capturing...";

            setTimeout(async () => {
                const video = document.getElementById("camera-stream");
                const canvas = document.createElement("canvas");
                canvas.width = video.videoWidth;
                canvas.height = video.videoHeight;

                const ctx = canvas.getContext("2d");
                ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

                const imageBlob = await new Promise((resolve) =>
                    canvas.toBlob(resolve, "image/jpeg")
                );

                const formData = new FormData();
                formData.append("frame", imageBlob);

                const response = await fetch("/predict", {
                    method: "POST",
                    body: formData,
                });

                if (response.ok) {
                    const data = await response.json();
                    const prediction = data.prediction;
                    currentOutput += prediction;
                    outputTextarea.value = currentOutput;
                } else {
                    alert("Error in prediction.");
                }

                startCamera();
                captureButton.disabled = false;
                captureButton.innerText = "Capture";
            }, 2000);
        });

        // Function to add a space between words
        spaceButton.addEventListener("click", () => {
            currentOutput += " ";
            outputTextarea.value = currentOutput;
        });

        // Start video streaming
        const startCamera = async () => {
            const stream = await navigator.mediaDevices.getUserMedia({
                video: true,
            });
            const videoElement = document.getElementById("camera-stream");
            videoElement.srcObject = stream;
        };

        startCamera();