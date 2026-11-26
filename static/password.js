let password = document.getElementById("41")
let passsword_error = document.getElementById("passsword_error")
let form_registration = document.getElementById("form_registration")
password.addEventListener("invalid", event => event.preventDefault())
form_registration.addEventListener("submit", event => {
    if(password.value.length < 6){
        event.preventDefault();
        passsword_error.textContent="Минимум 6 символов!"
    }
    else{passsword_error.textContent=""}
})
