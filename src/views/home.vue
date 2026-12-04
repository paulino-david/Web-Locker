<script>
import router from "@/router";

setTimeout(()=>router.push("/Login"),3000)

</script>

<template>
    <div class="animate__animated animate__fadeIn home">
        <img src="../../img/web-locker.png" alt="">
    </div>
</template>

<style lang="sass">
.home
    width: 100%
    object-fit: fill
    display: flex
    justify-content: center
    img
        width: 50%

@media only screen and (max-width:480px)
    .home
        img
            width: 100%
</style>