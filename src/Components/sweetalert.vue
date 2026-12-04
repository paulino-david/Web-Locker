<script>

const mialert = (titulo,texto,icono,timer=true,confirm=false,toast=true) => {
    return Swal.fire({
        title: titulo,
        text: texto,
        icon: icono,
        timer:timer?1500:null,
        showConfimButton:confirm,
        toast:toast
    });
}

</script>
<template>
    <div>
        {{ mialert }}
    </div>
</template>


<style lang="scss" scoped></style>