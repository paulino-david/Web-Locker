
export const popup = (titulo, texto, icono, eliminar) => {
    return Swal.fire({
        title: titulo,
        text: texto,
        // width:"100vw",
        // margin:0,
        iconHtml: `<i class="fa-solid ${icono == "success" ? "fa-circle-check" : icono == "borrar" ? "fa-trash-arrow-up" : icono}"></i>`,
        // showCancelButton: true,
        customClass: {
            popup: icono == "success" ? "popUp sweetBien" : icono == "borrar" ? "popUp sweetBorrar" : "alerta sweetNormal",
            texto: "sweetTexto",
            title: "sweetTitle",
            confirmButton: "ok",
            icon: "sweetIcono",
        }
    }).then(async (result) => {
        if (result.isConfirmed) {

            // console.log(eliminar)
            const user = JSON.parse(localStorage.getItem("User")) ?? ""
            if (eliminar){

                let {nombre,reload} = eliminar

                const formData = new FormData()
                formData.append("user", user)
                formData.append("web", nombre)

                const axxios = axios.create({ baseURL: "/api/" })
                const api = await axxios.post("eliminar_web", formData)

                reload()

            }

        }

    });
}


export const logOut = (titulo, texto, icono, eliminar) => {
    return Swal.fire({
        title: titulo,
        text: texto,
        // width:"100vw",
        // margin:0,
        iconHtml: `<i class="fa-solid ${icono == "success" ? "fa-circle-check" : icono == "borrar" ? "fa-trash-arrow-up" : icono}"></i>`,
        // showCancelButton: true,
        customClass: {
            popup: icono == "success" ? "popUp sweetBien" : icono == "borrar" ? "popUp sweetBorrar" : "alerta sweetNormal",
            texto: "sweetTexto",
            title: "sweetTitle",
            confirmButton: "ok",
            icon: "sweetIcono",
        }
    }).then(async (result) => {
        if (result.isConfirmed) {

            // console.log(eliminar)
            const user = JSON.parse(localStorage.getItem("User")) ?? ""
            if (eliminar){

                let {nombre,reload} = eliminar

                const formData = new FormData()
                formData.append("user", user)
                formData.append("web", nombre)

                const axxios = axios.create({ baseURL: "/api/" })
                const api = await axxios.post("eliminar_web", formData)

                reload()

            }

        }

    });
}
