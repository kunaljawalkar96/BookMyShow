let ImageCart=[
    "https://assets-in-gm.bmscdn.com/promotions/cms/creatives/1775735161813_scream7web.jpg",
    "https://assets-in-gm.bmscdn.com/promotions/cms/creatives/1776147441443_popwebnew.jpg"
]

let CoroImg=document.getElementById("CoroImg")
let Images=document.createElement("img")
    Images.src=ImageCart[0]

CoroImg.append(Images)

let i=0

function Prev(){
    Images.innerHTML=''
    
    if(i<0){
        i=ImageCart.length-1

    }
    Images.src=ImageCart[i--]
    CoroImg.append(Images)

}

function Next(){
    Images.innerHTML=''
    
    if(i>=ImageCart.length){
        i=0
    }
    Images.src=ImageCart[i++]
    CoroImg.append(Images)
}

setInterval(function(){
    Next()
},3000)