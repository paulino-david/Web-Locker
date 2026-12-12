<script setup>
import { ref } from 'vue'
import Logo from '@/Components/logo.vue'
import { mialert } from '@/js/sweetalert.js'
import router from '@/router/index.js'


const usuario = ref("")


const showPasswd = ref(false)
const showVerfPasswd = ref(false)

const contraseña = ref("")
const verfContraseña = ref("")


const mayuscula = ref(false)
const numero = ref(false)
const caracterEspecial = ref(false)
const longitud = ref(false)



const validarContrasena = () => {

    mayuscula.value = /[A-Z]/.test(contraseña.value)
    numero.value = /[0-9]/.test(contraseña.value)
    caracterEspecial.value = /[^A-Za-z0-9]/.test(contraseña.value)
    longitud.value = contraseña.value.length >= 8

}

const cambiarPasswd = async () => {
    if (!usuario.value || !contraseña.value || !verfContraseña.value) {
        mialert("Formulario incompleto", "", "error", "top", false, true, true)
    }

    else {

        if (!longitud || !caracterEspecial || !numero || !mayuscula || contraseña.value != verfContraseña.value) {
            mialert("Contraseñas invalidas", "", "error", "top", false, true, true)

        }
        else {
            // mialert("Usuario registrado correctamente","","success","top",false,true,true)
            try {
                const formData = new FormData()

                formData.append("user", usuario.value)
                formData.append("passwd", contraseña.value)
                const api = axios.create({ baseURL: "/api" })
                const axioss = await api.post("/new-passwd", formData)
                localStorage.setItem("User", JSON.stringify(usuario.value))
                router.push({ name: "Verificar email", query: { origin: "New-Passwd" } })
            }

            catch (e) {
                console.log(e.code)
                if (e.status == 404) {
                    mialert("Usuario no encontrado", "", "error", "top", false, true, true)
                }
            }
        }

    }
}

</script>

<template>

    <logo />

    <form class="animate__animated animate__fadeIn" @submit.prevent="cambiarPasswd" action="">
        <fieldset>

            <legend>
                <div>
                    <h2>Contraseña</h2> <samp><i class="fa-solid fa-key"></i></samp>
                </div>
                <p>
                    Cambio de contraseña
                </p>
            </legend>

            <div class="inputs">

                <div class="input">
                    <samp><i class="fa-solid fa-user"></i></samp>
                    <input v-model="usuario" placeholder="Usuario" @input="() => usuario = usuario.toUpperCase()"
                        type="text" name="" id="">
                </div>
                <div class="input">
                    <samp><i class="fa-solid fa-lock"></i></samp>
                    <input @input="validarContrasena" v-model="contraseña" placeholder="Nueva contraseña"
                        :type="showPasswd ? 'text' : 'password'" name="" id=""><samp><i
                            @click="showPasswd = !showPasswd"
                            :class='["fa-solid", showPasswd ? "fa-eye" : "fa-eye-slash"]'></i></samp>
                </div>
                <div
                    :class='[verfContraseña && verfContraseña == contraseña ? "samePasswd" : "no-samePasswd", "input"]'>
                    <samp><i class="fa-solid fa-lock"></i></samp>
                    <input v-model="verfContraseña" placeholder="Repita la contraseña"
                        :type="showVerfPasswd ? 'text' : 'password'" name="" id=""><samp><i
                            @click="showVerfPasswd = !showVerfPasswd"
                            :class='["fa-solid", showVerfPasswd ? "fa-eye" : "fa-eye-slash"]'></i></samp>
                </div>

                <div class="validaciones">
                    <p>La contraseña debe contener:</p>
                    <ul>
                        <li :class="longitud ? 'checked' : ''"><samp> <input type="radio" disabled :checked="longitud"
                                    name="" id=""></samp>Al menos 8
                            caracteres</li>
                        <li :class="mayuscula ? 'checked' : ''"><samp> <input type="radio" disabled :checked="mayuscula"
                                    name="" id=""></samp>Al menos una letra
                            mayúscula</li>
                        <li :class="numero ? 'checked' : ''"><samp> <input type="radio" disabled :checked="numero"
                                    name="" id=""></samp>Al menos un número
                        </li>
                        <li :class="caracterEspecial ? 'checked' : ''"><samp> <input type="radio" disabled
                                    :checked="caracterEspecial" name="" id=""></samp>Al menos un
                            carácter especial</li>
                    </ul>

                </div>
            </div>

            <router-link to="/Login">¿Ya te acuerdas de tu contraseña? Inicia sesion</router-link>

            <button type="submit">
                Confirmar
            </button>

            <!-- <router-link to="">¿No tienes cuenta?</router-link> -->

        </fieldset>
    </form>

</template>

<style lang="sass" scoped>

// .see
//     visibility: hidden
.logo
    height: 20%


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

    div
        display: flex
        gap: 1rem
        align-item: center

    legend
        gap: 0
        flex-direction: column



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

    button
        color: #F3F6F4
        width: 50%
        padding: .5rem
        font-size: 1.1rem
        border-radius: .5rem
        outline: none
        border: none
        background-color: #005A9C
        font-weight: 600
        cursor: pointer

.validaciones
    display: flex
    flex-direction: column
    gap: .5rem
    ul
        list-style: none
        padding: 0
        li
            display: flex
            align-items: center
            gap: 10px

    li
        color: red
        transition: .8s

    .checked
        color: green
        transition: .8s 

.samePasswd
    border: 2px solid green !important

.no-samePasswd
    border: 2px solid red  !important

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
    // .logo
    //   height: 10%

</style>
