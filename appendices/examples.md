# Two prescribed demands on a pentagon and on a pentagon with a pendant path

[中文版](examples.zh-CN.md) · [General theorem](../README.md)

## The bare five-cycle

Number the vertices of $`C_5`$ consecutively $`0,1,2,3,4`$ and write $`e_i`$ for one pebble at $`i`$. The target $`D=a e_0+b e_2`$ requires both piles simultaneously. A move replaces two pebbles at one vertex with one at a neighbor. Write $`\pi(C_5,D)`$ for the least size that guarantees success from every initial placement.

**Theorem.** For positive integers $`a,b`$, put $`W=4\max(a,b)+2\min(a,b)`$. Then

```math
\pi(C_5,a e_0+b e_2)=W+1.
```

Every maximum-size failure has one pebble at $`1`$ and all its other $`W-1`$ pebbles at a single vertex. Its possible stack positions are

| Demands | Stack position |
| --- | --- |
| $`a>b`$ | $`3`$ |
| $`a=b`$ | $`3`$ or $`4`$ |
| $`a<b`$ | $`4`$ |

The reflection $`i\mapsto 2-i\bmod 5`$ exchanges the two demands, fixes $`1`$, and interchanges $`3`$ and $`4`$. We prove the theorem for $`a\ge b`$.

## A single required pebble

Five initial pebbles guarantee one at $`0`$. With at least seven present, a subconfiguration of at most four initial pebbles can supply one at $`0`$.

To see this, first use a pebble already at $`0`$, a pair at a neighbor, a stack of four at distance two, or two at a distance-two vertex whose neighbor toward $`0`$ holds one. Each construction uses at most four initial pebbles. If all these patterns are absent, each of the two arms $`(1,2)`$ and $`(4,3)`$ contains at most three pebbles. This proves the assertion for seven. With at least five present, one arm contains three, necessarily all at its far vertex. The other arm holds at least two. If it has a pair at its far vertex, send one of them across the far edge at the cost of the pair. The resulting stack of four reaches $`0`$. In the remaining case the other arm has one pebble at each vertex. Send a pair from the triple across the far edge, then proceed down that arm to $`0`$.

