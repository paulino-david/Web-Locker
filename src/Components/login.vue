<script setup>
import { ref } from 'vue'

const contraseña = ref("")
const usuario = ref("")

const showPasswd = ref(false)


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
                    <input v-model="usuario" placeholder="Usuario" @input="() => usuario = usuario.toUpperCase()"
                        type="text" name="" id="">
                </div>
                <div class="input">
                    <samp><i class="fa-solid fa-lock"></i></samp>
                    <input v-model="contraseña" placeholder="Contraseña" :type="showPasswd?'text':'password'"
                        name="" id=""><samp><i @click="showPasswd=!showPasswd" :class='["see","fa-solid",showPasswd?"fa-eye":"fa-eye-slash"]'></i></samp>
                </div>
            </div>

            <!-- <div> -->

            <!-- <div class="olvidapasswd"> -->
            <a href="">¿Has olvidado tu contraseña?</a>
            <!-- </div> -->


            <button type="submit">
                Iniciar sesion
            </button>
            <a href="">¿No tienes cuenta?</a>

            <!-- </div> -->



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

    legend
        display: flex
        align-items: center
        gap: 1rem
        padding: 0 1rem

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
        // height:30%
    fieldset
        width: 100%
        height: 90%
        border: none
    .input
        width: 100%

</style>
