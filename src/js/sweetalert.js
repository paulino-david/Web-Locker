
export const mialert = (titulo, texto, icono, position = "top", confirm = false, toast = true, timer = true) => {
    return Swal.fire({
        title: titulo,
        text: texto,
        // width:"100vw",
        // margin:0,
        iconHtml: icono == "success"?'<i class="fa-solid fa-circle-check"></i>':'<i class="fa-solid fa-circle-xmark"></i>',
        timer: timer ? 3000 : null,
        showConfirmButton: confirm,
        toast: toast,
        position: position,
        customClass: {
            popup: icono == "success" ? "alerta sweetBien" : "alerta sweetError",
            texto: "sweetTexto",
            title: "sweetTitle",
            icon: "sweetIcono",
            toast: "sweetToast"
        }
    });
}

