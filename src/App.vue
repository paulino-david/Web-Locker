<script setup>
import "animate.css"
import { RouterView } from 'vue-router';
import VerfEmail from "./views/Sesion/verfEmail.vue";
import Passwd from "./views/Sesion/passwd.vue";

</script>

<template>
  <main>
    <!-- <Passwd/> -->
    <RouterView />
  </main>
</template>

<style lang="sass">

.popUp
  border-radius: 15px
  .ok
    background-color: red
    width: 10rem

  .sweetIcono
    i
      font-size: 3rem
    border: none

.sweetBorrar
  background-color: #f6f4f1
  backdrop-filter: blur(4px)



.alerta
  color: black
  display: flex
  align-item: center
  // justify-content: center
  // text-align: center
  // width: 100rem

  .sweetIcono
    border: none
    i
      font-size:1.7rem

  .sweetTitle
    text-align: center
.sweetError
  background-color: red
  color: white

.sweetBien
  background-color: #E4FF30

.sweetNormal
  background-color: #005A9C
  color: white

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



</style>
