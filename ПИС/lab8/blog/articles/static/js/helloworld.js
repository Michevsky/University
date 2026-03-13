// Массив студентов (скопирован из первой лабораторной)
var groupmates = [
  {
    name: "Василий",
    group: "912-2",
    age: 19,
    marks: [4, 3, 5, 5, 4],
  },
  {
    name: "Анна",
    group: "912-1",
    age: 18,
    marks: [3, 2, 3, 4, 3],
  },
  {
    name: "Георгий",
    group: "912-2",
    age: 19,
    marks: [3, 5, 4, 3, 5],
  },
  {
    name: "Валентина",
    group: "912-1",
    age: 18,
    marks: [5, 5, 4, 5],
  },
];

// Вывод всего массива в консоль
console.log(groupmates);
// Функция для добавления пробелов справа (аналог ljust из Python)
var rpad = function (str, length) {
  str = str.toString(); // преобразуем в строку (на случай, если передано число)
  while (str.length < length) {
    str = str + " "; // добавляем пробел в конец
  }
  return str;
};

// Функция для вывода таблицы студентов в консоль
var printStudents = function (students) {
  console.log(
    rpad("Имя студента", 15),
    rpad("Группа", 8),
    rpad("Возраст", 8),
    rpad("Оценки", 20),
  );
  for (var i = 0; i < students.length; i++) {
    console.log(
      rpad(students[i]["name"], 15),
      rpad(students[i]["group"], 8),
      rpad(students[i]["age"], 8),
      rpad(students[i]["marks"].join(", "), 20), // преобразуем массив оценок в строку
    );
  }
  console.log("\n"); // пустая строка для разделения
};

// Вызов функции для нашего массива
printStudents(groupmates);

var filterByGroup = function (students, groupName) {
  var filtered = [];
  for (var i = 0; i < students.length; i++) {
    if (students[i]["group"] === groupName) {
      filtered.push(students[i]);
    }
  }
  return filtered;
};

// Пример использования: отфильтровать студентов группы "912-2"
var group912_2 = filterByGroup(groupmates, "912-2");
console.log("Студенты группы 912-2:");
printStudents(group912_2);
