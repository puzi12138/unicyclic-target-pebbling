# Target pebbling on a unicyclic graph

[简体中文](README.zh-CN.md) · [Independent checks](appendices/checks.md) · [Two positive targets](appendices/examples.md) · [Large demands on a fixed graph](appendices/lattice-extrema.md)

Let $`G`$ be a finite connected simple graph with a unique cycle. A configuration $`C`$ and a demand $`D`$ assign nonnegative integers to its vertices. A move removes two pebbles from one vertex and places one on a neighbor. Write $`|C|=\sum_v C(v)`$. The target pebbling number $`\pi(G,D)`$ is the least nonnegative integer $`N`$ such that every configuration of size $`N`$ can reach a configuration at least $`D`$ at every vertex simultaneously. Solvability is preserved on adding pebbles, so the same guarantee holds for every size above $`N`$.

If $`D=0`$, then $`\pi(G,D)=0`$ and there are no failing configurations. Assume $`D\ne0`$ throughout the main result.

**Main theorem.** Delete the edges of the unique cycle to obtain trees $`T_1,\ldots,T_q`$ rooted at their respective cycle vertices $`r_1,\ldots,r_q`$. Each tree has a nonnegative integer $`w_i`$ computed from its demand. From $`w=(w_1,\ldots,w_q)`$, Section 4 constructs a finite set of upper bounds $`\mathcal H(w)`$ using only integer partitions into powers of two, vector addition, and coordinate comparisons. For $`k\ge0`$, Section 5 gives a tree recurrence for $`M_{r_i}(k)`$. Then

**(1)**

```math
\boxed{\displaystyle \pi(G,D)=1+\max_{h\in\mathcal H(w)} \sum_{i=1}^{q}M_{r_i}(h_i).}
```

Every maximum failing configuration is obtained by choosing a maximizing $`h`$ and independently taking a maximizing configuration in each rooted tree at its indicated bound $`h_i`$. Section 5 specifies every such choice by recursive equalities. Every off-cycle vertex of degree at least two is empty in every maximum failure. Section 6 proves this support restriction and uses it to determine all extremizers for a triangle with an attached path. To decide a *given* configuration, Section 3 gives a second method using $`O(|V(G)|+q^2)`$ arithmetic operations, with operand lengths polynomial in the binary input size.

