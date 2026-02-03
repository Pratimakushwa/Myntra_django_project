document.addEventListener("DOMContentLoaded", function () {

  // ================= TRENDS SLIDER =================
  const trendsSlider = document.getElementById("trendsSlider");
  if (trendsSlider) {
    const trendCards = trendsSlider.querySelectorAll(".trend-card");
    const gap = 30; // CSS me gap
    const cardWidth = trendCards[0].offsetWidth + gap;

    window.trendsSlideRight = function () {
      if (trendsSlider.scrollLeft + trendsSlider.clientWidth >= trendsSlider.scrollWidth - 8) {
        trendsSlider.scrollLeft = 0;
      } else {
        trendsSlider.scrollBy({ left: cardWidth, behavior: "smooth" });
      }
    };

    window.trendsSlideLeft = function () {
      if (trendsSlider.scrollLeft <= 0) {
        trendsSlider.scrollLeft = trendsSlider.scrollWidth;
      } else {
        trendsSlider.scrollBy({ left: -cardWidth, behavior: "smooth" });
      }
    };
  }

  // ================= COLLECTIONS SLIDER CUSTOM =================
  const collectionSlider = document.getElementById("collectionSliderCustom");
  if (collectionSlider) {
    const collectionCards = collectionSlider.querySelectorAll(".brand-card-custom");
    const visibleCards = 4; // ek line me visible images
    const gap = 20;
    const cardWidth = collectionCards[0].offsetWidth + gap;

    // Global functions for HTML buttons
    window.collectionRightCustom = function () {
      collectionSlider.scrollBy({ left: cardWidth * visibleCards, behavior: "smooth" });
    };

    window.collectionLeftCustom = function () {
      collectionSlider.scrollBy({ left: -cardWidth * visibleCards, behavior: "smooth" });
    };
  }

});
