let b1 = document.getElementById("Посты")
let b2 = document.getElementById("Друзья")
let b3 = document.getElementById("Сохранённые")

b1.onclick=function(){
    b1.style.backgroundColor="black"
    b1.style.color="white"
    b2.style.backgroundColor="white"
    b3.style.backgroundColor="white"
    b2.style.color="black"
    b3.style.color="black"
}
b2.onclick=function(){
    b2.style.backgroundColor="black"
    b2.style.color="white"
    b1.style.backgroundColor="white"
    b3.style.backgroundColor="white"
    b1.style.color="black"
    b3.style.color="black"
}
b3.onclick=function(){
    b3.style.backgroundColor="black"
    b3.style.color="white"
    b1.style.backgroundColor="white"
    b2.style.backgroundColor="white"
    b1.style.color="black"
    b2.style.color="black"
}