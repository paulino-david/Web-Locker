<script setup>

import { ref } from 'vue';
import { router } from '@/router/index.js'
import { useRoute } from 'vue-router';
import { logOut_popout } from '@/js/popup';


const menu = ref(false)

const ruta = useRoute()
const origen = ruta.query.origin
console.log(origen)

</script>

<template>
  <div class="menu-btns">
    <div v-show="menu" class="perfil menu animate__animated animate__slideInUp">
      <img src="../../img/Perfil_pro.jpeg" alt="Perfil del usuario">
    </div>

    <button :style="{ display: origen == 'Dashboard' ? 'none' : 'flex' }"
      @click="() => router.push({ name: 'Nueva web', query: { origin: 'Dashboard' } })" v-show="menu"
      class="menu animate__animated animate__slideInUp ">
      <i class="fa-solid fa-plus"></i>
    </button>

    <button :style="{ display: origen == 'Dashboard' ? 'none' : 'flex',fontSize:'14rem',backgroundColor: '#cb0d0d4d',color:'red' }"
      @click="() => logOut_popout()" v-show="menu"
      class="menu animate__animated animate__slideInUp ">
      <i class="fa-solid fa-right-from-bracket" :style="{ display: origen == 'Dashboard' ? 'none' : 'flex',fontSize:'1.3rem' }"></i>
      <!-- <i  class="fa-solid fa-person-walking-arrow-right" :style="{ display: origen == 'Dashboard' ? 'none' : 'flex',fontSize:'1.3rem' }"></i> -->
    </button>
    <button class="menu" @click="menu = !menu">
      <i :class="menu ? 'fa-solid fa-xmark' : 'fa-solid fa-bars-staggered'"></i>
    </button>
  </div>
</template>

<style lang="sass">
.menu-btns
    position: absolute
    display: none
    flex-direction: column
    justify-content: center
    align-items: center
    bottom: 0
    right: 0
    gap: 1rem
    margin-right: 1rem



    .menu
        width: 4rem
        height: 4rem
        border-radius: 20rem
        padding: 1rem
        font-size: 2.5rem
        display: flex
        align-items: center
        justify-content: center

        img
            width: 100%
            height: 100%
            border-radius: 20rem

    .addmore, .perfil
        width: 3.5rem
        height: 3.5rem
        padding: 1rem

    .perfil
        padding: 0




@media only screen and (max-width: 480px)
    .menu-btns
        display: flex


</style>
