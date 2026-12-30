<script setup >
import { popup } from '@/js/popup';
import router from '@/router';

defineProps({
    nombre:{type:String},
    webs:{type:Array},
    reload:{type:Function},
    estado: {type:Boolean}
})


</script>
<template>
    <div class="tarjeta" >
        <div class="img-status">
            <div class="img">
                <img src="https://images.rawpixel.com/image_png_social_square/czNmcy1wcml2YXRlL3Jhd3BpeGVsX2ltYWdlcy93ZWJzaXRlX2NvbnRlbnQvdjkzNC1udW5ueS0xNC5wbmc.png?s=-htRGYRwxBXUzl2aOIDwkm2SayRoMExh5qYbbRrCZbo" alt="imagen de web">
            </div>
            <div class="status">
                <h3 v-show="estado">
                    Subida
                </h3>
                <h3 v-show="!estado" class="no-subida">
                    No subida
                </h3>
            </div>
        </div>
        <div class="nombre-btns">
            <div>
                <strong>{{ nombre }}</strong>
            </div>

                <div class="btns">
                    <button  type="button" @click="router.push({name: 'Web',query:{origin:'tarjeta',web:nombre}})"><i class="fa-solid fa-pen-to-square"></i></button><button @click="()=>popup('Borrar web',`¿Seguro quiere borrar la web ${nombre}?`,'borrar',{nombre,reload})" class="borrar" type="button"><i class="fa-solid fa-trash-arrow-up"></i></button>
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
        gap: 1rem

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

        .no-subida
          color: red
          background-color: #cb0d0d4d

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

.activa
    border: solid 4px #005A9C
    // transition: .5s
@media only screen and (max-width:480px)
    .tarjeta
        display: flex
        flex-direction: row
        max-height: 10rem

        width: 100%

        .nombre-btns
            flex-direction: column
            // justify-content: flex-end
            align-items: flex-end
            gap: 1rem

</style>
