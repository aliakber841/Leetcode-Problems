/**
 * @param {Array} arr
 * @param {number} size
 * @return {Array}
 */
var chunk = function(arr, size) {
    let result=[]
    let i=0
    let n=arr.length
    while (i<n){
        let current=[]
        while (current.length<size && i<n){
            current.push(arr[i])
            i+=1
        }
        result.push(current)
    }
    return result
};
