// console.log("externaljs");
// let x
// x=10
// console.log(x)
var studentname="komal"
var age=30
console.log(studentname)
console.log(age)


// var function scope
function display(){
    if (true){
        var msg="aree mitrra"
        console.log(msg)
    }
    console.log(msg)
}
display()
// y bhai block k andr chal raha h mtlb function k andr ...har jagah chal raha h ...lekin function k bahar nhi isliye function scope h 

let stuname='komal'
console.log(stuname)



//let wala variable
function dis(){
    if(true){
        let msg="aree bhai ture ka mtlb h hamesha chalega code"
        console.log(msg)
    }
    // console.log(msg)
}
dis()
//let console.log(msg) y wala block k bahar error de dega kyuki let block scope h 


// const x=10
// const x=20
// console.log(x) reassign allow in h +block scope h 


const s={
    name1:"aniii",
    marks:90
}
console.log(s)
s.name1='shree'

console.log(s)
//yaha p override ho jayega kyuki y object h -- yaha p object k andr ki properties chnge ho skti h ---lekin object direct override nhi ho skta h 

const Number =[1,2 ,3,4]
console.log(Number)
Number.push(9000)
console.log(Number) //bhale const ho element add kar skte h lekin reassing nhi kr skte h

const num=[1,2,3,4]
num=[100,200]
console.log(num)




