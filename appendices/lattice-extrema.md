# Maximum failing configurations on a fixed graph

[中文版](lattice-extrema.zh-CN.md) · [Unicyclic main theorem](../README.md)

Let $`G=(V,E)`$ be a finite connected simple graph with $`n\ge 1`$ vertices. Given a configuration $`C`$ and a demand $`D`$ in $`\mathbb Z_{\ge 0}^{V}`$, a move removes two pebbles at one vertex and puts one at a neighbor. Write $`\pi(G,D)`$ for the least size guaranteeing that every initial configuration can reach a configuration at least $`D`$ coordinatewise.

**Theorem.** From $`G`$ alone one can compute an integer $`M\ge 1`$ and a finite list of positive integer weight vectors and integer thresholds for each class modulo $`M`$. These lists give $`\pi(G,D)`$ by the maximum in (8), and give all maximum failing configurations by (9). For every nonzero $`D`$, at least one maximum failing configuration has at most one pile of size $`M`$ or greater. Formula (17) expresses the number through the cost of supplying the demand from one vertex and a correction determined by finitely many small demands. With $`G`$ fixed, the value and the description (9) take polynomial time in the binary length of $`D`$. For $`D=0`$, the answer is 0 and there is no failure.

For a unicyclic graph whose cycle has length $`g`$ and whose attached trees have height at most $`h`$, Section 5 gives the pile bound $`M_g2^h`$. The integer $`M_g`$ is computed on the bare cycle and is independent of the number of branches.

## 1. Integer balances and their real cone

For $`v\in V`$, let $`e_v`$ be the coordinate unit vector. Form the list of columns

```math
A=\{e_v\mid v\in V\}\ \cup\ \{2e_u-e_v\mid uv\in E,\ \text{both orders }(u,v)\}.
```

Let $`S`$ be their nonnegative integer span and $`K`$ their nonnegative real span. The integer move-count criterion for cover solvability gives

**(1)**

```math
C\text{ can meet }D \quad\Longleftrightarrow\quad C-D\in S .
```

For completeness, a successful sequence represents $`C-D`$ by its terminal surplus and the columns of the moves. Conversely, read the move coefficients in a representation of $`C-D`$ as a directed multigraph. Removing one copy of every arc of a directed cycle increases the surplus by one at each vertex of that cycle. Repeat until the remaining arcs form an acyclic digraph. Process its vertices in topological order. At each vertex all incoming pebbles have arrived, and the balance identity leaves at least $`D(v)`$ after its prescribed outgoing moves. The moves are therefore executable. This criterion also appears in Watson's Theorem 1. [The Complexity of Pebbling and Cover Pebbling](https://arxiv.org/abs/math/0503511)

The cone $`K`$ is full dimensional because the unit vectors are columns. It is pointed because the sum of the coordinates of every column is 1. Let $`\Lambda`$ be its primitive inward facet normals, so $`z\in K`$ exactly when $`\lambda\cdot z\ge 0`$ for all $`\lambda\in\Lambda`$. Every $`\lambda\in\Lambda`$ is strictly positive. Indeed, the dual inequalities are $`\lambda_v\ge 0`$ and $`\lambda_v\le 2\lambda_u`$ on both orders of every edge. A zero coordinate in the connected graph forces every coordinate to vanish.

Here is an explicit way to enumerate $`\Lambda`$. Take the vertex labelings $`h:V\to\{0,\ldots,n-1\}`$ with $`\min h=0`$, with adjacent values differing by at most one, and with the edges where they differ by one forming a connected spanning subgraph. The vectors $`(2^{h(v)})_{v\in V}`$ are exactly $`\Lambda`$. To see this, take a nonzero vector in the dual cone and mark an edge if one endpoint has twice the value of the other. If the marked edges disconnect the vertices, multiply all entries of one marked component by $`1+\varepsilon`$ and $`1-\varepsilon`$, respectively, for small positive $`\varepsilon`$. Both perturbations satisfy the inequalities, and their average lies off an extreme ray. If the marked edges connect the graph, their equalities force all coordinates to be proportional along a spanning tree. In any decomposition into two dual vectors each summand satisfies those equalities, so the ray is extreme. Normalizing its smallest entry to 1 gives the stated powers of two. The case $`n=1`$ gives the single normal $`1`$.

## 2. A finite description of the integer points

Set $`m=2^{\mathrm{diam}(G)}`$. Then

**(2)**

```math
m(K\cap\mathbb Z^V)\ \subseteq\ S .
```

