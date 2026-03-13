var foldBtns = document.getElementsByClassName("fold-button");

for (var i = 0; i < foldBtns.length; i++) {
  foldBtns[i].addEventListener("click", function (event) {
    var button = event.target;
    var post = button.parentElement.parentElement; // .one-post

    if (button.innerHTML === "Свернуть") {
      post.classList.add("folded");
      button.innerHTML = "развернуть";
    } else {
      post.classList.remove("folded");
      button.innerHTML = "Свернуть";
    }
  });
}
