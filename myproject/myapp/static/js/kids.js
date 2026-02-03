

let currentIndex = 0;

const carouselTrack = document.querySelector(".carousel-tracksss");
const totalItems = document.querySelectorAll(".carousel-itsss").length;

function goNext() {
  if (currentIndex < totalItems - 2) {
    currentIndex++;
    carouselTrack.style.transform =
      `translateX(-${currentIndex * 50}%)`;
  }
}

function goPrev() {
  if (currentIndex > 0) {
    currentIndex--;
    carouselTrack.style.transform =
      `translateX(-${currentIndex * 50}%)`;
  }
}