To prove (2), fix an integral $`x\in K`$, a vertex $`w`$, and a facet normal $`\lambda`$ attaining $`t=\min_{\nu\in\Lambda}(\nu\cdot x)/\nu_w`$. The vector $`y=x-t e_w`$ lies in $`K`$ and satisfies $`\lambda\cdot y=0`$. In a nonnegative real expansion of $`y`$, each contributing column has zero scalar product with $`\lambda`$. These columns are exactly the moves $`u\to v`$ with $`\lambda_v=2\lambda_u`$.

Multiply coordinate $`v`$ by $`\lambda_v`$. Every such move column becomes $`\lambda_v(e_u-e_v)`$. The vector with entries $`d_v=\lambda_v y_v`$ is integral, including at $`w`$, where $`d_w=\lambda_w x_w-\lambda\cdot x`$. Thus a nonnegative real flow on the tight arcs has integral divergences $`d_v`$, with outgoing flow counted positively. It can be replaced by a nonnegative integer flow $`J_{uv}`$. Indeed, as long as its support has an undirected cycle, adjust around that cycle by a signed circulation until a positive edge becomes zero. One of the two directions always reduces a positive edge, and the adjustment preserves every divergence. On the resulting forest an incident flow at a leaf is integral, so successive leaf deletions prove that every flow is integral.

Each $`\lambda_v`$ is a power of two dividing $`m`$. Its normalized height differs from a vertex of height zero by at most their graph distance. Reversing the coordinate scaling gives $`my=\sum_{u\to v}(m/\lambda_v)J_{uv}(2e_u-e_v)\in S`$. Also $`mt=(m/\lambda_w)(\lambda\cdot x)`$ is a nonnegative integer. Adding $`mt e_w`$ proves (2).

An alternative choice of $`m`$ is the least common multiple of the absolute nonzero $`n`$-column determinants of $`A`$. Every point of $`K`$ has a nonnegative expansion on independent columns, obtained by reducing its support along linear dependencies. Extend these columns to a basis by assigning coefficient zero to the extra columns. For an integral point Cramer's rule clears the denominators upon multiplication by this alternative $`m`$.

Form the finite set

```math
B=\left\{\sum_{a\in A} j_a a\ \middle|\ j_a\in\{0,\ldots,m-1\}\right\}.
```

For any integer $`z`$, let $`B(z)=\{b\in B:b\equiv z\pmod m\}`$, with coordinatewise congruence. This set always contains the vector of least nonnegative coordinate residues of $`z`$, by using just the unit columns. We have

**(3)**

```math
z\in S \quad\Longleftrightarrow\quad \text{there exists } b\in B(z) \text{ with } z-b\in K .
```

For the forward direction, reduce each coefficient in an $`S`$-representation modulo $`m`$. For the reverse direction, $`(z-b)/m`$ is an integral point of $`K`$. Equation (2) puts $`z-b`$ in $`S`$, and $`b\in S`$.

Choose $`M`$ to be any positive multiple of $`m`$ strictly greater than

**(4)**

```math
H=(m-1)\max_{\lambda\in\Lambda}\sum_{v\in V} (\deg(v)+1)\lambda_v .
```

For every $`b\in B`$ and $`\lambda\in\Lambda`$, $`0\le \lambda\cdot b\le H`$. Each $`\lambda\cdot a`$ is nonnegative, and the sum of all columns of $`A`$ is $`\sum_v(\deg(v)+1)e_v`$.

The maximum in (4) can be read directly from graph distances. If $`\lambda_u=1`$ then $`\lambda_v\le 2^{\mathrm{dist}(u,v)}`$ for every $`v`$. Conversely the vector of these distance weights is a facet normal, since the edges of a shortest-path tree are tight. Consequently $`H=(m-1)\max_u\sum_v(\deg(v)+1)2^{\mathrm{dist}(u,v)}`$. Taking $`M=m(1+\lfloor H/m\rfloor)`$ gives the elementary bound $`M\le m[1+(m-1)(n+2|E|)]`$.

## 3. A positive weighted inequality for every failure

For each residue vector $`R\in\{0,\ldots,M-1\}^{V}`$, define

```math
c_\lambda=\text{the least nonnegative residue of } \lambda\cdot R \pmod M,\qquad J_b=\{\lambda\in\Lambda:c_\lambda\lt \lambda\cdot b\} \quad (b\in B(R)).
```

