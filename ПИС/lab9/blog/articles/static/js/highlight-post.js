$(document).ready(function () {
  // Находим все элементы с классом 'one-post'
  $(".one-post").hover(
    function (event) {
      // Функция при наведении (mouseenter)
      // Ищем внутри текущего поста элемент с классом 'one-post-shadow'
      $(this).find(".one-post-shadow").animate({ opacity: 0.1 }, 300);
    },
    function (event) {
      // Функция при убирании курсора (mouseleave)
      $(this).find(".one-post-shadow").animate({ opacity: 0 }, 300);
    },
  );
  // Эффект для логотипа
  $(".header img").hover(
    function () {
      // Увеличиваем ширину на 20px
      $(this).animate({ width: "+=20px" }, 200);
    },
    function () {
      // Возвращаем исходную ширину
      $(this).animate({ width: "-=20px" }, 200);
    },
  );
});
