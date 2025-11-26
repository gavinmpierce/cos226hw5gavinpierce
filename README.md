LinearMethod: Doesn't waste any space which is very nice. takes a long time to work around 6.5 seconds. compared to the other 2 linears it waste the 2nd least space because it has less collisions.

LinearMethod2: This version was the worst one because it had the most collisions which i expected but i wanted to see happen. It was virtually equal to the previous one so both are inefficient because it reaches the worst case of searching nearly 15k times a lot.

LinearMethod3: This version was by far the best it used prime numbers for each letter and multiplied the sum by each letters number this created the least collisions yet. It made a table in 4.3 seconds with 3k less collisions for the title version which was a MASSIVE change compared to the last one and this is for sure the best version. this is best if memory is a cocern and no spots can be wasted.

LinkedMethod: This version caused less collisions and way less time spent to do it but caused a lot of wasted space because it just places it next to the collision instead of finding a new spot

LinkedMethod2: This version caused the most collisions and most wasted space for a linked method due to the letter values being so close to each other and I would not use this

LinkedMethod3: This method used the same letter value system as the linearMethod3 which had amazing efficiency with 4k less spots wasted and 4k less collisions happening. This is the best option if you do not have to worry about memory and just want pure efficiency.


The most effective methods for situations where you need to hash something and not waste memory is linearMethod3 but this isnt useful if the list is long because it could be sorting through it for a LONG time

the most effective for situations where you aren't considered about memory is linkedMethod3 because of its speed 