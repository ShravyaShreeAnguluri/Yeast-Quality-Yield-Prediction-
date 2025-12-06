
// Function to handle smooth scrolling to the "Learn More" section
function scrollToLearnMore() {
    const learnMoreSection = document.getElementById('learnMoreSection');

    // Toggle the visibility of the "Learn More" section
    if (learnMoreSection.style.display === "none") {
        learnMoreSection.style.display = "block";  // Show section
    } else {
        learnMoreSection.style.display = "none";  // Hide section
    }

    // Scroll to the "Learn More" section
    learnMoreSection.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}
