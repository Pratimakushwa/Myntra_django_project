
let fourIndex = 0;

const fourSlider = document.getElementById("fourSlider");
const totalFourCards = fourSlider.children.length;

function fourNext(){
  if(fourIndex < totalFourCards - 4){
    fourIndex++;
    fourSlider.style.transform =
      `translateX(-${fourIndex * 25}%)`;
  }
}

function fourPrev(){
  if(fourIndex > 0){
    fourIndex--;
    fourSlider.style.transform =
      `translateX(-${fourIndex * 25}%)`;
  }
}















let currentIndex = 0;

const carouselTrack = document.querySelector(".slider-liness");
const totalItems = document.querySelectorAll(".cardss").length;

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

document.querySelector(".btnss_right").onclick = goNext;
document.querySelector(".btnss_left").onclick = goPrev;
