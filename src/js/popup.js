
export const popup = (titulo, texto, icono) => {
    return Swal.fire({
        title: titulo,
        text: texto,
        // width:"100vw",
        // margin:0,
        iconHtml: `<i class="fa-solid ${icono=="success"?"fa-circle-check":icono=="borrar"?"fa-trash-arrow-up":icono}"></i>`,   
        // showCancelButton: true,
        customClass: {
            popup: icono == "success" ? "popUp sweetBien" : icono == "borrar" ?"popUp sweetBorrar":"alerta sweetNormal",
            texto: "sweetTexto",
            title: "sweetTitle",
            confirmButton: "ok",
            icon: "sweetIcono",

        }
    });
}