The following two steps construct a finite list $`{\cal W}_R`$ of pairs $`(a,\beta)`$ with $`a`$ a positive integer vector.

1. Include $`(\lambda,-1)`$ for every $`\lambda\in\Lambda`$.
2. For each inclusion-minimal set $`L\subseteq\Lambda`$ meeting every $`J_b`$, include

```math
\left(\sum_{\lambda\in L}\lambda,\ \sum_{\lambda\in L}c_\lambda\right).
```

If any $`J_b`$ is empty, step 2 contributes no pair. Since $`B(R)`$ is nonempty, every set contributing in step 2 is nonempty, so its vector $`a`$ is strictly positive.

**Lemma.** For $`z\in\mathbb Z^V`$ with $`z\equiv R\pmod M`$,

**(5)**

```math
z\notin S \quad\Longleftrightarrow\quad a\cdot z\le \beta\ \text{ for some }(a,\beta)\in{\cal W}_R.
```

**Proof.** If $`z\notin K`$, at least one integral facet value is at most $`-1`$. Suppose $`z\in K`$ and write $`\lambda\cdot z=c_\lambda+Mt_\lambda`$ with $`t_\lambda\ge 0`$ integral. Equation (4) gives $`\lambda\cdot b<M`$ for every $`b\in B(R)`$. Thus $`z-b\in K`$ precisely when $`t_\lambda\ge 1`$ for each $`\lambda\in J_b`$. By (3), failure means that the set of $`\lambda`$ with $`t_\lambda=0`$ meets every $`J_b`$. It then contains a minimal set $`L`$ with the same property. For any such $`L`$, all of its $`t_\lambda`$ vanish exactly when

```math
\left(\sum_{\lambda\in L}\lambda\right)\cdot z \le \sum_{\lambda\in L}c_\lambda ,
```

because each $`t_\lambda`$ is nonnegative. This proves both directions inside $`K`$, while the pairs from step 1 cover all points outside $`K`$. $`\square`$

## 4. Maximization and reconstruction

For $`D\ne 0`$, enumerate configuration residues $`r\in\{0,\ldots,M-1\}^{V}`$. Take $`R`$ to be the least nonnegative coordinate residues of $`r-D`$ modulo $`M`$. For each $`(a,\beta)\in{\cal W}_R`$, put

**(6)**

```math
\mu=\min_{v\in V}a_v,\qquad q=\left\lfloor\frac{a\cdot(D-r)+\beta}{M}\right\rfloor .
```

Retain just the choices with $`q\ge 0`$. Write

**(7)**

```math
k_*=\left\lfloor\frac{q}{\mu}\right\rfloor,\qquad N(r,a,\beta)=|r|+M k_*,\qquad |r|=\sum_{v\in V}r_v .
```

Then

**(8)**

```math
\boxed{\ \pi(G,D)=1+\max_{r,(a,\beta)} N(r,a,\beta)\ } ,
```

where the maximum is over the retained choices. For each choice attaining it, the configurations it contributes are precisely

**(9)**

```math
\boxed{\quad C=r+Mk,\qquad k\in\mathbb Z_{\ge 0}^V,\qquad \sum_v k_v=k_*,\qquad \sum_v(a_v-\mu)k_v\le q-\mu k_*.\quad}
```

Their union is the full set of maximum failing configurations.

**Proof.** Every configuration has a unique expansion $`C=r+Mk`$. For the chosen residue of $`C-D`$, (1) and (5) say that the configuration fails precisely when some listed pair satisfies $`a\cdot k\le q`$. With fixed $`r,a,\beta`$, this bound permits at most $`k_*`$ whole blocks, since all $`a_v\ge\mu>0`$. Putting $`k_*`$ blocks at a vertex with weight $`\mu`$ attains that number. At this size, subtracting $`\mu k_*`$ from the inequality gives exactly (9). For nonzero $`D`$ the zero configuration fails, so some choice is retained. Each $`N`$ is finite, and solvability is preserved on adding pebbles. This proves (8) and the equality characterization. $`\square`$

Concentrating the whole blocks at a minimum-weight vertex leaves every other pile smaller than $`M`$. More generally, for every configuration in (9) the total number of blocks on vertices with $`a_v>\mu`$ is at most $`q-\mu k_*<\mu`$. The formula allows arbitrarily many blocks to be shared among tied vertices of minimum weight.

