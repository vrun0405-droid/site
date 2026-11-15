let button1 = document.getElementById("все_посты")
let button2 = document.getElementById("только_подписки")

let div1 = document.getElementById("все_посты_контейнер")
let div2 = document.getElementById("посты_подписки")

button1.onclick=function(){
    div1.style.opacity="1"
    div2.style.opacity="0"
}

button2.onclick=function(){
    div1.style.opacity="0"
    div2.style.opacity="1"
}