<script setup lang="ts">
import Header from '@/Components/header.vue';
import Mini_menu from '@/Components/mini_menu.vue';
import { mialert } from '@/js/sweetalert.js';
// import Tarjeta from '@/Components/tarjeta.vue';

import { router } from '@/router/index.js'
import { onMounted, onUnmounted, ref } from 'vue';
import { useRoute } from 'vue-router';

const formulario = ref(null)

const user = JSON.parse(localStorage.getItem("User")) ?? ""
const rutas = useRoute()
const origin = ref(rutas.query.origin)

const ref_file = ref()

const file_choosen = ref()
const nombre = ref()
const dominio = ref()
const alias = ref()
const email = ref()
const descripcion = ref()

const datos_placeHolder = ref()


const onFile = (event: Event) => {

    const file = (event.target as HTMLInputElement).files?.[0] ?? null
    console.log(file)

    file_choosen.value = file

}

const subirWeb = async () => {

    try {

        let inputs = [nombre.value, dominio.value, alias.value, email.value, descripcion.value]

        // console.log(inputs.includes(undefined))

        if (!inputs.includes(undefined)) {

            const form = new FormData()

            form.append("user", user)
            form.append("zip", file_choosen.value)
            form.append("nombre", nombre.value)
            form.append("dominio", dominio.value)
            form.append("alias", alias.value)
            form.append("email", email.value)
            form.append("descripcion", descripcion.value)

            const api = axios.create({ baseURL: "/api" })

            const axxios = await api.post("/subir_nueva_web", form)
            const respuesta = await axxios.data

            console.log(respuesta)
            mialert("Web subida con exito", "", "success", "top", false, true, true)
            formulario.value.reset()
            file_choosen.value=undefined
        }
        else {
            mialert("Formulario incompleto", "", "error", "top", false, true, true)
        }

    }
    catch (e) {
        console.log(e.status)
        if (e.status == 409) {
            mialert("Web ya existente", "", "error", "top", false, true, true)

        }
        else if (e.status == 400) {
            mialert("Datos invalidos o incompletos", "", "error", "top", false, true, true)
        }
        // mialert("Error en el servidor", "", "error", "top", false, true, true)
    }

}

const edita_web = async () => {

    try {

        const formData = new FormData()

        formData.append("user", user)
        formData.append("web", datos_placeHolder.value?.nombre)
        formData.append("datos", JSON.stringify({
            nombre: nombre.value ?? "",
            dominio: dominio.value?? "",
            alias: alias.value ?? "",
            email: email.value?? "",
            descripcion: descripcion.value ?? ""
        }))

        const axxios = await axios.create({ baseURL: "/api/" })
        const api = await axxios.post("modificar_web", formData)

        const respuesta = await api.data
        mialert(respuesta.data, "", respuesta.icono, "top", false, true, true)
        console.log(respuesta)
        formulario.value.reset()

    }
    catch (e) {

        console.log(e.code)

        if (e.status == 409) {
            mialert("Web ya existente", "", "error", "top", false, true, true)

        }
        else if (e.status == 400) {
            mialert("Datos invalidos o incompletos", "", "error", "top", false, true, true)
        }
        
        else if (e.status==405){
            mialert("Debe rellenar el nombre si rellena el dominio y viceversa", "", "error", "top", false, true, true)

        }
    }

    // console.log(formData.get("datos"))
}

const datos_tarjeta = async () => {
    const formData = new FormData()
    formData.append("user", user)
    formData.append("web", rutas.query.web)

    const axxios = axios.create({ baseURL: "/api/" })
    const api = await axxios.post("leer_datos_web", formData)

    const respuesta = await api.data
    datos_placeHolder.value = respuesta.data

    console.log(datos_placeHolder.value)
}

if (origin.value == "tarjeta") {
    onMounted(() => {
        datos_tarjeta()
    })
    onUnmounted(() => {
        datos_placeHolder.value = undefined
    })
}

</script>