All lists, moduli and dimensions in (4)–(9) depend only on $`G`$. For a fixed graph, evaluation uses a bounded number of integer additions, multiplications by constants, divisions by positive constants, reductions modulo constants and comparisons. The operand lengths grow linearly in the binary input length. This gives the asserted fixed-graph complexity for the value and the description of all maxima. The graph-dependent lists can be very large, and enumerating the individual configurations represented by (9) can take additional time proportional to their number.

## 5. A pile bound depending only on cycle length and tree height

Let $`G`$ be unicyclic with cycle $`C_g`$, in cyclic order $`1,\ldots,g`$. Removing its cycle edges gives the trees $`T_i`$, rooted at $`i`$ and including $`i`$. Let $`h`$ be their maximum height, measured in edges. Apply Sections 1–3 to $`C_g`$ alone, obtaining its semigroup $`S_g`$, period $`M_g`$ and lists $`{\cal W}_R`$.

The cycle facet normals in Section 1 have a direct description. Write $`\delta_i=h_{i+1}-h_i`$ for successive differences of a normalized height labeling of the cycle, with indices modulo $`g`$. Its tight edges have $`|\delta_i|=1`$, and a connected spanning subgraph of a cycle omits at most one edge. Since $`\sum_i\delta_i=0`$, the number of $`+1`$ differences equals the number of $`-1`$ differences. Thus when $`g`$ is even, every difference is nonzero and exactly $`g/2`$ equal $`+1`$. When $`g`$ is odd, there is one zero and exactly $`(g-1)/2`$ differences of each sign. Each such cyclic sequence gives one normal, by taking partial sums and shifting the minimum height to zero. For the labeled cycle, the two counts are $`\binom{g}{g/2}`$ and $`g\binom{g-1}{(g-1)/2}`$, respectively.

For the entire unicyclic graph, every tree edge is a bridge and must be tight in a connected spanning set of tight edges. Each of its $`n-g`$ bridges independently takes a height difference $`+1`$ or $`-1`$. Shifting the heights to minimum zero gives all graph facet normals, so their count is $`2^{n-g}`$ times the corresponding cycle count.

For the bare cycle write $`m_g=2^{\lfloor g/2\rfloor}`$. If a normalized cycle height has value zero at $`u`$, its associated normal is coordinatewise at most $`2^{\mathrm{dist}(u,v)}`$. The distance labeling itself has a connected spanning set of tight edges. Hence the maximum of $`\sum_v\lambda_v`$ is $`\Sigma_g=3m_g-3`$ for even $`g`$ and $`\Sigma_g=4m_g-3`$ for odd $`g`$. Since every degree on the cycle is two, a specific valid choice from (4) is

```math
M_g=m_g\left(1+\left\lfloor\frac{3(m_g-1)\Sigma_g}{m_g}\right\rfloor\right).
```

In particular a triangle admits $`M_3=16`$.

**Reduction to the cycle.** Put $`z_v=C(v)-D(v)`$ and compute from the leaves toward each root

**(10)**

```math
b_v=z_v+\sum_{\text{children }u\text{ of }v}\phi(b_u),\qquad \phi(t)=\min\{2t,\lfloor t/2\rfloor\}.
```

Then $`C`$ can meet $`D`$ if and only if the root vector $`b=(b_i)_{i=1}^g`$ lies in $`S_g`$. Indeed, eliminate a leaf of current balance $`t`$. Opposite moves on its incident edge can be canceled as in (1). For $`t\ge 0`$ its best contribution to the parent balance is $`\lfloor t/2\rfloor`$, attained by sending towards the parent. For $`t<0`$ it must receive at least $`-t`$ moves, and receiving exactly $`-t`$ contributes $`2t`$ to the parent balance. Any smaller contribution from an integer solution can be replaced by this best one, putting unused pebbles into surplus. Conversely, the best contribution has an explicit integer realization, so an integer solution on the reduced graph extends to one before elimination. Iteration gives (10), and (1) realizes the resulting move counts on the original graph.

**Tree evaluations.** Choose, independently on each tree edge, one of the two maps $`t\mapsto 2t`$ and $`t\mapsto\lfloor t/2\rfloor`$. Denote these choices by $`\sigma`$. Let $`H^\sigma_v(C)`$ be the result of recursion (10) at $`v`$ when each edge uses its chosen map. Both maps are nondecreasing. On each subtree one can simultaneously attain the minimum for every child, and then choose the smaller of the two outgoing values on its edge. Consequently $`b_i=\min_\sigma H^\sigma_i(C)`$, and there is one choice attaining every root minimum at once. Since adding a nonnegative integral vector preserves membership in $`S_g`$,

