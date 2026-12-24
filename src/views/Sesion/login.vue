<script setup>
import { ref } from 'vue'
import logo from '@/Components/logo.vue'
import { mialert } from '@/js/sweetalert.js'
import router from '@/router'

localStorage.setItem("User",JSON.stringify(""))

const contraseña = ref("")
const usuario = ref("")

const showPasswd = ref(false)

const log_in = async () => {
    const form = new FormData()
    if (!usuario.value || !contraseña.value) {

        mialert("Formulario incompleto", "", "error", "top", false, true, true)
    }
    else {

        form.append("user", usuario.value)
        form.append("passwd", contraseña.value)
        try {
            const api = axios.create({ baseURL: "/api" })
            const axxios = await api.post("/Login", form)
            console.log(axxios.data.datos)

            mialert("Login con exito", "", "success", "top", false, true, true)
            localStorage.setItem("User",JSON.stringify(usuario.value))

            setTimeout(()=>{
                router.push({name:"Dashboard"})
            },1500)
        }
        catch (e) {
            if (e.status == 401) {
                mialert("Usuario o contraseña incorrecta", "", "error", "top", false, true, true)
            }
            else if (e.status == 400){
                mialert("Datos no validos", "", "error", "top", false, true, true)
            }
            console.log(e.status,e.code)
        }
    }
}

</script>

<template>

    <logo />

    <form class="animate__animated animate__fadeIn" @submit.prevent="log_in" action="">
        <fieldset>
            <legend>
                <h2>Login</h2> <samp><i class="fa-solid fa-fingerprint"></i></samp>
            </legend>

            <div class="inputs">
                <div class="input">
                    <samp><i class="fa-solid fa-user"></i></samp>
                    <input v-model="usuario" placeholder="Usuario" @input="() => usuario = usuario.toUpperCase()"
                        type="text" name="" id="">
                </div>
                <div class="input">
                    <samp><i class="fa-solid fa-lock"></i></samp>
                    <input v-model="contraseña" placeholder="Contraseña" :type="showPasswd ? 'text' : 'password'"
                        name="" id=""><samp><i @click="showPasswd = !showPasswd"
                            :class='["see", "fa-solid", showPasswd ? "fa-eye" : "fa-eye-slash"]'></i></samp>
                </div>
            </div>

            <!-- <router-link :to="{name:'Verificar email',query:{origin:'/Login'}}"> -->
            <router-link :to="{ name: 'New-Passwd', query: { origin: 'Login' } }">
                ¿Olvidaste tu contraseña? Cambiala
            </router-link>

            <button type="submit">
                Iniciar sesion
            </button>

            <router-link to="/Register">¿No tienes cuenta? Registrate</router-link>

        </fieldset>
    </form>

</template>

<style lang="sass" scoped>

// .see
//     visibility: hidden

fieldset
    border: 1.5px solid #0b040447
    padding: 2rem
    border-radius: 5px
    width: 500px
    display: flex
    flex-direction: column
    align-items: center
    justify-content: center
    gap: 1.5rem



    .inputs
        display: flex
        flex-direction: column
        gap: 1.5rem
        width: 80%
        border-color: #0b040447

        .input
            display: flex
            gap: 10px
            border: 2px solid #8080804f
            align-items: center
            padding: .5rem
            border-radius: 5px
            width: 100%

            input
                font-size: 1rem
                font-weight: 500
                border: none
                width: 100%
                outline: none
                background-color: transparent

            &:focus-within
                border: 2px solid #005a9c85
                transition: 2s
                // .see
                //     visibility: visible

            &:not(:focus-within)
                border: 2px solid #8080804f
                transition: 2s



// ul
//     list-style: none
//     padding: 0
//     li
//         display: flex
//         align-items: center
//         gap: 10px

// li
//     color: red
//     transition: .8s


// .checked
//     color: green
//     transition: .8s

@media only screen and (max-width: 500px)
    form
        display: flex
        flex-direction: column
        align-items: center
        justify-content: center
        overflow: hidden
        width: 90%
        // height:30%
    fieldset
        width: 100%
        height: 90%
        border: none
    .input
        width: 100%

</style>
