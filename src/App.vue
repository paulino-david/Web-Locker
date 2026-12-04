<script setup>
import login from './Components/login.vue'
import logo from './Components/logo.vue'
</script>

<template>
  <main>
    <logo/>

    <login />
  </main>
</template>

<style lang="sass" scoped>

* 
  margin: 0
  padding: 0
  box-sizing: border-box
  font-family: "Roboto", sans-serif
  font-size: 16px

main
  display: flex
  flex-direction: column
  justify-content: center
  align-items: center
  height: 100dvh
  // gap: rem
  background-color: #f6f4f1

</style>
