<script setup>
import Logo from '@/Components/logo.vue'
import { mialert } from '@/js/sweetalert'
import router from '@/router'
import { computed, ref, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'

const serv = async () => {
    const api = axios.create({ baseURL: "/api" })
    // const serv = api.post("/Register",formdata)
    const formdata = new FormData()

    formdata.append("user", JSON.parse(localStorage.getItem("User")))
    const serv = await api.post("/regenerar_codigo_de_verificacion", formdata)
    console.log(serv)
    return serv.data.datos
}


// const code = serv()
const valores = ref(["", "", "", "", "", ""])
const origen = computed(() => rutas.query.origin)
const verificar_codigo = async () => {
    const formData = new FormData()
    formData.append("user", JSON.parse(localStorage.getItem("User")))
    formData.append("code", valores.value.join(""))

    const api = axios.create({ baseURL: "/api" })
    const axxios = await api.post(`/${origen.value.toLowerCase()}/verificar_codigo`, formData)

    console.log(axxios)

    return axxios

}
const rutas = useRoute()
console.log(rutas.query.origin)
const listaInputs = ref([])

const verificador = computed(() => !valores.value.includes("") ? verificar_codigo() : false)

const comprobar = computed(() => {
    console.log(verificador.value)
    let test = (verificador.value && !valores.value.includes("")) ?? (!verificador.value && !valores.value.includes(""))
    return test
})

const segundo = ref(0)
const minuto = ref(2)

let id = null

onMounted(() => {

    id = setInterval(() => {
        if (segundo.value == 0 && minuto.value== 0) {

            clearInterval()
        }
        else { 
            
            if(segundo.value-1 == -1){
                segundo.value=59
                minuto.value--
            }
            else{
                segundo.value--
            }
        
        }
    }, 1000)
    // serv()
}
)
onUnmounted(() => clearInterval(id))

const reenviarCodigo = () => {
    mialert("Codigo reenviado", "", "fa-paper-plane", "top", false, true, true)
    serv()
    minuto.value = 2
    segundo.value = 0

}

const funcionInput = (i) => {
    if (valores.value[i] && i < 5) {
        listaInputs.value[i +1].focus()
    }
    else {

        if (!valores.value.includes('')) {

            listaInputs.value[i].blur()
            if (comprobar) {
                mialert(origen.value=="Register"?'Registro con exito':"Contraseña cambiada", '', 'success', 'top', false, true, true)

                let timeOut = setTimeout(() => {

                    router.push({ name: 'Login' })
                }, 1500)
                onUnmounted(() => clearTimeout(timeOut))
            }
            else if (!valores.value.includes('')) {
                mialert('Codigo incorrecto', '', 'error', 'top', false, true, true)
            }
        }
    }
}

</script>

<template>

    <Logo />

    <form class="animate__animated animate__fadeIn" action="" @submit.prevent="">
        <div class="head">

            <router-link :to="{ name: origen }">
                <i class="fa-solid fa-chevron-left"></i>
            </router-link>

            <h2>
                Verificacion de {{ origen == "Register" ? "email" : origen == "New-Passwd" ? "usuario" : "" }}
                <p>
                    {{ origen == "Register" ? "Creacion de nueva cuenta" : origen == "New-Passwd" ? "Cambio de contraseña" : "" }}
                </p>
            </h2>
            <samp>
                <i class="fa-solid fa-user-shield"></i>
            </samp>
        </div>

        <div class="inputs">

            <input v-for="(input, i) in valores" :ref="(el) => (listaInputs[i] = el)"
                :style="{ transitionDelay: `0.${i}s`, border: `${comprobar ? '2px solid #8ECA3C' : `${!valores.includes('') ? '2px solid red' : ''}`}` }"
                :class="verificador ? 'correcto input codigos' : 'input codigos'" :value="valores[i]" :key="i"
                pattern="[0-9]*" inputmode="numeric" type="text" name="" @input="(event) => {
                    valores[i] = event.target.value.replace(/[^0-9]/g, '')
                    funcionInput(i)
                }" placeholder="0" maxlength="1" id="" @keydown="(event) => {
                    if (!valores[i] && i > 0 && event.key == 'Backspace') {
                        listaInputs[i - 1].focus()
                    }

                }">

        </div>

        <div class="conteo">
            {{ String(minuto).length==1?"0"+String(minuto):minuto}}:{{ String(segundo).length==1?"0"+String(segundo):segundo }}
        </div>

        <div class="info">
            <p>
                Le enviaremos un codigo de verificacion a traves de su correo electromico que deberá copiar aqui para
                verificar su correo electronico.
            </p>

            <p>
                En caso de que no haya recibido ningun correo electronico de nuestra parte, por favor revise el
                forumario y asegurese que el correo electronico que insertó es el correcto.
            </p>
        </div>
        <div class="boton">
            <button @click="reenviarCodigo" :disabled="segundo != 0 && minuto!=0"
                :style="{ color: `${segundo != 0 && minuto!=0 ? '#c4c4c4' : 'white'}` }" type="button">
                Reenviar</button>
        </div>

    </form>
</template>

<style lang="sass" scoped>
.logo
    height: 20%

a
    color: #005A9C

form
    gap: 2rem
    display: flex
    flex-direction: column
    .head
        display: flex
        gap: 1rem
        justify-content: left
        width: 100%
        h2,i
            font-size: 1.4rem

    .conteo
        display: flex
        justify-content: center
        align-items: center
        width: 100%
.inputs
    display: flex
    gap: 2rem
    input
        display: flex
        gap: 10px
        border: 2px solid #8080804f
        align-items: center
        padding: .5rem
        border-radius: 5px
        width: 5rem
        font-size: 2rem
        font-weight: 500
        outline: none
        text-align: center
        background-color: transparent

        &:focus-within
            border: 2px solid #005a9c85
            transition: .5s


        &:not(:focus-within)
            border: 2px solid #8080804f
            transition: .5s
.info
    display: flex
    flex-direction: column
    gap: 1rem
    text-align: center
    color: grey
    max-width: 40rem

.boton
    display: flex
    justify-content: center
    align-items: center
    button
        color: #c4c4c4

@media only screen and (max-width: 500px)
    form
        display: flex
        flex-direction: column
        align-items: center
        justify-content: center
        overificadorlow: hidden
        width: 90%

    .inputs
        width: 100%
        gap: 1rem
        input
            width: 100%
            font-size: 2rem

    .boton
        width: 100%
        button
            width: 50%

</style>