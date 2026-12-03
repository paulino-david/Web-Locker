<script setup>
import { ref } from 'vue'

const contraseña = ref("")
const usuario = ref("")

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

</script>

<template>

    <form @submit.prevent="" action="">
        <fieldset>
            <legend>
                <h2>Login</h2> <samp><i class="fa-solid fa-briefcase"></i></samp>
            </legend>

            <div class="inputs">
                <div class="input">
                    <samp><i class="fa-solid fa-user"></i></samp>
                    <input v-model="usuario" placeholder="Usuario" @input="validarContrasena" type="text" name="" id="">
                </div>
                <div class="input">
                    <samp><i class="fa-solid fa-lock"></i></samp>
                    <input v-model="contraseña" placeholder="Contraseña" @input="validarContrasena" type="password" name="" id="">
                </div>
            </div>

            <button type="submit">
                Iniciar sesion
            </button>

            
        </fieldset>
    </form>

</template>

<style lang="sass" scoped>

fieldset
    border: 1px solid grey
    padding: 2rem
    border-radius: 5px
    width: 400px
    display: flex
    flex-direction: column
    gap: 1rem

    legend
        display: flex
        align-items: center
        gap: 1rem
        padding: 0 1rem

    .inputs
        display: flex
        flex-direction: column
        gap: 1.5rem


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

.input
    display: flex
    gap: 10px
    border: 1px solid grey
    align-items: center
    padding: .5rem
    border-radius: 5px
    input
        font-size: 1rem
        border: none
        width: 100%
        outline: none

.checked
    color: green
    transition: .8s 

@media only screen and (max-width: 500px)
    form
        display: flex
        flex-direction: column
        align-items: center
        justify-content: center
        height: 100%
    fieldset
        width: 100%
        height: 90%
        border: none
    .input
        width: 100%

</style>
