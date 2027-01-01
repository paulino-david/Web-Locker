<script setup>
import { logOut_popout } from '@/js/popup';
import { router } from '@/router/index.js';
import { ref } from 'vue';
import { useRoute } from 'vue-router';

const user = JSON.parse(localStorage.getItem("User")) ?? ""

const props = defineProps({
    buscar: { type: Boolean, default: true },
    new_web: { type: Boolean, default: true },
    webs: { type: Array, default: [] }
})

const busqueda = ref("")
const emitir_busq = defineEmits(["busqueda"])

const ruta = useRoute()
console.log(ruta.query.origin)


const buscar_web = async () => {

    const formData = new FormData()
    formData.append("user", user)
    formData.append("web", busqueda.value)

    const axxios = await axios.create({ baseURL: "/api/" })
    const api = await axxios.post("buscar_web", formData)

    console.log(emitir_busq("busqueda"))
    emitir_busq("busqueda",api.data.data)

    // console.log(props.webs)
}

</script>

<template>
    <div class="header">
        <div class="img">
            <img src="../../img/web-locker.png" alt="">
        </div>
        <div class="input-select" v-show="buscar">
            <div class="input">
                <input type="search" @input="buscar_web" placeholder="Buscar web" v-model="busqueda" class="buscar">
                <i class="fa-solid fa-magnifying-glass"></i>
            </div>
            <div class="select">
                <select name="" id="">

                    <option value="" disabled selected>Buscar por</option>
                    <option value="">Webs subidas</option>
                    <option value="">Webs no subidas</option>

                </select>
            </div>
        </div>
        <div class="add-web-btn">
            <button v-show="new_web" @click="() => router.push({ name: 'Web', query: { origin: 'Dashboard' } })">
                Añadir web <i class="fa-solid fa-plus"></i>
            </button>
            <button
                :style="{ display: origen == 'Dashboard' ? 'none' : 'flex', fontSize: '14rem', backgroundColor: '#cb0d0d4d', color: 'red' }"
                @click="() => logOut_popout()" class="menu logout">
                <i class="fa-solid fa-right-from-bracket"
                    :style="{ display: origen == 'Dashboard' ? 'none' : 'flex', fontSize: '1.3rem' }"></i>
                <!-- <i  class="fa-solid fa-person-walking-arrow-right" :style="{ display: origen == 'Dashboard' ? 'none' : 'flex',fontSize:'1.3rem' }"></i> -->
            </button>
            <div class="perfil">
                <h1>
                    {{ user.slice(0,1) }}
                </h1>
            </div>

        </div>
    </div>
</template>

<style lang="sass">


.logout
    width: auto !important
    border-radius: 1rem
    justify-content: center
    align-items: center

.header
    display: flex
    align-items: center
    width: 95% 
    justify-content: space-between
    height: 5rem
    border: solid 2px rgba(0, 0, 0, 0.25)
    border-radius: 5px
    padding: 0 1rem

    .img
        width: 15%
        height: 100%
        display: flex
        justify-content: center
        align-items: center
        // background-color: red
        img
            width: 90%
            height: 100%
            object-fit: cover

    .input-select
        width: 75%
        display: flex
        justify-content: center
        align-items: center
        gap: 1rem
        .input
            width: 50%
            display: flex
            align-items: center
            // height: 2rem
            border-radius: 10px
            padding: .5rem
            background-color: rgba(217, 217, 217, 0.62)
            input
                padding: 0rem 1rem
                height: 100%
                width: 100%
                border: none
                border-radius: 10px
                outline: none
                font-size: 16px
                background-color: transparent

        select 
            background-color: rgba(217, 217, 217, 0.62)
            border: none
            padding: .5rem
            border-radius: 10px
            // width: 100%
            color: rgba(0, 0, 0, 0.50)
        i
            color: rgba(0, 0, 0, 0.50)
            

    .add-web-btn
        width: 22%
        display: flex
        gap: 1rem
        height: 100%
        align-items: center
        justify-content: end
        // background-color: red
        button
            // width: 30%
            height: 50%
            font-size: 1rem
        .perfil
            width: 15%
            cursor: pointer
            // height: 50%
            h1
                width: 100%
                height: 100%
                display: flex
                justify-content: center
                align-items: center
                font-size: 1.5rem
                border-radius: 50%
                padding: .3rem 1.3rem
                background-color: rgba(0, 0, 0, 0.15)

@media only screen and (max-width:480px)
    .add-web-btn
        display: none !important
    .input
        width: 100% !important
    select
        display: none !important

</style>