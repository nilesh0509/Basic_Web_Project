//calculate sum
function createInputs() {
  let n = Number(document.getElementById("count").value);
  let inputDiv = document.getElementById("inputs");

  inputDiv.innerHTML = "";

  for (let i = 1; i <= n; i++) {
    inputDiv.innerHTML += `
            <input type="number" class="num" placeholder="Enter number ${i}">
        `;
  }
}

function calculateSum() {
  let numbers = document.querySelectorAll(".num");
  let sum = 0;

  numbers.forEach(function (input) {
    sum += Number(input.value);
  });

  document.getElementById("result").innerText = "Sum = " + sum;
}

//to find odd and even
let inputsoe = document.querySelector("#inputsoe");
let resultoe = document.querySelector("#resultoe");

inputsoe.innerHTML = `<input type="number" class="numoe" placeholder="Enter number">`;

function checkoe() {
  let inp = document.querySelector(".numoe").value;
  if (inp === "") {
    resultoe.innerText = "Please enter a Number";
    resultoe.style.color = "red";
    return
  }

  let numoe = Number(inp)
  if (numoe % 2 === 0) {
    resultoe.innerText = `${numoe} is an Even Number`;
    resultoe.style.color = "green";
} else {
    resultoe.innerText = `${numoe} is an Odd Number`;
    resultoe.style.color = "blue";
  }
}

// find maximum number from n numbers
function createInputsMax() {
  let numax = Number(document.getElementById("countmax").value);
  let inputMax = document.getElementById("inputsmax");

  inputMax.innerHTML = "";

  for (let i = 1; i <= numax; i++) {
    inputMax.innerHTML += `
            <input type="number" class="numax" placeholder="Enter number ${i}">
        `;
  }
}

function checkMax() {
  let numbers = document.querySelectorAll(".numax");

  let max = Number(numbers[0].value);

  numbers.forEach(function (input) {
    let value = Number(input.value)
    if(value > max){
        max = value
    }
  });

  let resultMax = document.getElementById("resultMax");
  resultMax.innerText = `${max} is max number`;
  resultMax.style.color = "green"

}
