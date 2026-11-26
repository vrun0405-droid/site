let button1 = document.getElementById("все_посты")
let button2 = document.getElementById("только_подписки")

let div1 = document.getElementById("все_посты_контейнер")
let div2 = document.getElementById("посты_подписки")

if (button1 && div1 && div2) {
    button1.onclick = function () {
        div1.style.opacity = "1";
        div2.style.opacity = "0";
    };
}

if (button2 && div1 && div2) {
    button2.onclick = function () {
        div1.style.opacity = "0";
        div2.style.opacity = "1";
    };
}

// button1.onclick=function(){
//     div1.style.opacity="1"
//     div2.style.opacity="0"
// }

// button2.onclick=function(){
//     div1.style.opacity="0"
//     div2.style.opacity="1"
// }

let theme = document.getElementById("тема")
let html = document.documentElement
if(localStorage.getItem("theme")=="dark"){
    html.classList.add("dark")
    theme.innerHTML = '<img src="/static/crescent-moon.png" alt="" style="width: 100%; height: 100%;">'

}
theme.addEventListener("click", ()=>{
    html.classList.toggle("dark")
    if (html.classList.contains("dark")){
        localStorage.setItem("theme", "dark")
        theme.innerHTML = '<img src="/static/crescent-moon.png" alt="" style="width: 100%; height: 100%;">'
    }
    else{
        localStorage.setItem("theme", "light")
        theme.innerHTML = '<img src="/static/sun.png" alt="" style="width: 100%; height: 100%;">'
    }
})