<script setup lang="ts">
import Header from '@/Components/header.vue';
import Mini_menu from '@/Components/mini_menu.vue';
import Tarjeta from '@/Components/tarjeta.vue';
import { onMounted, ref } from 'vue';

const user = JSON.parse(localStorage.getItem("User")) ?? ""
const webs = ref()
const trajeta_activa = ref()

const informacion = ref()

const leer_webs = async () =>{
    const formData = new FormData()
    formData.append("user",user)

    const axxios = axios.create({baseURL:"/api/"})
    const api = await axxios.post("leer_webs",formData)

    webs.value = await api.data.webs
    console.log(Array.from(webs.value))

}

onMounted( async () =>{
    await leer_webs()
})

const datos_tarjeta = async (web,index) => {
    const formData = new FormData()
    formData.append("user", user)
    formData.append("web",web)

    const axxios = axios.create({ baseURL: "/api/" })
    const api = await axxios.post("leer_datos_web", formData)

    const respuesta = await api.data
    informacion.value= respuesta.data
    console.log(informacion.value)

    trajeta_activa.value = trajeta_activa.value === index ? null : index

}



// leer_webs()

</script>

<script setup>

</script>

<template>

    <div class="dashboard animate__animated animate__fadeIn">
        <!-- el webs = $event es para decir que el evento use la variable dentro de el -->
        <Header :webs="webs" @busqueda="webs = $event"></Header>
        <Mini_menu></Mini_menu>
        <div class="webs">
            <div class="mis_webs">

                <h2>
                    Mis webs
                </h2>

                <section class="seccion_webs">

                    <Tarjeta @click="()=>datos_tarjeta(web.web,indice)" 
                        :estado="web.estado"
                        :webs="Array.from(webs)"
                        :nombre=web.web v-for="web,indice in webs" :reload="leer_webs" :key="indice"
                        :class="{activa: trajeta_activa==indice}">
                    </Tarjeta>

                </section>
            </div>

            <aside class="info_webs">
                <h2>
                    Informacion de la web
                </h2>
                <div class="web_perfil">
                    <img src="https://images.rawpixel.com/image_png_social_square/czNmcy1wcml2YXRlL3Jhd3BpeGVsX2ltYWdlcy93ZWJzaXRlX2NvbnRlbnQvdjkzNC1udW5ueS0xNC5wbmc.png?s=-htRGYRwxBXUzl2aOIDwkm2SayRoMExh5qYbbRrCZbo"
                        alt="perfil de la web">
                </div>
                <div class="info">
                    <div class="descripcion">
                        <h3>
                            Descripcion
                        </h3>

                        <p>
                            {{informacion?.descripcion}}
                        </p>

                    </div>
                    <div class="mas_info">
                        <h3>
                            Más informacion
                        </h3>

                        <div class="datos">
                            <div>
                                <strong>Nombre: </strong><samp>{{ informacion?.nombre }}</samp>
                            </div>
                            <div>
                                <strong>Email: </strong><samp>{{informacion?.email}}</samp>
                            </div>
                            <div>
                                <strong>Dominio: </strong><samp>{{ informacion?.dominio }}</samp>
                            </div>
                            <div>
                                <strong>Fecha de despliegue: </strong><samp>{{ informacion?.fecha_registro }}</samp>
                            </div>

                        </div>

                    </div>
                </div>
            </aside>
        </div>

    </div>


</template>

<style lang="sass" scoped>
.dashboard
    width: 100%
    height: 100%
    display: flex
    flex-direction: column
    align-items: center
    justify-content: center
    position: relative
    // gap: 1rem
    .webs
        height: 90%
        width: 92%
        display: flex
        gap: 30px
        padding: 1rem

        .mis_webs
            display: flex
            flex-direction: column
            width: 80%

        .seccion_webs
            // background-color: rgba(0, 0, 0, 0.25)
            height: 100%
            width: 100%
            display: grid
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr))
            gap: 1rem
            justify-items: center
            overflow-y: auto
            padding: 1rem 0

        .info_webs
            width: 20%
            .web_perfil
                display: flex
                align-items: center
                justify-content: center
                height: 25%

                img
                    width: 40%
                    border-radius: 20rem

            .info
                width: 100%
                height: 65%
                display: flex
                flex-direction: column
                gap: 10px

                .descripcion
                    padding: .5rem
                    height: 60%
                    background-color: rgba(0, 0, 0, 0.10)
                    border-radius: 10px
                    display: flex
                    flex-direction: column
                    gap: 1rem

                    p
                        overflow-y: auto

                .mas_info
                    padding: 1rem .5rem

                    background-color: rgba(0, 0, 0, 0.10)
                    border-radius: 10px
                    display: flex
                    flex-direction: column
                    gap: 1rem

                    .datos
                        display: flex
                        flex-direction: column
                        gap: .5rem
                        overflow-y: auto
                        div
                            width: 100%
                            background-color: rgba(0, 0, 0, 0.10)
                            padding: .3rem
                            border-radius: .5rem


@media only screen and (max-width: 480px)
    .info_webs
        display: none

    .mis_webs,.webs
        width: 100% !important

    .seccion_webs
        width: 100% !important
        padding: auto 0
        display: flex !important
        flex-direction: column
        gap: 1rem !important
        align-item: flex-start



</style>