**(11)**

```math
C\text{ fails for }D \quad\Longleftrightarrow\quad H^\sigma(C)=(H^\sigma_i(C))_{i=1}^g\notin S_g \ \text{for some }\sigma .
```

Write $`w_\sigma(u,v)`$ for the product of factors $`2`$ or $`1/2`$ chosen on the path from $`u`$ to its ancestor $`v`$, including the empty product $`1`$. Set

```math
P=M_g2^h,\qquad C=r+Pk,\qquad 0\le r_v\lt P,\quad k_v\in\mathbb Z_{\ge0}.
```

For each vertex $`v`$ of a rooted tree, with descendants including $`v`$ itself, we claim

**(12)**

```math
H^\sigma_v(r+Pk)-H^\sigma_v(r) =\sum_{u\ \text{descendant of }v}P\,w_\sigma(u,v)k_u .
```

At depth $`d`$, every coefficient on the right is divisible by $`M_g2^d`$, because the path from $`u`$ to $`v`$ has at most $`h-d`$ edges. To prove (12), the leaf case gives the increment $`Pk_v`$. At a nonleaf use the induction formula for its children. Each child has depth at least one, so its increment is even. Applying a floor-halving map divides that increment exactly by two, even when the original signed balance is negative. Applying a doubling map doubles the increment. Adding $`Pk_v`$ proves the formula. At the roots the increment is a multiple of $`M_g`$. Hence the class of $`H^\sigma(C)`$ modulo $`M_g`$ depends only on $`r`$ and $`\sigma`$.

**Exact formula and all maximizers.** For $`D\ne 0`$, take each choice $`\sigma`$, each $`r\in\{0,\ldots,P-1\}^V`$, and each $`(a,\beta)\in{\cal W}_R`$, where $`R\equiv H^\sigma(r)\pmod{M_g}`$ is the vector of least nonnegative residues. Put

```math
A_v=P\,a_i w_\sigma(v,i)\quad(v\in T_i),\qquad U=\beta-a\cdot H^\sigma(r),\qquad \mu=\min_{v\in V} A_v .
```

All $`A_v`$ are positive integers. Retain the choices with $`U\ge 0`$, and put $`j=\lfloor U/\mu\rfloor`$. The unicyclic answer obeys

**(13)**

```math
\pi(G,D)=1+\max_{\sigma,r,(a,\beta)} (|r|+Pj).
```

For every choice attaining that maximum take all $`k\in\mathbb Z_{\ge0}^V`$ with

**(14)**

```math
\sum_v k_v=j,\qquad \sum_v(A_v-\mu)k_v\le U-\mu j .
```

The configurations $`r+Pk`$ obtained this way are precisely the maximum failures. Indeed, (5), (11) and (12) turn failure into the single inequality $`\sum_v A_v k_v\le U`$ for at least one of the choices. The same elementary maximization as in (7)–(9) proves (13)–(14). Assigning all $`j`$ blocks to a vertex of weight $`\mu`$ proves that some maximum failure has at most one pile of size $`M_g2^h`$ or larger. This bound is uniform over unicyclic graphs with given cycle length and maximum tree height.

## 6. An exact formula using bounded demands and distance weights

Use any above bound $`P`$ for which some maximum failure has at most one pile of size at least $`P`$. Thus $`P=M`$ works on a connected graph and $`P=M_g2^h`$ works on a unicyclic graph. Set $`b_0=(n-1)(P-1)`$ and $`L=b_0+1`$. For $`u\in V`$ let

```math
W_u(D)=\sum_{v\in V}2^{\mathrm{dist}(u,v)}D(v).
```

This is the exact cost of meeting $`D`$ from a pile at $`u`$. Sending each requested pebble down a shortest path attains it. For the lower bound, the total weight with vertex weights $`2^{\mathrm{dist}(u,v)}`$ never increases under a move.

A background $`B`$ at $`u`$ means a configuration with $`B(u)=0`$ and $`0\le B(v)<P`$ elsewhere. Thus $`|B|\le b_0`$. Let $`T_u(B,E)`$ be the least nonnegative integer $`t`$ for which $`B+te_u`$ meets the demand $`E`$. Define

```math
s_{u,B}(D)= \max_{\substack{0\le E\le D\\ |E|\le |B|}} \bigl(W_u(E)-T_u(B,E)\bigr).
```

**Ancestry lemma.** The saving from the background satisfies

**(15)**

