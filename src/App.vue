<script setup>
import "animate.css"
import { RouterView } from 'vue-router';


</script>

<template>
  <main>
    <RouterView />
  </main>
</template>

<style lang="sass">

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


</style>
