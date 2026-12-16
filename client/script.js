// prof code
let socket = new WebSocket("wss://botthing-u7mj.onrender.com/");
let prompt = document.getElementById("prompt");
let enter = document.getElementById("enter");
let response = document.getElementById("response");

socket.addEventListener("open", () => {
  //suggestions
  let suggestions = document.querySelectorAll(".suggestions button");

  for (let button of suggestions) {
    button.addEventListener("click", () => {
      socket.send(button.innerText);
    });
  }

  //ask button
  document.getElementById("enter").addEventListener("click", () => {
    let prompt = document.getElementById("prompt");
    let input = prompt.value;
    socket.send(input);
    prompt.value = "";

    //bot response
  });
  socket.addEventListener("message", (message) => {
    console.log(message.data);
    response.innerText = message.data;
    //next step p tag getelementid of that tag and attach text to .innertext
    // display data in screen here instead of console.log
  });
});
