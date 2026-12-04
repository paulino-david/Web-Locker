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

* 
  margin: 0
  padding: 0
  box-sizing: border-box
  font-family: "Roboto", sans-serif
  font-size: 16px
  h2
    font-size: 1.5rem
  list-style: none
  
main
  display: flex
  flex-direction: column
  justify-content: center
  align-items: center
  height: 100dvh
  // gap: rem
  background-color: #f6f4f1



</style>
