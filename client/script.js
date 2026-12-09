// prof code
let socket = new WebSocket("wss://botthing-u7mj.onrender.com/");
let prompt = document.getElementById("prompt");
let enter = document.getElementById("enter");
let response = document.getElementById("response")

enter.addEventListener("click",()=>{
    socket.send(prompt.value);
});

socket.addEventListener("message", (event)=>{
    response.textContent = event.data;
})

socket.addEventListener('open',()=>{
document.getElementById("enter").addEventListener("click", ()=>{
    let prompt = document.getElementById("prompt");
    let input = prompt.value;
    socket.send(input);
prompt.value = "";


});
socket.addEventListener('message',(message)=>{
console.log(message.data);
//next step p tag getelementid of that tag and attach text to .innertext 
// display data in screen here instead of console.log
})
});
