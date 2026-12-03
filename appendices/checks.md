# Proof review and reproducible checks

[中文版](checks.zh-CN.md) · [Main theorem](../README.md) · [Distance formula](lattice-extrema.md) · [Two positive targets](examples.md)

## Scope and review outcome

The result covers every finite connected simple unicyclic graph, every prescribed nonnegative integral target, and all failures of greatest total size. Zero demand has guarantee zero and no failing configuration. The mathematical derivation and a separate review of the arguments reached agreement on the following points.

| Claim | What the independent review checked |
|---|---|
| Exact tree compression | The signed quantity at the root is an attained integer optimum. One may fix the cycle movements first, combine the tree counts, remove directed cycles and execute the remaining movements in topological order. |
| Cycle feasibility | The closing edge retains its original signed value. The last inequality, the interval bound, negative floors and choices at zero all agree with the integer balance equations. A four-cycle example survives none of the four edge deletions. |
| The threshold and all extremizers | Ancestry for one terminal pebble uses a single endpoint path on the cycle. Distinct terminal pebbles have disjoint initial ancestors. Pure-stack generators bound every coordinate of each failure box. The tree maximum recurrence admits every equality case and the product construction recovers every global maximizer. |
| Support | Maximization of signed surplus at one boundary vertex works even for a component containing the cycle. Both exchanges in the support proof strictly increase the total while preserving failure, so off-cycle vertices of degree at least two are empty in every maximum failure. |
| Residue and distance formulas | The power-of-two denominator follows from integral ordinary flow on a tight face. Coefficient remainders and the facet inequalities account for all semigroup holes. Combining one failure certificate with a fixed residue gives a positive weighted budget and its exact equality cases. The bounded-pile conclusion is existential. Marking the other initial pebbles then proves the clipped-target identity and the onset bound uniform over all nonzero demand directions. |
| Five-cycle with a pendant path | Separate leaf shortage and leaf surplus. The former gives a prescribed two-point pentagon target. The latter gives a one-point target and explicit equality conditions at the leaf. The two classes of witnesses occur together at equality of the two displayed candidate sizes. |

The per-configuration cycle decision uses quadratically many arithmetic operations in the cycle length. The threshold and its extremizers have a finite explicit construction. Polynomial evaluation in the binary length of the demand uses fixed-graph preprocessing, whose size may be large. Listing the individual extremizers also takes time depending on their number.

## Independent finite checks

The reference search explores legal first moves and memoizes the resulting smaller configurations. It tests success against the prescribed demand. To find true extrema it searches increasing total sizes up to the first entirely successful size and retains all failures of the previous size. Thus its threshold and equality cases can be compared with those of the theorem separately.

| Check | Instances and outcome |
|---|---|
| All unicyclic graphs on three through five vertices, up to isomorphism | Eight graphs, all targets of total size at most two and supplies of total size at most eight. All 151,635 decisions agreed. For all 145 graph-target pairs the guarantee and the entire maximum-failure set agreed, including zero demand. |
| Further graph and target sizes | With three through six vertices, target size at most two and supply size at most seven, all 718,884 decisions agreed. An additional five cases include graphs on six, seven and eight vertices and comparisons after relabeling. |
| Signed cycle witnesses | 9,965 signed profiles on cycles of length three through six. The 6,412 successful witnesses were executable. The test also compared 600 larger profiles against a direct integer scan and 195 cases at the exact single-stack cutoff with a 1,537-bit demand. |
| Residue construction on the triangle | Constructed all 4,096 classes modulo 16. For 30 targets, the formula reproduced all 96 maximum failures, with the legal-move search checking 18,779 states. |

Run the following from the folder containing the [threshold implementation](../code/unicyclic_extrema.py) and [cycle implementation](../code/cycle_transfer.py). The programs use Python 3.10 or later and its standard library.

~~~text
python verify_m026.py --vertices 5 --budget 8 --demand 2 --fixtures
python verify_m026.py --vertices 6 --budget 7 --demand 2 --skip-extrema
python verify_cycle_transfer.py
python verify_triangle_residues.py
~~~

The executable checks are supplied as [graph and extremizer comparisons](../code/verify_m026.py), [cycle witness comparisons](../code/verify_cycle_transfer.py), and [triangle residue comparisons](../code/verify_triangle_residues.py). The general claims follow from the proofs.

A separate legal-move enumeration on ten graphs checked 225,084 configuration–demand pairs. Trying every possible distinguished cycle edge on those same pairs gave 930,738 comparisons. [Independent move enumeration](../code/verify_moves.py)