```math
T_u(B,D)=W_u(D)-s_{u,B}(D).
```

**Proof.** For each candidate $`E`$, solve it with $`B+T_u(B,E)e_u`$ and solve $`D-E`$ from $`W_u(D-E)`$ additional pebbles at $`u`$. This proves the upper bound in (15). For the reverse bound take a successful sequence using $`t=T_u(B,D)`$ additional pebbles. Give initial pebbles distinct labels and record which two pebbles produced each new pebble. Choose $`D(v)`$ terminal pebbles at each $`v`$. Their binary ancestry trees have disjoint initial leaves because a pebble can be consumed only once. Let $`E`$ count the chosen outputs whose trees contain any initial pebble of $`B`$. Each such tree uses at least one distinct background pebble, so $`|E|\le |B|`$. For the outputs of $`D-E`$, only stack pebbles are used. These trees together require at least $`W_u(D-E)`$ stack pebbles by the weight lower bound. The ancestry trees for $`E`$ can be executed by themselves and use at least $`T_u(B,E)`$ further stack pebbles. Thus $`t\ge W_u(D-E)+T_u(B,E)`$, which proves (15). $`\square`$

For $`D\ne0`$ truncate each entry to $`d(v)=\min\{D(v),L\}`$. The candidates for $`s_{u,B}(D)`$ and $`s_{u,B}(d)`$ coincide because every candidate has size at most $`b_0`$. Also $`B`$ alone meets $`D`$ exactly when it meets $`d`$. If truncation changes any entry, both demand sizes are at least $`L>|B|`$, so both demand vectors require more pebbles than $`B`$ contains.

For each nonzero $`d\in\{0,\ldots,L\}^{V}`$ put

**(16)**

```math
\kappa_{u,d}= \max_{\substack{B\text{ a background at }u\\ B\text{ fails for }d}} \bigl(|B|-s_{u,B}(d)\bigr).
```

In particular $`0\le\kappa_{u,d}\le b_0`$. The empty background attains a contribution of zero, and every saving is nonnegative by taking $`E=0`$. These are finite constants. Each needed $`T_u(B,E)`$ can be computed by testing stack sizes between 0 and $`W_u(E)`$ with (1), or by finite enumeration of legal moves.

**Clipped-demand formula.** For every nonzero demand,

**(17)**

```math
\boxed{\ \pi(G,D)=\max_{u\in V} \bigl(W_u(D)+\kappa_{u,d}\bigr),\qquad d(v)=\min\{D(v),L\}.\ }
```

Indeed, if $`B`$ alone fails for $`D`$, then its largest failing stack size is $`T_u(B,D)-1`$. Adding $`|B|+1`$ to that size gives the contribution $`W_u(D)+|B|-s_{u,B}(d)`$. Maximizing over backgrounds bounds $`\pi(G,D)`$ from below. In the reverse direction, choose a maximum failure with at most one pile of size at least $`P`$, designating its vertex $`u`$, or any vertex when every pile is smaller. All remaining pebbles form an admissible background. The stack size must already be its largest failing size because the configuration is a maximum failure. This proves (17).

**Exact stabilization on every integer ray.** For $`D\ne0`$ set $`W_*=\max_{u}W_u(D)`$, $`A=\{v:D(v)>0\}`$, and $`\kappa_u(A)=\kappa_{u,L\mathbf 1_A}`$. For every integer $`t>b_0`$,

**(18)**

```math
\boxed{\ \pi(G,tD)=tW_*+ \max_{u:W_u(D)=W_*}\kappa_u(A).\ }
```

At such $`t`$, truncating $`tD`$ gives $`L\mathbf 1_A`$. If $`W_u(D)<W_*`$, these integer weights differ by at least 1, whence $`tW_u(D)+\kappa_u(A)\le tW_*-t+b_0<tW_*`$. The vertices of maximum weight therefore give (18).

The onset bound $`b_0+1`$ is uniform in the nonzero demand $`D`$. By (4) an explicit sufficient onset for every such demand on a connected graph is $`1+(n-1)(m-1)[1+m(n+2|E|)]`$, with $`m=2^{\mathrm{diam}(G)}`$. Hoffmann, Matoušek, Okamoto and Zumstein proved eventual linearity for each single target vertex, also allowing weighted edges, and for the classical $`t`$-pebbling number obtained by maximizing over the target vertex. Their proof gives an existential onset. [The t-Pebbling Number is Eventually Linear in t, Theorem 1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p153/pdf/)
