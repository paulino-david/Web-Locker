<script setup>

</script>

<template>
    <div class="header">
        <div class="img">
            <img src="../../img/web-locker.png" alt="">
        </div>
        <div class="input-select">
            <div class="input">
                <input type="search" class="buscar">
            </div>
            <div class="select">
                <select name="" id="">
                    <option value="">Buscar por</option>
                </select>
            </div>
        </div>
        <div class="add-web-btn">
            <button>
                <i class="fa-solid fa-plus"></i>
            </button>
        </div>
    </div>
</template>

<style lang="sass" scoped>

.header
    display: flex
    align-items: center
    width: 100%
    justify-content: space-between
    // height: 10rem
    border: solid 2px rgba(0, 0, 0, 0.25)
    .img
        width: 20%
        height: 100%
        display: flex
        justify-content: center
        align-items: center
        // background-color: red
        img
            width: 100%
            height: 50%
            object-fit: cover

    
    .input-select
        width: 60%
        display: flex
        justify-content: center
        gap: 1rem
        .input
            width: 50%
            height: 3rem
            input
                height: 100%
                width: 100%

    .add-web-btn
        width: 20%


</style>