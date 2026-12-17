<script setup>
import { ref } from 'vue';

const menu = ref(false)
</script>

<template>
    <div class="menu-btns">
        <button v-show="menu" class="menu ">
            <i class="fa-solid fa-plus"></i>
        </button>
        <button class="menu" @click="menu=!menu">
            <i :class="menu?'fa-solid fa-xmark':'fa-solid fa-bars-staggered'"></i>
        </button>
    </div>
</template>

<style lang="sass">
.menu-btns
    position: absolute
    display: flex
    flex-direction: column
    bottom: 0
    right: 0
    gap: 1rem
    margin-right: 1rem 
        

    .menu
        width: 3.5rem
        height: 3.5rem
        border-radius: 20rem
        padding: 1rem
        font-size: 2rem
        display: flex
        align-items: center
        justify-content: center


@media only screen and (max-width: 480px)
    .menu-btns
        display: flex


</style>