Adauto, Bardenova, Bidav and Hurlbert determine the number for an arbitrary prescribed demand on a tree and prove a leaf-support theorem for maximum failures. Herscovici, Hester and Hurlbert prove that on a cycle the maximum of $`\pi(C_q,D)`$ over all targets of size $`t`$ equals the $`t`$-fold pebbling number. For strictly positive demands on a connected graph, the weighted cover pebbling theorem gives the maximum of the distance-weighted stacking costs. Formula (1) takes a single prescribed $`D`$, allows vanishing entries, and includes all its extremizers. [Target Pebbling in Trees](https://arxiv.org/abs/2504.10460), [t-Pebbling and Extensions, Theorem 3.5](https://arxiv.org/abs/0905.3949), [Conditions for Weighted Cover Pebbling of Graphs](https://arxiv.org/abs/math/0410410)

## 1. Integer balances

For adjacent vertices $`u,v`$, let $`m_{uv}`$ count moves from $`u`$ to $`v`$. A configuration solves its target if and only if there are nonnegative integer counts satisfying

**(2)**

```math
C(v)-D(v)+\sum_{u\sim v}m_{uv}-2\sum_{u\sim v}m_{vu}\ \ge0 \qquad(v\in V(G)).
```

A legal solution supplies the counts. Conversely, if their directed multigraph has a directed cycle, remove one copy of each arc of that cycle. Each affected vertex gains one unit of final surplus in (2). This also removes pairs of opposite moves when the cycle has length two. Repeat to obtain acyclic support. Process its vertices in topological order. All incoming pebbles have arrived when a vertex is processed, and (2) leaves at least its demand after paying for every prescribed outgoing move. This proves the equivalence and shows that solvability depends only on $`C-D`$. The integer move-count criterion also appears in Watson's Theorem 1. [The Complexity of Pebbling and Cover Pebbling](https://arxiv.org/abs/math/0503511)

For an oriented edge with signed multiplicity $`f`$, take $`f>0`$ in its stated direction. Its head receives a net contribution $`A(f)`$, and its tail pays a net cost $`B(f)`$, where

**(3)**

```math
A(f)=\min(f,2f),\qquad B(f)=\max(f,2f).
```

For example, $`f=-3`$ means that the head spends six pebbles and the tail receives three. Both functions are increasing. The largest integer $`f`$ for which $`B(f)\le z`$ is $`H(z)=\min(z,\lfloor z/2\rfloor)`$.

## 2. Exact compression of an attached tree

For a vertex $`v`$ of a rooted tree, write $`T_v`$ for its descendant subtree and let $`c`$ run over its children. Compute from the leaves upwards

**(4)**

```math
b_v=C(v)-D(v)+\sum_c\phi(b_c),\qquad \phi(z)= \begin{cases} 2z & z\lt 0,\\ \lfloor z/2\rfloor & z\ge0. \end{cases}
```

**Root supply and demand.** Grant $`z`$ additional pebbles to $`v`$ when $`z\ge0`$, and require $`-z`$ additional pebbles there when $`z<0`$. All demands of $`T_v`$, with this adjustment, can be met precisely when $`b_v+z\ge0`$.

At a leaf this is the defining inequality. For the induction, orient each child edge from $`c`$ to $`v`$ and write its signed multiplicity as $`f_c`$. The child subtree must absorb the cost $`B(f_c)`$ at its root. By the induction hypothesis this is possible exactly when $`f_c\le H(b_c)`$. The greatest contribution to $`v`$ is therefore $`A(H(b_c))=\phi(b_c)`$. Different child subtrees share no edges, and choosing these maximal contributions simultaneously gives exactly the inequality $`b_v+z\ge0`$. The resulting counts are executable by (2). This proves (4) for every integer adjustment.

Apply the same argument while fixing all signed moves on the cycle. At each $`r_i`$ the attached subtree contributes exactly the balance $`b_{r_i}`$ to its remaining vertex inequality. Thus the full placement is feasible precisely when the signed balances $`s_i=b_{r_i}`$ are feasible on the bare cycle.

For the maximum problem, express this signed balance as the difference of a nonnegative supply and a fixed demand. Put

**(5)**

```math
w_v=D(v)+2\sum_c w_c =\sum_{u\in T_v}2^{\mathrm{dist}(u,v)}D(u), \qquad y_v=b_v+w_v.
```

The empty subtree has $`b_v=-w_v`$. Monotonicity in $`C`$ gives $`y_v\ge0`$, and adding a pebble at $`v`$ increases $`y_v`$ by one. In particular, every nonnegative integer is attainable as $`y_v`$ by stacking that many at $`v`$ with its descendants empty. At a cycle vertex abbreviate $`w_i=w_{r_i}`$ and $`y_i=y_{r_i}`$. The compressed problem is ordinary pebbling on $`C_q`$ with configuration $`y`$ and target $`w`$. Indeed $`y_i-w_i=b_{r_i}`$, and (2) uses only this difference.

## 3. A quadratic arithmetic test for a given configuration

Label the cycle clockwise and take indices modulo $`q`$. Let $`f_i`$ be the signed clockwise move count from $`r_i`$ to $`r_{i+1}`$, with $`f_0=f_q`$. By (2) and (3), feasibility is equivalent to

**(6)**

```math
s_i+A(f_{i-1})-B(f_i)\ge0\qquad(1\le i\le q).
```

Set $`S=\sum_i s_i`$, $`T_i(x)=H(s_i+A(x))`$, and $`F=T_q\circ\cdots\circ T_1`$. Then the cycle is feasible if and only if $`S\ge0`$ and

**(7)**

```math
\max_{x\in[-S,S]\cap\mathbb Z}\big(F(x)-x\big)\ge0.
```

To see this, (6) is $`f_i\le T_i(f_{i-1})`$, and all $`T_i`$ are nondecreasing. Fix $`f_q=x`$ and compute $`Y_0(x)=x`$, $`Y_i(x)=T_i(Y_{i-1}(x))`$. These are successive maximal allowable flows. Necessity gives $`x\le Y_q(x)`$. Conversely, take $`f_i=Y_i(x)`$ for $`i<q`$ and retain $`f_q=x`$. The last inequality in (6) holds because $`x\le Y_q(x)`$, and the first vertex has used $`x`$ as its input from the beginning. Summing (6) gives $`S-\sum_i |f_i|\ge0`$, which bounds the search interval. If the returned nonzero moves all point the same way, subtract their common minimum multiplicity in that direction. This leaves an acyclic witness.

The maximum in (7) needs only $`O(q^2)`$ arithmetic operations even if $`S`$ has many digits. Define

```math
J(u)=\max(u,\lceil u/2\rceil),\qquad Q_i(t)=J(B(t)-s_i).
```

The inequality $`T_i(x)\ge t`$ is equivalent to $`s_i+A(x)\ge B(t)`$, hence to $`x\ge Q_i(t)`$. It follows that $`Y_i(x)\ge0`$ exactly for $`x\ge c_i`$, where $`c_0=0`$ and $`c_i=(Q_1\circ\cdots\circ Q_i)(0)`$. Split $`[-S,S]\cap\mathbb Z`$ at these integers, putting each cut point in the interval on its right. On each resulting interval the sign class of every $`Y_i`$ is fixed, with zero in the nonnegative class.

For an input $`u`$ and output $`v=T_i(u)`$, the local rule on an interval is

```math
\begin{array}{c|cc} & v\lt 0 & v\ge0\\ \hline u\lt 0 & 2u+s_i & u+\lfloor s_i/2\rfloor\\ u\ge0 & u+s_i & \lfloor(u+s_i)/2\rfloor . \end{array}
```

Every composition of these rules has the form

**(8)**

```math
Y_i(x)=2^a\left\lfloor\frac{x+c}{2^b}\right\rfloor+d, \qquad a,b\ge0,\quad c,d\in\mathbb Z.
```

Initially $`a=b=c=d=0`$. Adding a constant changes $`d`$. Doubling and adding $`s`$ increments $`a`$ and changes $`d`$ to $`2d+s`$. Taking the floor after adding $`s`$ and halving decrements $`a`$ and replaces $`d`$ by $`\lfloor(d+s)/2\rfloor`$ if $`a>0`$. If $`a=0`$, the identity for nested integer floors instead replaces $`c`$ by $`c+2^b(d+s)`$, increments $`b`$, and sets $`d=0`$. This proves (8).

On a cell $`[L,U]`$, use (8) for $`F=Y_q`$. Between consecutive jump points $`x\equiv-c\pmod{2^b}`$, $`F(x)-x`$ decreases by one per step. Its values at successive jump points differ by $`2^a-2^b`$. It suffices to check $`L`$ and the first and last jump points in the interval, when present. All thresholds together take $`O(q^2)`$ operations. There are $`O(q)`$ cells and each normal form takes $`O(q)`$ operations. Prefix thresholds and offsets involve powers of two with exponents bounded by $`O(q)`$, acting on the input balances and the rounding units. Their bit lengths are $`O(q+\log(2+\sum_i|s_i|))`$. The tree pass in (4) uses $`O(|V(G)|)`$ operations with bit lengths $`O(|V(G)|+\log(2+|C|+|D|))`$. A reference implementation returns the signed move counts. [Python implementation](code/cycle_transfer.py)

**All cycle edges can be essential.** On $`C_4`$ in cyclic order, take $`C=(4,1,0,1)`$ and $`D=(0,0,2,0)`$. Send one pebble from the first vertex to each neighbor, then send one from each neighbor to the third vertex. Deleting an edge at the first vertex leaves one neighbor of the target as a leaf with only one pebble. The other can gather at most three before sending to the target. Deleting an edge at the target leaves it only one neighbor, which can also gather at most three. These bounds follow by carrying pairs towards the target on the resulting path. Each of the four edge deletions therefore destroys feasibility.

## 4. All failing supplies on the bare cycle

For each target vertex $`r_i`$, delete one of its two incident cycle edges. The remaining graph is a path with $`r_i`$ as an endpoint. Denote the two possible paths by $`P_i^+`$ and $`P_i^-`$, and the distance from $`r_j`$ to $`r_i`$ in each by $`\ell_{ij}^{+}`$ and $`\ell_{ij}^{-}`$. Define two finite sets of vectors by the dyadic Kraft equalities

**(9)**

```math
\mathcal E_i^\varepsilon= \left\{g\in\mathbb Z_{\ge0}^q\ \middle|\ \sum_{j=1}^q 2^{-\ell_{ij}^\varepsilon}g_j=1\right\}, \qquad \varepsilon\in\{+,-\},\qquad \mathcal E_i=\mathcal E_i^+\cup\mathcal E_i^-.
```

Multiplying through by $`2^{q-1}`$ makes (9) an ordinary integer partition equation with one coordinate for each path distance.

**One target pebble.** A supply $`y`$ can place one pebble at $`r_i`$ exactly when $`g\le y`$ coordinatewise for some $`g\in\mathcal E_i`$. If $`r_i`$ starts occupied, take the unit vector at $`i`$. Otherwise, stop a solution at its first arrival there. Before that arrival no move touches $`r_i`$, and the last move uses only one of its incident edges. Thus the solution lies in one of the two paths. On a path rooted at an endpoint, the weight $`W(y)=\sum_j2^{-\ell_{ij}}y_j`$ never increases under a move. Carrying all pairs towards the endpoint leaves at most one pebble at each positive distance, of total weight at most $`\sum_{d=1}^{q-1}2^{-d}<1`$. These carries preserve $`W`$, so $`W\ge1`$ suffices. To extract an equality vector, choose a coordinatewise minimal subvector $`g\le y`$ of weight at least one. At the greatest occupied distance $`d`$, the smallest occupied weight $`2^{-d}`$ divides both $`W(g)`$ and $`1`$ in integer multiples. If $`W(g)>1`$, a pebble at distance $`d`$ could be removed. Thus $`W(g)=1`$, as asserted.

**Simultaneous demands.** Let $`\mathcal G(w)`$ be the set of all sums obtained by selecting $`w_i`$ vectors from $`\mathcal E_i`$ for each $`i`$, allowing repetitions. A zero $`w_i`$ contributes the zero vector. This is a finite Minkowski sum. Then

**(10)**

```math
y\text{ solves }w\quad\Longleftrightarrow\quad g\le y\text{ for some }g\in\mathcal G(w).
```

For sufficiency, allocate pairwise disjoint groups of initial pebbles of the indicated sizes and run each group's one-target solution using just its own pebbles. For necessity, label all initial pebbles in a successful sequence and give each new pebble the two pebbles consumed in its creation as parents. Select exactly $`w_i`$ surviving terminal pebbles at $`r_i`$. Their initial ancestors form disjoint groups, since a pebble is consumed at most once. Within each group, its ancestral moves alone give a legal solution for that one target pebble. Apply (9) to each group and sum the resulting subvectors. The paths chosen by different groups may use different deleted edges.

Since $`D\ne0`$ and the rooted trees partition the vertices, (5) makes $`w\ne0`$. For every $`g\in\mathcal G(w)`$, select one index $`\alpha(g)`$ such that $`g_{\alpha(g)}>0`$. Define the bounds associated with this selection by

**(11)**

```math
h_j(\alpha)=\min_{\{g\mid\alpha(g)=j\}}(g_j-1), \qquad \mathcal H(w)=\{h(\alpha)\mid\alpha\text{ is such a selection}\}.
```

All minima in (11) are nonempty. For each $`j`$, $`\mathcal G(w)`$ contains the pure stack $`p_je_j`$, where $`e_j`$ is the $`j`$-th coordinate unit vector and

```math
p_j=\sum_i w_i\,2^{\mathrm{dist}_{C_q}(r_i,r_j)}.
```

Indeed, for each copy demanded at $`r_i`$, choose a path containing a shortest arc from $`r_j`$ to $`r_i`$. The vector with exactly $`2^{\mathrm{dist}_{C_q}(r_i,r_j)}`$ pebbles at $`r_j`$ and zero elsewhere satisfies (9). Since $`w\ne0`$, $`p_j>0`$ and this generator forces $`\alpha(p_je_j)=j`$. In particular $`0\le h_j(\alpha)\le p_j-1`$.

Equation (10) now gives all failures as a union of finite integer boxes,

**(12)**

```math
y\text{ fails }w\quad\Longleftrightarrow\quad y\le h\text{ for some }h\in\mathcal H(w).
```

If $`y`$ fails, for each $`g`$ choose a coordinate where $`y_j<g_j`$. This gives (11). In the other direction, if $`y\le h(\alpha)`$, each $`g`$ exceeds $`y`$ at its selected coordinate. Repeated boxes and boxes contained in others may be removed.

## 5. Lifting each box to all maximum failures

For each rooted descendant tree $`T_v`$, define

**(13)**

```math
M_v(k)=\max\left\{\sum_{u\in T_v}C(u)\ \middle|\ C\in\mathbb Z_{\ge0}^{T_v},\ y_v(C)\le k\right\}, \qquad k\in\mathbb Z_{\ge0}.
```

Equations (4) and (5) give

**(14)**

```math
y_v=C(v)+\sum_c \psi_c(y_c),\qquad \psi_c(a)= \begin{cases} 2a & 0\le a\lt w_c,\\ 2w_c+\lfloor(a-w_c)/2\rfloor & a\ge w_c . \end{cases}
```

The largest $`a\ge0`$ with $`\psi_c(a)\le t`$ is

**(15)**

```math
I_c(t)= \begin{cases} \lfloor t/2\rfloor & 0\le t\lt 2w_c,\\ 2t-3w_c+1 & t\ge2w_c . \end{cases}
```

In particular $`I_c(0)=1`$ when $`w_c=0`$, accounting for one pebble at a child that can send none across its parent edge.

At a leaf $`M_v(k)=k`$. At any other vertex the complete recurrence is

**(16)**

```math
\boxed{\displaystyle M_v(k)= \max_{\substack{t_c\in\mathbb Z_{\ge0}\\\sum_c t_c\le k}} \left(k-\sum_c t_c+\sum_c M_c(I_c(t_c))\right).}
```

Given any tuple $`t_c`$ in (16), put $`k-\sum_c t_c`$ pebbles at $`v`$. In each $`T_c`$ choose any configuration attaining $`M_c(I_c(t_c))`$. Formula (15) bounds its contribution to (14) by $`t_c`$, so this placement has $`y_v\le k`$ and attains the indicated mass. Conversely, from any admissible placement take $`t_c=\psi_c(y_c)`$. Its root pile is at most $`k-\sum_c t_c`$, and its child masses are bounded by the corresponding terms in (16). This proves (16) and finiteness by induction.

The same proof describes all equality cases. For every maximizing tuple in (16), place exactly $`k-\sum_c t_c`$ at $`v`$ and choose independently any maximizing child configuration for $`I_c(t_c)`$. At a leaf place exactly its bound. Every maximum in (13) is obtained this way, since using its actual $`t_c`$ forces equality in each bound on the root pile and the child masses. Moreover every maximizing placement attains $`y_v=k`$, since otherwise one more pebble at $`v`$ would still satisfy the bound.

To prove (1), any choice of $`h`$ in (12) lets the different attached trees vary independently. Its greatest total mass is exactly $`\sum_i M_{r_i}(h_i)`$, with precisely the product of the local equality cases. Conversely every failing configuration lies in at least one such box. The largest mass over the boxes is therefore the largest failing size, and the product constructions for boxes attaining that maximum give all configurations of that size. The zero configuration fails for $`D\ne0`$, so this maximum exists. Adding one to it gives the guaranteed threshold.

The constructions (9), (11) and (16) are finite for every input. Their lists can grow substantially with the cycle length or with the numerical demands. The accompanying program finds the required winning box corners using (7). From a successful corner it extracts a coordinatewise minimal successful vector and removes that vector's upper set from the search. It then uses the maximizing splits in (16) to generate all maximum failures. [Threshold and extremizers implementation](code/unicyclic_extrema.py)

## 6. Support of a maximum failure

**Theorem.** If $`v`$ is off the cycle and $`\deg(v)\ge2`$, then every maximum failing configuration has $`C(v)=0`$. In particular, all its pebbles lie on cycle vertices or leaves.

**Proof.** Each edge incident with $`v`$ is a bridge. On deleting $`v`$, its different neighbors $`u`$ lie in distinct components $`H_u`$, each attached to $`v`$ through the single edge $`vu`$. One $`H_u`$ may itself contain the cycle, so we define its external balance directly from (2). Among nonnegative integer internal move counts on $`H_u`$ satisfying (2) at every vertex except $`u`$, let $`z_u`$ be the greatest residual at $`u`$, including the subtraction of $`D(u)`$.

Such counts exist. Temporarily give enough pebbles to $`u`$ to distribute the demand along a spanning tree of $`H_u`$, and then evaluate the residual for the original supply at $`u`$. The residual there is bounded above by $`\sum_{x\in H_u}(C(x)-D(x))`$, since the other residuals are nonnegative and each move decreases their total by one. Thus $`z_u`$ is a finite attained integer. Adding a pebble at $`u`$ increases $`z_u`$ by exactly one, since every candidate's residual increases by one and the other inequalities stay fixed.

Orient each bridge towards $`v`$. As in (4), the greatest contribution from $`H_u`$ to $`v`$ is $`\phi(z_u)`$. In detail, signed multiplicity $`f`$ is allowed precisely when $`B(f)\le z_u`$, and the maximum of $`A(f)`$ is $`A(H(z_u))`$. Consequently the configuration solves $`D`$ precisely when

**(17)**

```math
L=C(v)-D(v)+\sum_{u\sim v}\phi(z_u)\ge0.
```

If $`C`$ is a maximum failure, then $`L=-1`$, since adding one pebble at $`v`$ raises $`L`$ by one and must solve. Suppose $`p=C(v)>0`$. If some $`z_u\ge0`$, remove one initial pebble from $`v`$ and add two at $`u`$. This increases the total size by one and leaves $`L`$ unchanged, since $`\phi(z_u+2)=\phi(z_u)+1`$. It would give a larger failure.

It remains to consider $`z_u<0`$ for every neighbor. Choose $`u`$ with $`m=-z_u=\min_{u'\sim v}(-z_{u'})`$. Then $`m\ge1`$. Equation (17) gives

```math
p=D(v)+2\sum_{u'\sim v}(-z_{u'})-1\ge4m-1\ge3m .
```

Replace all $`p`$ pebbles at $`v`$ by $`p+1`$ at $`u`$. The new component balance at $`u`$ is $`p+1-m\ge0`$, so the change in $`L`$ is

```math
-p+\left\lfloor\frac{p+1-m}{2}\right\rfloor+2m =\left\lfloor\frac{1-(p-3m)}{2}\right\rfloor\le0 .
```

This gives a larger failure as well. Both contradictions prove $`C(v)=0`$.

### A triangle with an attached path

Let $`r,a,b`$ form a triangle and attach a path of $`h\ge1`$ edges at $`r`$, ending at $`z`$. Prescribe $`D(z)=t\ge1`$ with all other demands zero. Then

```math
\boxed{\pi(G,t e_z)=2^{h+1}t+1.}
```

The maximum failures are exactly the configurations supported on $`a,b`$ with both piles odd and $`C(a)+C(b)=2^{h+1}t`$.

Indeed, by the support theorem any maximum failure has zero pebbles at the internal vertices of the attached path. Write $`p=C(r)`$, $`A_0=C(a)`$, $`B_0=C(b)`$ and $`l=C(z)`$. Failure requires $`l<t`$. Equation (4) gives the number needed at $`r`$ for the path as $`2^h(t-l)`$. The greatest total available at $`r`$ from the triangle is

```math
P=p+\lfloor A_0/2\rfloor+\lfloor B_0/2\rfloor .
```

Moves directly from $`a,b`$ towards $`r`$ attain this number. No triangle move increases the expression, including a move across $`ab`$, which reduces the floor at its sending vertex by one and increases the other floor by at most one. Thus failure gives $`P\le2^h(t-l)-1`$, whence

```math
|C|=2P+l-p+(A_0\bmod2)+(B_0\bmod2) \le2^{h+1}(t-l)+l-p\le2^{h+1}t .
```

Equality forces $`l=p=0`$ and both $`A_0,B_0`$ odd. Conversely any such pair with the stated sum gives $`P=2^ht-1`$, so it fails and attains the bound. There are $`2^ht`$ such configurations when the two triangle vertices are labeled.

## 7. A distance formula for repeated demands on a fixed graph

There is also a scalar formula with a finite table depending only on $`G`$. There are a computable positive integer $`H_G`$ and nonnegative integers $`\kappa_{u,d}`$, indexed by $`u\in V(G)`$ and $`d\in\{0,\ldots,H_G\}^{V(G)}`$, such that for every nonzero demand $`D`$

**(18)**

```math
\boxed{\displaystyle \pi(G,D)=\max_{u\in V(G)} \left(\sum_{v\in V(G)}2^{\mathrm{dist}_G(u,v)}D(v) +\kappa_{u,D\wedge H_G}\right),} \qquad(D\wedge H_G)(v)=\min(D(v),H_G).
```

The supplement proves (18) for every fixed connected graph. It constructs an extremal configuration with a graph-dependent bound on all piles except a single distinguished pile. Marking the initial pebbles outside that pile bounds the number of terminal pebbles that can have a marked ancestor. Each remaining demand unit comes entirely from the distinguished pile and has its ordinary distance cost. The finite corrections in (18) result from computing the savings from the marked pebbles at bounded demands. The supplement also gives an explicit description of all equality cases and, for unicyclic graphs, a bound on the other piles depending only on cycle length and maximum attached-tree height. After the graph-dependent preprocessing, (18) takes polynomial time in the binary length of $`D`$. Preprocessing and the search in (1) can both grow substantially as the graph varies. [Distance formula and complete proof](appendices/lattice-extrema.md)

## 8. A pentagon with two demanded vertices

Label a pentagon $`0,1,2,3,4`$ in cyclic order. Attach a path of $`h\ge1`$ edges at $`0`$, ending at the leaf $`z`$, and demand $`a\ge1`$ pebbles at $`z`$ and $`b\ge1`$ at $`2`$. Put $`L=2^h`$ and

```math
P=4La+2b,\qquad Q=a+4Lb.
```

The exact value is $`\pi(G,D)=1+\max(P,Q)`$. All unspecified piles in the following configurations are empty.

| Comparison | All maximum failing configurations |
|---|---|
| $`P>Q`$ | One pebble at $`1`$ and $`P-1`$ at $`3`$ |
| $`P<Q`$ | $`Q-1`$ at the leaf $`z`$ and one at either $`3`$ or $`4`$ |
| $`P=Q`$ | All three placements above |

Equality occurs, for example, when $`a=4L-2`$ and $`b=4L-1`$. [Proof for the two-target family](appendices/examples.md)
