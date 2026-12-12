
export const mialert = (titulo, texto, icono, position = "top", confirm = false, toast = true, timer = true) => {
    return Swal.fire({
        title: titulo,
        text: texto,
        // width:"100vw",
        // margin:0,
        iconHtml: `<i class="fa-solid ${icono=="success"?"fa-circle-check":icono=="error"?"fa-circle-xmark":icono}"></i>`,
        timer: timer ? 3000 : null,
        showConfirmButton: confirm,
        toast: toast,
        position: position,
        customClass: {
            popup: icono == "success" ? "alerta sweetBien" : icono == "error" ?"alerta sweetError":"alerta sweetNormal",
            texto: "sweetTexto",
            title: "sweetTitle",
            icon: "sweetIcono",
            toast: "sweetToast"
        }
    });
}