<template>

    <div class="new-web animate__animated animate__fadeIn">
        <Header :buscar="false" :new_web="false"></Header>
        <Mini_menu></Mini_menu>
        <div class="webs">
            <div class="div-volver">

                <i @click="() => router.push({ name: 'Dashboard' })" class="fa-solid fa-angle-left"></i>
                <h2 v-show="origin != 'tarjeta'">
                    Añadir nueva web
                </h2>

                <h2 v-show="origin == 'tarjeta'">
                    Editar web
                </h2>


            </div>

            <div class="down-web">

                <div class="mis_webs">

                    <form @submit.prevent="() => origin == 'tarjeta' ? edita_web() : subirWeb()" class="formulario"
                        action="" ref="formulario">

                        <div class="inputs">
                            <div class="input">
                                <label for="Nombre">Nombre</label>
                                <input name="Nombre" type="text" v-model="nombre"
                                    :placeholder="datos_placeHolder ? datos_placeHolder.nombre : 'Web'">
                            </div>
                            <div class="input">
                                <label for="Dominio">Dominio</label>
                                <input name="Dominio" type="text" v-model="dominio"
                                    :placeholder="datos_placeHolder ? datos_placeHolder.dominio : 'web.com'">
                            </div>
                        </div>

                        <div class="inputs">
                            <div class="input">
                                <label for="Alias">Alias</label>
                                <input name="Alias" type="text" v-model="alias"
                                    :placeholder="datos_placeHolder ? datos_placeHolder.alias : 'Un nombre breve de la web'"
                                    maxlength="10">
                            </div>
                            <div class="input">
                                <label for="Email">Email</label>
                                <input name="Email" type="email" v-model="email"
                                    :placeholder="datos_placeHolder ? datos_placeHolder.email : 'web@gmail.com'">
                            </div>
                        </div>

                        <div class="inputs">
                            <div class="input">
                                <label for="Descripcion">Descripcion</label>
                                <textarea name="Descripcion" v-model="descripcion" id=""
                                    :placeholder="datos_placeHolder ? datos_placeHolder.descripcion : 'Esta web sirve para ...'"></textarea>
                            </div>

                        </div>

                        <div class="subir-btn">
                            <button v-if="origin != 'tarjeta'" type="submit">
                                Subir <i class="fa-solid fa-cloud-arrow-up"></i>
                            </button>
                            <button v-if="origin == 'tarjeta'" type="submit">
                                Editar <i class="fa-solid fa-cloud-arrow-up"></i>
                            </button>
                        </div>

                    </form>

                </div>

                <aside class="info_webs">

                    <div class="web_perfil">

                        <i @click="() => ref_file?.click()" v-if="!file_choosen && origin != 'tarjeta'"
                            class="fa-solid fa-folder-plus"></i>
                        <i class="fa-solid fa-folder" @click="() => { if (origin != 'tarjeta') ref_file?.click() }"
                            v-if="file_choosen || origin == 'tarjeta'"></i>
                        <!-- <img :src="web_site"  > -->

                        <h3 v-if="file_choosen">
                            <samp>
                                {{ file_choosen.name ?? "" }}
                            </samp>
                            <samp class="eliminar" @click="file_choosen = ''">
                                Eliminar
                            </samp>

                        </h3>
                        <h3 v-if="origin == 'tarjeta'">

                            <samp>
                                {{ datos_placeHolder?.nombre }}
                            </samp>

                        </h3>
                    </div>


                    <input v-show="false" ref="ref_file" @change="onFile" type="file" value="" name="" id=""
                        accept=".zip,application/zip">

                    <div class="perfilDown">
                        <h3 v-if="origin != 'tarjeta'">
                            Click para seleccionar la carpeta de la web
                        </h3>
                        <h3 v-if="origin == 'tarjeta'">
                            Modifique lo que quiera y suba los cambios para aplicarlos
                        </h3>
                        <button type="button" v-if="origin != 'tarjeta'">
                            Guardar
                        </button>
                    </div>


                </aside>
            </div>
        </div>

    </div>


</template>

<style lang="sass" scoped>
.new-web
    width: 100%
    height: 100%
    display: flex
    flex-direction: column
    align-items: center
    justify-content: center
    position: relative
    gap: 1rem

    .webs
        height: 90%
        width: 92%
        display: flex
        flex-direction: column
        gap: 30px
        padding: 1rem

        .down-web
            display: flex
            gap: 30px

        .div-volver
            display: flex
            gap: 1rem
            align-items: center

            i
                font-size: 1.5rem
                font-weight: bolder
                cursor: pointer

        .mis_webs
            display: flex
            flex-direction: column
            width: 80%
            gap: 2rem


            .formulario
                display: flex
                flex-direction: column
                gap: 1rem

                .inputs
                    display: flex
                    gap: 2rem

                    .input
                        width: 50%
                        display: flex
                        gap: 1rem
                        flex-direction: column

                        input,textarea
                            width: 100%
                            height: 3rem
                            padding: 1rem
                            border-radius: 8px
                            border: none
                            outline: none
                            background-color: rgba(0, 0, 0, 0.06)
                            resize: none

                    
                        textarea
                            height: 7rem
                            


        .info_webs
            width: 20%
            display: flex
            flex-direction: column
            justify-content: flex-start
            align-items: center
            // gap: rem
            // background-color: red


            .web_perfil
                display: flex
                flex-direction: column
                align-items: center
                justify-content: center
                height: 15rem
                width: 15rem
                gap: 1rem
                // background-color: red


                h3
                    display: flex
                    flex-direction: column
                    gap: 1rem
                    justify-content: center
                    align-items: center

                    samp
                        font-size: 1.5rem

                .eliminar
                    color: red
                    cursor: pointer
                    font-size: 16px

                i
                    font-size: 10rem
                    color: #005A9C
                    cursor: pointer
                img
                    width: 100%
                    height: 100%
                    // height: 10rem
                    border-radius: 20rem
                    object-fit: cover
                    object-position: top

            .perfilDown
                display: flex
                flex-direction: column
                // height: 70%
                justify-content: center
                align-items: center
                gap: 1rem

                h3
                    text-align: center
                    color: grey
                // background-color: green

            
    .addmore
        display: none !important

    .subir-btn
        width: 100%
        justify-content: center
        display: flex
        margin-top: 2rem
        button
            width: 30%

    
@media only screen and (max-width: 480px)

    .webs
        flex-direction: column-reverse

    .info_webs
        display: none

    .mis_webs,.webs
        width: 100% !important
    .seccion_webs
        width: 100% !important
        padding: auto 0

    .addmore
        display: none !important

    .inputs
        flex-direction: column

    .down-web
        flex-direction: column-reverse
        overflow-y: auto

    .info_webs
        justify-content: center !important
        width: 100% !important

    .subir-btn
        button
            font-size: 1.2rem
            width: 50% !important

    .web_perfil
        height: 10rem !important
        width: 10rem !important
        i
            font-size: 8rem !important

</style>