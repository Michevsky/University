$(document).ready(function () {
  var $parallaxElements = $(".icons-for-parallax img");
  var $logo = $(".logo");
  var $window = $(window);

  $window.scroll(function () {
    var scrolled = $window.scrollTop(); // сколько пикселей прокручено сверху

    // Движение трёх картинок с разной скоростью
    $parallaxElements.each(function (index) {
      // скорость: для первой (index=0) – 0.1, для второй – 0.2, для третьей – 0.3
      var speed = 0.1 * (index + 1);
      var newTop = scrolled * speed;
      $(this).css("top", newTop + "px");
    });

    // Движение логотипа (со своей скоростью)
    $logo.css("top", scrolled * 0.05 + "px");
  });
});
