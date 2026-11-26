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