Consequently $`4k+1`$ pebbles guarantee $`k`$ at $`0`$ for each $`k\ge1`$. Extract one with a subconfiguration of at most four whenever $`k\ge2`$, reserving each output and keeping the other initial pebbles available. For $`k=1`$ use the five-pebble guarantee. These are the five-cycle instances of the rooted cycle formula and the diameter bound for obtaining a pebble at low cost. [Herscovici, Hester and Hurlbert, Proposition 2.3 and Theorem 2.4](https://arxiv.org/html/0905.3949v2)

## A pair of required pebbles

Any configuration of at least seven contains a subconfiguration of at most six initial pebbles that supplies one at $`0`$ and one at $`2`$. If a target is occupied, reserve that pebble and choose five other initial pebbles. They guarantee the other target by the preceding paragraph.

Now suppose both targets are empty and put $`x=p_1,\ y=p_3,\ z=p_4`$. The following patterns explicitly supply the pair.

| Available pebbles | Initial pebbles used | Delivery |
| --- | ---: | --- |
| $`x\ge4`$ | 4 | Send one from $`1`$ to each target. |
| $`x\ge2`$ and $`y\ge2`$ or $`z\ge2`$ | 4 | Use the pair at $`3`$ or $`4`$ for its adjacent target and the pair at $`1`$ for the other. |
| $`y,z\ge2`$ | 4 | Send one from $`3`$ to $`2`$ and one from $`4`$ to $`0`$. |
| $`\max(y,z)\ge4,\ \min(y,z)\ge1`$ | 5 | From the larger pile, send one to its adjacent target and one to the other pile. The latter can now supply its adjacent target. |
| $`\max(y,z)\ge6`$ | 6 | From that pile the two targets are at distances one and two. |

If $`x\ge2`$ and the first two rows do not apply, then $`x+y+z\le5`$. If $`x\le1`$, split according as $`\min(y,z)`$ is at least two, equals one, or equals zero. At total size at least seven these are covered by the last three rows. This proves the pair bound.

## The guarantee and a matching failure

Take $`W+1=4(a-b)+6b+1`$ initial pebbles. Extract $`b`$ pairs successively, each time using at most six initial pebbles and reserving both outputs. At least seven are available before the last extraction. When $`a>b`$, the remaining $`4(a-b)+1`$ or more guarantee the other $`a-b`$ pebbles at $`0`$. This proves the upper bound.

For the lower bound put $`W-1`$ pebbles at $`3`$ and one at $`1`$. Give vertex $`i`$ weight $`2^{\mathrm{dist}(3,i)}`$, so the weights in cyclic order are $`(4,4,2,1,2)`$. Every move weakly decreases total weight. The initial weight is $`W+3`$ and the target weight is $`4a+2b=W`$. Every move out of $`1`$ loses at least four units of weight. Such a move would make the target unreachable. If no move leaves $`1`$, its initial pebble remains in addition to the target and would force final weight at least $`W+4`$. Both possibilities give a failure of size $`W`$. When $`a=b`$, reflection gives the failure stacked at $`4`$ as well.

## All failures of maximum size

Suppose $`|p|=W`$. First take $`a=b=1`$, so $`W=6`$. If a target is occupied, reserve one pebble there and use the other five for the other target. Otherwise $`x+y+z=6`$. The four- and five-pebble patterns in the table solve every case except $`x\le1,\ \min(y,z)=0`$. In this last case $`x=0`$ gives a sufficient pure stack of six. For $`x=1`$ the two configurations are exactly the failures proved above.

It remains to consider $`a+b\ge3`$. Here $`W\ge10`$. A subconfiguration of at most five supplying a pair would leave at least $`W-5`$ initial pebbles. The upper bound already proved guarantees the residual demand $`(a-1)e_0+(b-1)e_2`$ from this many when $`b\ge2`$. When $`b=1`$, the residual demand is $`(a-1)e_0`$, and $`W-5=4(a-1)+1`$ gives the single-target guarantee. Thus every maximum-size failure avoids all subconfigurations of cost at most five supplying a pair.

If a target were occupied, reserving a pebble there would leave at least nine. For the other target $`r`$,

```math
\sum_{i=0}^{4}\bigl(2^{\mathrm{dist}(i,r)}-1\bigr)=8.
```

Some vertex therefore has a stack of at least $`2^{\mathrm{dist}(i,r)}`$, which supplies $`r`$ using at most four. Together with the reserved pebble this gives a forbidden pair. Hence $`p_0=p_2=0`$.

The four- and five-pebble patterns now force $`x\le1`$ and $`\min(y,z)=0`$ since $`x+y+z=W\ge10`$. For $`x=0`$ the entire configuration is a stack at $`3`$ or $`4`$. Their respective sufficient sizes are $`4a+2b`$ and $`2a+4b`$, both at most $`W`$, by sending disjoint packets along shortest paths. Thus $`x=1`$. When $`a>b`$, a stack of $`W-1`$ at $`4`$ already suffices because $`W-1-(2a+4b)=2(a-b)-1\ge1`$. This leaves exactly the placements in the theorem. $`\square`$

The two-positive-demand result assigns fixed locations and multiplicities. The known cycle result maximizing over **all** demand distributions of the same total gives a different quantity, equal to the rooted $`(a+b)`$-pebbling number. [Herscovici, Hester and Hurlbert, section 3.1](https://arxiv.org/html/0905.3949v2)

## The five-cycle with a pendant path

Label the five-cycle $`0,1,2,3,4`$ in cyclic order. Attach a path of $`h\ge1`$ edges at $`0`$, with other endpoint $`\ell`$. Require $`a\ge1`$ pebbles at $`\ell`$ and $`b\ge1`$ at $`2`$, simultaneously. All other demands are zero. Write $`e_v`$ for one pebble at $`v`$ and set

```math
L=2^h,\qquad P=4La+2b,\qquad Q=a+4Lb .
```

**Corollary.** The least total guaranteeing success from every initial configuration is $`1+\max(P,Q)`$. All failures of greatest total size are given by the following table.

| Condition | Maximum failing configurations |
|---|---|
| $`P>Q`$ | $`(P-1)e_3+e_1`$ |
| $`P<Q`$ | $`(Q-1)e_\ell+e_3`$ and $`(Q-1)e_\ell+e_4`$ |
| $`P=Q`$ | All three configurations above |

The comparison is between $`(4L-1)a`$ and $`(4L-2)b`$. Equality occurs, for example, at $`a=4L-2`$ and $`b=4L-1`$.

**Proof.** Every pebble of a maximum failure lies on the cycle or at $`\ell`$. Write $`p=C(\ell)`$ and $`X=C|_{C_5}`$. Along the path, a deficit doubles at each edge toward the attachment, and a nonnegative surplus contributes its floor half. Thus a shortage $`p<a`$ gives a demand $`L(a-p)`$ at $`0`$. For $`p\ge a`$, the path instead supplies $`\lfloor(p-a)/L\rfloor`$ pebbles at $`0`$. In either case the reduced cycle problem is equivalent to the original one. [Bridge support theorem and exact bridge reduction](../README.md)

For positive demands $`m`$ at $`0`$ and $`b`$ at $`2`$, the maximum failing size on the bare cycle is

```math
F(m,b)=4\max(m,b)+2\min(m,b)=2m+2b+2\max(m,b).
```

When $`m>b`$, its unique maximum failure is $`(F(m,b)-1)e_3+e_1`$. The preceding five-cycle theorem gives its full equality cases.

Consequently the greatest failure size in the range $`0\le p<a`$ is $`F(La,b)`$, attained only at $`p=0`$. Indeed the largest size for each such $`p`$ is $`p+F(L(a-p),b)`$. Increasing $`p`$ by one within this range decreases $`F`$ by at least $`2L`$.

For $`p\ge a`$, write $`p=a+Lk+r`$ with $`0\le r<L`$. Let $`K=X+ke_0`$. The original configuration fails exactly when $`K`$ fails to place $`b`$ pebbles at $`2`$. Such a $`K`$ satisfies $`|K|\le4b`$ by the single-target formula $`\pi_b(C_5)=4b+1`$. Also $`K(0)\le4b-1`$, since $`4b`$ at $`0`$ suffices along $`0,1,2`$. [Herscovici, Hester and Hurlbert, Proposition 2.3](https://arxiv.org/html/0905.3949#S2.SS1)

Since $`k\le K(0)`$ and $`L>1`$,

```math
|C|=a+r+|K|+(L-1)k \le a+(L-1)+4b+(L-1)(4b-1)=Q .
```

Equality requires $`r=L-1`$, $`|K|=4b`$, and $`k=K(0)=4b-1`$. It gives $`p=Q-1`$ and $`X=e_j`$ for some $`j\in\{1,2,3,4\}`$. For $`j=1`$ or $`2`$, reserve $`4(b-1)`$ pebbles at $`0`$ to deliver $`b-1`$ pebbles to $`2`$. The remaining $`3e_0+e_j`$ reaches $`2`$, using $`0\to1\to2`$ when $`j=1`$.

For $`j=3`$ or $`4`$, $`3e_0+e_j`$ fails to reach $`2`$. With $`j=3`$, either first move leaves three singletons. With $`j=4`$, moving from $`0`$ to $`1`$ also leaves three singletons. A move from $`0`$ to $`4`$ leaves $`e_0+2e_4`$. A subsequent move to $`3`$ leaves two singletons, and a return to $`0`$ leaves just two pebbles at distance two from $`2`$.

To extend this check to $`b`$, trace the ancestors of $`b`$ final pebbles at $`2`$ in a purported solution from $`(4b-1)e_0+e_j`$. These ancestor sets are disjoint because a move consumes two pebbles and creates one. Each final pebble with all ancestors at $`0`$ costs at least four initial pebbles, since the total weight with vertex weights $`2^{-\mathrm{dist}(v,2)}`$ never increases. The single pebble at $`j`$ must therefore be an ancestor of one final pebble. The other $`b-1`$ use at least $`4(b-1)`$ pebbles from $`0`$, leaving at most three from $`0`$ to help the pebble at $`j`$. The one-pebble check rules this out. Hence exactly $`j=3,4`$ attain $`Q`$ in this range.

Finally, if $`b\ge La`$ then $`F(La,b)=4b+2La`$ and

```math
Q-F(La,b)=4(L-1)b-(2L-1)a\ge(4L^2-6L+1)a\gt 0 .
```

Thus the leaf-empty range can win or tie only with $`La>b`$, when $`F(La,b)=P`$ and the bare-cycle maximum failure is unique. If $`b\ge La`$ then $`P\le F(La,b)<Q`$. This proves the formula and all three equality cases.

As a finite check, direct enumeration of legal moves for $`(h,a,b)=(1,1,1),(1,1,2),(2,1,1)`$ tested all 379,050 configurations at the predicted maximum failing size and the next size. The respective maximum sizes were $`10,17,18`$, with exactly $`1,2,1`$ failures from the table and none at the next size.
