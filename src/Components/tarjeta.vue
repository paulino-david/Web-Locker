<script setup >
import { popup } from '@/js/popup';

defineProps({
    nombre:{type:String},
    webs:{type:Array},
    estado: {default: ""}
})

const user = JSON.parse(localStorage.getItem("User")) ?? ""

const eliminar_web = async (nombre,webs) =>{

    const formData = new FormData()
    formData.append("user",user)
    formData.append("web",nombre)

    const axxios = axios.create({baseURL:"/api/"})
    const api = await axxios.post("eliminar_web",formData)

    webs.value = await api.data.webs
    console.log(webs.value)
}

</script>
<template>
    <div class="tarjeta">
        <div class="img-status">
            <div class="img">
                <img src="https://images.rawpixel.com/image_png_social_square/czNmcy1wcml2YXRlL3Jhd3BpeGVsX2ltYWdlcy93ZWJzaXRlX2NvbnRlbnQvdjkzNC1udW5ueS0xNC5wbmc.png?s=-htRGYRwxBXUzl2aOIDwkm2SayRoMExh5qYbbRrCZbo" alt="imagen de web">
            </div>
            <div class="status">
                <h3>
                    Estado
                </h3>
            </div>
        </div>
        <div class="nombre-btns">
            <div>
                <strong>{{ nombre }}</strong>
            </div>

                <div class="btns">
                    <button @click="()=>eliminar_web(nombre,webs)" type="button"><i class="fa-solid fa-pen-to-square"></i></button><button @click="()=>popup('Borrar web','¿Seguro quiere borrar esta web?','borrar')" class="borrar" type="button"><i class="fa-solid fa-trash-arrow-up"></i></button>
                </div>

        </div>
    </div>
</template>


<style lang="sass" scoped>
.tarjeta
    width: 250px
    height: 250px
    display: flex
    flex-direction: column
    justify-content: center
    align-items: center
    gap: .5rem
    background-color: rgba(0, 0, 0, 0.08)
    padding: 1rem
    border-radius: 15px
    box-shadow: 3px -3px 10px rgba(0, 0, 0, 0.18)

    .img-status
        display: flex
        flex-direction: column
        justify-content: center
        width: 100%
        align-items: center

    .img
        width: 60%
        img
            width: 100%
            border-radius: 20rem


    .status
        display: flex
        align-items: center
        width: 100%
        justify-content: left
        h3

            background-color: rgba(0, 145, 145, 0.08)
            padding: 5px
            border-radius: 10px
            color: rgba(0, 145, 145, 0.8)
            // text-align: right


    .nombre-btns
        width: 100%
        display: flex
        justify-content: space-between
        align-items: center

        strong
            font-size: 1.5rem


        .btns
            display: flex
            gap: 1rem
            button
                border-radius: 10rem

            .borrar
                background-color: rgba(244, 22, 22, 1)

@media only screen and (max-width:480px)
    .tarjeta
        display: flex
        flex-direction: row
        height: auto
        width: 100%

        .nombre-btns
            flex-direction: column
            // justify-content: flex-end
            align-items: flex-end
            gap: 1rem

</style>